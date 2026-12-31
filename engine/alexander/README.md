# How Alexander Took an Island (long-form, script waiting for owner approval 2026-12-31)
Script doc: https://claude.ai/artifact/4NoDukH8fLjQCbfbVToEDi (script.md is the first draft; the doc wins).
- xface.js: new live faces. Expressions are numbers (X), blend with mix([name,weight],...); lx/ly = where eyes look; mo = mouth opening from cold_env.json.
- cold.js: opening scene (sea, Tyre, beach camp, unfinished road). Widescreen 1920x1080. `node run.mjs cold shots 0.4 t.png`.
- Voice: t.py = Chatterbox Turbo with ref_am_fenrir / ref_bm_george / ref_am_onyx_slow (about 130 s of work per 24 s of speech, plus checks).
- Owner wants: many rehooks, a voice that doesn't sound like AI, very clean look, strong facial expressions, best animation and storytelling.
- Owner picked Voice 1 (fenrir) 2026-12-31. narr.py records the full narration, resumable, into n/.
- Narration recorded 2026-12-31 (n/ = 126 takes, master.py joins them, full.json = word times, 10:02). Next: animate Parts 1-11 shot by shot with xface.js, in the style of cold.js.
