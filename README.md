# suppose-studio

Autopilot pipeline for the Suppose channel. Start with `CLAUDE.md` (the daily-run playbook).

- `setup.sh`: installs everything on a fresh machine
- `pipeline/`: voice (Chatterbox Turbo), captions (Whisper), lip sync (Rhubarb), music + SFX (synthesised), finish + QA, publishing, analytics logging
- `engine/`: clay visual engine (Roommates, Situationship); see `engine/README.md`
- `assets/`: voice reference, SFX, Blender clay scenes and character poses
- `analytics/`: settings, post log, stats, reports
- `content/plan.md`: series state and idea backlog
- `tests/pipeline_test.mp4`: end-to-end test output
