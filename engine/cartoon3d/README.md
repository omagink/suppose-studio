# Smooth 3D cartoon look (2026-12-31), for the ZMakesStuff-style niche
Blender 4.5 Cycles as a Python module (`uv venv -p 3.11 v311; uv pip install "bpy==4.5.*" numpy scikit-image numba scipy pillow`), free.
- sdf.py: soft shapes blended and re-meshed every frame. cast.py: head(expression numbers F0), hand(grip 0-1), banana, peel. stage.py: materials, eyes, hair, lights, camera, Kid. scene.py: museum, pedestal, guard, bodies. film.py: the animation (`film.py 720,1280,10 outdir/ 0:106`, or a list of seconds with decimals for stills; existing frames are skipped so it can resume).
- mix.py (sound), fin.py (captions + mux; shot 1 captions sit at y=1325 so they don't hide the price).
- Speed: about 38 s a frame at 720x1280 on 2 cores, 24 fps: about 15 min per second of video (28 s = about 7 h). Preview at 360x640 first (12 s a frame).
- Story: kid eats a $6M banana, guard screams, owner laughs and puts out a new one. We use our own gold stand and cushion, not a copy of the real artwork. Kid = ginger curls, freckles, teal hoodie.
- Full video: full.py (scenes C-J, adds the owner, sign flip, paper, alarm), vo2/ (narration), mix2.py, fin2.py. Output: ready/He Let Him Eat It.mp4 (27.7 s). Frames 0-99 come from film.py, 100-663 from full.py (full.py re-rendering frames 42-99 leaves the stand in shot: don't).
- Always look at a sheet of EVERY shot of the finished file before sending; keep mouth opening `d` under about .45 or the lower lip tears.
- Owner is starting a SECOND YouTube channel for this style (2026-12-31); Suppose stays on town shorts.
