# "In This Town" engine v2 (2026-12-29) - use this, not engine/town
Owner asked for smoother, less rigid, nicer graphics. Same setup as engine/town (copy to /home/claude/rob2, node_modules with three@0.170 + playwright-core).
- engine.js: bendy limbs (P.be.el/er/kl/kr = elbow/knee), textures tm(color,kind), post passes (AO, depth of field, bloom, FXAA). play.js: every pose is time-smoothed with follow-through, blinking, lip sync from the voice envelope ("*sad" = talking with a sad face).
- Shots anchor to words: at:[line,'word#n'], c.s(line,'word') = seconds since that word, c.pop() = label pop.
- Preview: `Q=.6 bash sh.sh call 0.7 out.png` (ONLY=3,4 for some shots). Full render ~25 min per 70 s video (render.sh, run in background).
- Voice B = vo2.py (Kokoro am_adam 0.88 speed, 1.4x). End every story on "FOLLOW FOR THE NEXT RULE".
