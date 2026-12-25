# Slices (replace <lang> with your language code). Project root /home/claude/321civilization. Read tools/BRIEF.md first.
- S1..S6 = stories. S1: eras 1–2, S2: eras 3–4, S3: eras 5–6, S4: eras 7–8, S5: eras 9–10, S6: eras 11–12. Each era has stories <era>-1 … <era>-10.
  For each story: `python3 tools/show.py u <id>` → write `src/<lang>/parts/u-<id>.json` (one Write call per story) → `python3 tools/chk_lang.py <lang> u <id>`.
  Then translate the two quiz files of your eras (`src/en/quizNN.txt` → `src/<lang>/quizNN.txt`) and check with `python3 tools/chk_lang.py <lang> quiz <N> <N>`.
- C1..C3 = invention cards. C1: lines 1–4, C2: lines 5–8, C3: lines 9–12. Each line has cards <line>-1 … <line>-12 (48 cards per slice).
  For each card: `python3 tools/show.py c <id>` → write `src/<lang>/parts/l-<id>.json` (one Write call per card) → `python3 tools/chk_lang.py <lang> c <id> …`.
- M = misc: read tools/BRIEF_MISC.md and write events.txt, meta_<lang>.py, maps_<lang>.py, ui_<lang>.py in `src/<lang>/`; check with `python3 tools/chk_lang.py <lang> misc`.
Finish only when every file of your slice prints OK. Translate completely; never summarize. Do not edit other files, do not run build scripts or git. Reply in at most five lines.
