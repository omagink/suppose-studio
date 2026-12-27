"""cbenv python gen.py <video_dir>  -> img/NNN.png (SDXL-Turbo), skips existing; one image per pair of same-key lines."""
import sys, os, time, importlib, re, gc, torch
from diffusers import AutoPipelineForText2Image
D = sys.argv[1]; sys.path.insert(0, D); S = importlib.import_module("script")
STYLE = "3d animated movie still, pixar style, stylized cartoon, soft cinematic lighting, depth of field, highly detailed"
STYLE_OBJ = "3d animated movie still, pixar style, stylized, soft cinematic lighting, depth of field, highly detailed, vibrant colors"
VAR = ["", "medium shot", "close up shot", "wide shot", "low angle shot", "side view"]
PERSON = re.compile(r"\b(boy|man|woman|teenage|DJ|astronaut|astronauts|golfer|diver|ranger|scientist|friends|crew|person|people)\b")
torch.set_num_threads(2)
os.makedirs(f"{D}/img", exist_ok=True)
EXTRA = getattr(S, "EXTRA", {})  # optional {name: (prompt, seed)} e.g. thumbnails

jobs = []; prev, run = None, 0
for i, (t, k, b) in enumerate(S.L):
    run = run + 1 if k == prev else 0; prev = k
    if run % 2 == 1: continue
    fn = f"{D}/img/{i:03d}.png"
    if os.path.exists(fn): continue
    p = S.IMG[k]; person = bool(PERSON.search(p))
    v = VAR[(run // 2) % len(VAR)] if person else ""
    jobs.append((fn, f"{STYLE if person else STYLE_OBJ}, {v + ', ' if v else ''}{p}", 11 + i * 7, f"{i} {k}"))
for name, (p, seed) in EXTRA.items():
    fn = f"{D}/img/{name}.png"
    if not os.path.exists(fn): jobs.append((fn, f"{STYLE}, {p}", seed, name))
if not jobs: print("GEN DONE", flush=True); sys.exit(0)

pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", torch_dtype=torch.float16, variant="fp16", low_cpu_mem_usage=True)
pipe.set_progress_bar_config(disable=True)
emb = []
with torch.no_grad():
    for fn, p, sd, lab in jobs:
        pe, _, ppe, _ = pipe.encode_prompt(p, device="cpu", num_images_per_prompt=1, do_classifier_free_guidance=False)
        emb.append((pe.clone(), ppe.clone()))
pipe.text_encoder = None; pipe.text_encoder_2 = None; gc.collect()
gc.collect(); print("ready", len(jobs), flush=True)
for (fn, p, sd, lab), (pe, ppe) in zip(jobs, emb):
    t0 = time.time()
    im = pipe(prompt_embeds=pe, pooled_prompt_embeds=ppe, num_inference_steps=2, guidance_scale=0.0, width=768, height=432,
              generator=torch.Generator().manual_seed(sd)).images[0]
    im.save(fn + ".tmp.png"); os.replace(fn + ".tmp.png", fn)
    print(lab, round(time.time() - t0, 1), flush=True)
print("GEN DONE", flush=True)
