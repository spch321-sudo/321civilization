# Extra brief for the "misc" slice (read tools/BRIEF.md first)

Write four files in `src/<lang>/` (replace <lang> by your language code):
1. `events.txt` — translate `src/en/events.txt`: same header-comment style, the same 209 lines in the same order, each `title|note` (some lines have no note; keep the same number of `|`).
2. `meta_<lang>.py` — same structure as `src/en/meta_en.py` (ERAS and LINES dicts, same keys, same tuple lengths). Bible book names inside year labels such as 'Genesis 1–11' in your language.
3. `maps_<lang>.py` — same structure as `src/en/maps_en.py` (dict M: same ids, same number of labels, routes, pts).
4. `ui_<lang>.py` — start from a copy of `tools/en_ui.py`. `CODE` and `UI` are lists of `(Chinese original, English)` pairs: keep the LEFT string of every pair byte-for-byte identical and in the same order; replace only the RIGHT string with your translation of it. Then add at the end three variables:
   `TITLE = '…'` the full app name in your language (English: "321 Human Civilization History"; keep "321" first),
   `SHORT = '…'` a short name for the top bar and home-screen icon (about 12 Latin letters or 8 CJK characters at most, starting with 321),
   `DESC = '…'` one-line description (English: "See God’s grace in human invention, and God’s kingdom in the steps of history.").
   The UI list must contain the pair whose right side is the full app name exactly equal to TITLE (it replaces 321人類文明史 in the page; check how en_ui.py does it and mirror it).

Rules for `CODE` (these are fragments of JavaScript inside single-quoted strings):
- Change only the human-readable words; keep all JS syntax, variables, quotes and escapes exactly.
- Never put a straight apostrophe ' or double quote " inside your translated words; use ’ and “ ”.
- Year labels: follow the glossary (ja `紀元前N年` / `西暦N年` or `N年`; ko `주전 N년` / `주후 N년`; id `N SM` / `N M`; ceb `N BC` / `AD N`; "c." = ja `…ごろ` put after, ko `…경` after, id `sekitar ` before, ceb `mga ` before). Rewrite the small JS expressions so the output reads correctly in your language.
- `ev.t.indexOf('God creates')===0` and `EV[i].t.indexOf('Jesus is born')===0` must match the beginning of YOUR translated titles of those two events in events.txt (first event; and the birth of Jesus event) — use the exact opening words of your titles.
- `' (WEB)　<a` → your Bible version label: ja `（口語訳）`, ko ` (개역한글)`, id ` (AYT)`, ceb ` (APSD)`.
- Where the English "About" text names the World English Bible, name your version instead: ja 口語訳, ko 개역한글판, id Alkitab Yang Terbuka (AYT), ceb Ang Pulong sa Dios (APSD).
- Note tag labels (`'經':['Scripture','t1']…`): translate the label words, keep the keys 經 史 思 考.
- Short button labels must stay short.

Check with `python3 tools/chk_lang.py <lang> misc` until OK, and also run `python3 -c "import ast,sys;ast.parse(open('src/<lang>/ui_<lang>.py',encoding='utf-8').read())"`.
