#!/usr/bin/env python
"""Objective pre-publish checks. Exit 0 = pass, 1 = fail. Prints a report.

Usage: python qa.py video.mp4 [--frames outdir]   (--frames dumps 6 stills to look at)

Checks: 1080x1920, 24-60 fps, 3-90 s, H.264 + AAC, file < 95 MB (Windsor YouTube
limit is 100 MB), audio present, loudness -16..-12 LUFS, no clipping (true peak
< -0.5 dBTP), no black stretches > 0.5 s, no silent stretches > 1.5 s.
Visual and story quality still need a look at the stills: this only catches
technical faults.
"""
import json, os, re, subprocess, sys


def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f],
                       capture_output=True, text=True)
    return json.loads(r.stdout)


def ff_stderr(*args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *args, "-f", "null", "-"],
                          capture_output=True, text=True).stderr


def main():
    f = sys.argv[1]
    frames = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else None
    fails, notes = [], []
    info = probe(f)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"]); size = os.path.getsize(f) / 1e6
    if not v: fails.append("no video stream")
    else:
        if (v["width"], v["height"]) != (1080, 1920): fails.append(f"size {v['width']}x{v['height']}")
        num, den = map(int, v["r_frame_rate"].split("/")); fps = num / den
        if not 24 <= fps <= 60: fails.append(f"fps {fps:.1f}")
        if v["codec_name"] != "h264": fails.append("video codec " + v["codec_name"])
    if not a: fails.append("no audio stream")
    elif a["codec_name"] != "aac": fails.append("audio codec " + a["codec_name"])
    if not 3 <= dur <= 90: fails.append(f"duration {dur:.1f}s")
    if size > 95: fails.append(f"file {size:.0f} MB")

    if a:
        ln = ff_stderr("-i", f, "-af", "loudnorm=print_format=json", "-vn")
        m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", ln, re.S)
        if m:
            d = json.loads(m.group(0)); I, tp = float(d["input_i"]), float(d["input_tp"])
            notes.append(f"loudness {I:.1f} LUFS, peak {tp:.1f} dBTP")
            if not -16.5 <= I <= -11.5: fails.append(f"loudness {I:.1f} LUFS")
            if tp > -0.5: fails.append(f"true peak {tp:.1f} dBTP")
        sil = re.findall(r"silence_duration: ([0-9.]+)", ff_stderr("-i", f, "-af", "silencedetect=n=-45dB:d=1.5", "-vn"))
        if sil: fails.append(f"{len(sil)} silent gap(s) > 1.5 s")
    blk = re.findall(r"black_duration:([0-9.]+)", ff_stderr("-i", f, "-vf", "blackdetect=d=0.5:pix_th=0.08", "-an"))
    if blk: fails.append(f"{len(blk)} black stretch(es) > 0.5 s")

    if frames:
        os.makedirs(frames, exist_ok=True)
        for i in range(6):
            t = 0.3 + i * (dur - 0.6) / 5
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1",
                            "-vf", "scale=540:-1", os.path.join(frames, f"qa_{i}.png")])
        notes.append(f"stills -> {frames}")

    print(f"QA {os.path.basename(f)}: {dur:.1f}s, {size:.1f} MB; " + "; ".join(notes))
    if fails:
        print("FAIL: " + "; ".join(fails)); return 1
    print("PASS"); return 0


if __name__ == "__main__":
    sys.exit(main())
