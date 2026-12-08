# UNKNOWN NUMBER (first-person horror series) - Remotion + React Three Fiber, toon-shaded 3D

Part 1: school hallway; lights die far->near, the figure vanishes; Rule 1 by text; it approaches in red flickers;
a clawed hand at the whisper; the locker creaks open; choice 1 RUN / 2 HIDE.

Build: npm install && npx remotion browser ensure
1. voice lines in topic/voice.json -> copy to ../engine/topics/<topic>/voice.json and run
   python ../pipeline/engine_voice.py <topic> --ref ../assets/voice/michael_ref.wav (narrator)
2. python3 build_tl.py   (timeline.json + narration.wav; edit the D path / ids for a new part)
3. python mix.py          (drone, light snaps, phone buzz, footsteps, whisper, breathing, sigh)
4. npx remotion render src/index.ts Hall out/hall_silent.mp4 --concurrency=2 --muted   (~1 h for 27 s on 2 CPUs)
5. ffmpeg mux + loudnorm -14 LUFS, then pipeline/qa.py
Protagonist voice (sighs, "okay... okay"): ../assets/voice/owner_will_ref.wav. Whisper: wh/whisper.wav.
