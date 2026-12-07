#!/usr/bin/env python
"""Join a vote-reveal clip onto a shared episode body (or any clips in order).

Usage: python pipeline/splice.py out.mp4 reveal.mp4 body.mp4 [more.mp4 ...]
Re-encodes to one clean H.264/AAC file (1080x1920, 30 fps, -14 LUFS) with a 4-frame
audio crossfade at each join so there is no click. Then run qa.py on the result.
"""
import subprocess, sys


def main():
    out, clips = sys.argv[1], sys.argv[2:]
    n = len(clips)
    ins = sum([["-i", c] for c in clips], [])
    v = "".join(f"[{i}:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[v{i}];" for i in range(n))
    a = "".join(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}];" for i in range(n))
    vcat = "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"
    # chain audio crossfades
    chain, prev = "", "[a0]"
    for i in range(1, n):
        lab = f"[x{i}]" if i < n - 1 else "[ax]"
        chain += f"{prev}[a{i}]acrossfade=d=0.13:c1=tri:c2=tri{lab};"
        prev = lab
    if n == 1:
        chain = "[a0]anull[ax];"
    fc = v + a + chain + vcat + ";[ax]loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=0.82:level=false,aresample=48000[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-profile:v", "high", "-movflags", "+faststart",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("spliced ->", out)


if __name__ == "__main__":
    main()
