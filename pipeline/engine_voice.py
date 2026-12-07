#!/usr/bin/env python
"""Voice every beat of an engine topic in the owner's series voice (Chatterbox Turbo clone).

Usage: python pipeline/engine_voice.py <topic> [--ref assets/voice/owner_will_ref.wav] [--seed 3] [--only id1,id2]
Reads engine/topics/<topic>/voice.json: {"<beat-id>": "{speed=1.05} line with [tags]", ...}
(the plain words must match the beat `text` in config.ts, minus tags, so captions line up).
Writes engine/assets/audio/narration/<topic>/<beat-id>.wav, then run:
  cd engine && REFINE=1 npx tsx tools/narrate.ts <topic> --keep
Each line is checked with Whisper; if the transcript misses too many words it is re-voiced
with another seed (up to 3 tries).
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
from voice import DIR_RE, tempo, trim  # noqa: E402

POLISH = ("highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.5:g=1.5,"
          "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2")


def words(s):
    return [w for w in re.sub(r"[^a-z0-9' ]", " ", s.lower()).split() if w]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("topic")
    ap.add_argument("--ref", default=os.path.join(ROOT, "assets", "voice", "owner_will_ref.wav"))
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--only")
    a = ap.parse_args()
    lines = json.load(open(os.path.join(ROOT, "engine", "topics", a.topic, "voice.json")))
    out_dir = os.path.join(ROOT, "engine", "assets", "audio", "narration", a.topic)
    os.makedirs(out_dir, exist_ok=True)
    only = set(a.only.split(",")) if a.only else None

    import torch
    from chatterbox.tts_turbo import ChatterboxTurboTTS
    from faster_whisper import WhisperModel
    torch.set_num_threads(os.cpu_count() or 2)
    model = ChatterboxTurboTTS.from_pretrained(device="cpu")
    asr = WhisperModel("base.en", device="cpu", compute_type="int8")
    sr = model.sr

    for bid, raw in lines.items():
        if only and bid not in only:
            continue
        opts = {"speed": 1.0, "vol": 1.0}
        m = DIR_RE.match(raw)
        text = raw
        if m:
            for kv in m.group(1).split():
                k, _, v = kv.partition("="); opts[k] = float(v)
            text = raw[m.end():]
        want = words(re.sub(r"\[[^\]]*\]", "", text))
        best = None
        for attempt in range(3):
            torch.manual_seed(a.seed + attempt * 101)
            w = trim(model.generate(text, audio_prompt_path=a.ref).squeeze().numpy(), sr)
            w = tempo(w, sr, opts["speed"]) * opts["vol"]
            with tempfile.TemporaryDirectory() as d:
                p = os.path.join(d, "x.wav"); sf.write(p, w, sr)
                segs = list(asr.transcribe(p, word_timestamps=True)[0])
                got = words(" ".join(s.text for s in segs))
                wts = [(words(x.word)[0] if words(x.word) else "", x.start, x.end) for s in segs for x in s.words]
            hit = sum(1 for x in want if x in got) / max(1, len(want))
            if best is None or hit > best[0]:
                best = (hit, w, wts)
            if hit >= 0.85:
                break
        hit, w, wts = best
        w = np.concatenate([np.zeros(int(0.05 * sr)), w, np.zeros(int(0.12 * sr))])
        # align whisper word times to the beat's own tokens (same tokens as config.ts text)
        toks = re.sub(r"\[[^\]]*\]", "", text).split()
        import difflib
        tn = [words(t)[0] if words(t) else "" for t in toks]
        sm_ = difflib.SequenceMatcher(None, tn, [x[0] for x in wts], autojunk=False)
        times = [None] * len(toks)
        for blk in sm_.get_matching_blocks():
            for k in range(blk.size):
                _, a0, a1 = wts[blk.b + k]
                times[blk.a + k] = (a0 + 0.05, a1 + 0.05)
        if hit >= 0.6:
            json.dump({"tokens": toks, "times": times}, open(os.path.join(out_dir, bid + ".words.json"), "w"))
        w = w / max(np.max(np.abs(w)), 1e-6) * 0.89
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.wav"); sf.write(p, w, sr)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", POLISH, "-ar", "44100",
                            os.path.join(out_dir, bid + ".wav")], check=True)
        flag = "" if hit >= 0.85 else "   <-- CHECK: words missed"
        print(f"{bid}: {len(w)/sr:.1f}s, word match {hit:.0%}{flag}", flush=True)


if __name__ == "__main__":
    main()
