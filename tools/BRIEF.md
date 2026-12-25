# Translation brief — 321 Human Civilization History (321人類文明史)

A Christian reading app: 120 stories (12 eras × 10), 144 invention cards (12 lines × 12), quizzes, a timeline, maps.
The English edition in `src/en/` is the source you translate from. The Chinese original is available for reference (`--zh`).
Target languages: `ja` Japanese, `ko` Korean, `id` Indonesian, `ceb` Cebuano (Bisaya). You are given ONE language and ONE slice of work.
Project root: /home/claude/321civilization (always use absolute paths; `cd` there before running tools).

## Tools
- `python3 tools/show.py u 3-1` prints English story 3-1 as JSON; `python3 tools/show.py c 1-1` prints card 1-1. Add `--zh` for the Chinese original.
- `python3 tools/vl.py <lang> "Gen 1:1-3" "John 3:16"` prints the verse text in your language's Bible (also works with `en`).
- `python3 tools/chk_lang.py <lang> u 3-1 3-2 …` / `c 1-1 …` / `quiz 3` / `misc` checks your files. Every file you deliver must print `OK`.

## What to write
- One story = one file `src/<lang>/parts/u-<id>.json` (e.g. `u-3-1.json`), a single JSON object with exactly the same keys as the English one.
- One card = one file `src/<lang>/parts/l-<id>.json`, same rule.
- Quiz for era N = `src/<lang>/quizNN.txt`, same format as `src/en/quizNN.txt`: `# comment`, `## <story id>`, then 5 lines `question|right answer|wrong|wrong` (right answer always first; never use `|` inside text).
- Write each file with the Write tool, one file per call (files are long; do not batch several stories in one call). Create only the files in your slice. Do not edit anything else, do not run build scripts, do not use git.

## Rules for the text
1. Translate everything fully and faithfully: every paragraph, every sentence. Do not summarize, shorten, merge or add. Arrays keep the same number of items (`story` paragraphs, 3 `discuss` questions, `notes`, `src`).
2. Keep unchanged: `id`; the first element of each `notes` pair (a Chinese tag character 經/史/思/考 — keep that one character exactly); all numbers, years and facts.
3. Scripture placeholders. The English text contains `{{Gen 1:1}}` or `{{Gen 1:1|exact words}}`. The build replaces the placeholder with the verse from your language's Bible, already wrapped in quotation marks and followed by the reference: ja `「…」（創世記 1:1）`; ko/id/ceb `“…” (Kejadian 1:1)`. So:
   - Keep every placeholder, with the same reference written exactly as in English (English abbreviation: `Gen`, `Ps`, `1 Cor` …). Same placeholders in the same field as the English.
   - Do NOT type Bible verses yourself and do not add quotation marks or a reference around a placeholder.
   - `{{ref}}` gives the whole verse(s). Where the English uses `{{ref|part}}`, look the verse up with `vl.py` and choose the matching part in YOUR Bible; the part must be an exact, contiguous substring of that text (copy-paste it; no closing quote unless it is in the text). If no clean substring fits, use the whole verse `{{ref}}`.
   - Make the sentence around the placeholder read naturally with the quotation that will be inserted.
   - Short Bible phrases quoted in running prose without a placeholder: word them as your Bible has them (look them up).
4. Names. Bible names exactly as in your language's Bible (check with `vl.py`). Other people and places: the standard form in your language (ja: katakana, and kanji for Chinese/Japanese names such as 孔子, 蔡倫, 鄭和; ko: standard Hangul such as 공자, 채륜; id/ceb: as commonly written, Chinese names in pinyin as in the English). On first mention of a lesser-known Western name you may add the Latin spelling in parentheses (ja/ko only).
5. Style: warm, clear storytelling for ordinary church members, short sentences, no academic jargon. ja: です・ます体. ko: 합니다체 (존댓말). id: good standard Indonesian, natural and warm, not stiff. ceb: natural everyday Cebuano as spoken and written in the Visayas and Mindanao; common English loanwords for technical things are fine (computer, internet, telescope), but the prose must be Cebuano, not Tagalog and not English.
6. No Chinese characters may remain in ko/id/ceb text (except the note tags). No English left untranslated except proper names and titles of works with no established translation (keep book titles in the original with a translation in parentheses when helpful).
7. Typography: ja uses 「」『』、。 and full-width punctuation; ko/id/ceb use “ ” ‘ ’ and the apostrophe ’ (never the straight ' or "). JSON must be valid.

## Glossary (use consistently)
| English | ja | ko | id | ceb |
|---|---|---|---|---|
| God | 神 | 하나님 | Allah | Dios |
| the LORD | 主 | 여호와 | TUHAN | GINOO |
| the Lord (Jesus) | 主 | 주님 / 주 | Tuhan | Ginoo |
| Jesus Christ | イエス・キリスト | 예수 그리스도 | Yesus Kristus | Jesu-Cristo |
| Holy Spirit | 聖霊 | 성령 | Roh Kudus | Balaang Espiritu |
| gospel | 福音 | 복음 | Injil | Maayong Balita |
| kingdom of God | 神の国 | 하나님의 나라 | Kerajaan Allah | Gingharian sa Dios |
| salvation | 救い | 구원 | keselamatan | kaluwasan |
| church | 教会 | 교회 | gereja | simbahan (iglesia for the universal church) |
| self-centered / self | 自己中心 / 自我 | 자기중심 / 자아 | berpusat pada diri sendiri / keakuan | nakasentro sa kaugalingon / kaugalingon |
| let Jesus be King | イエスを王とする | 예수님을 왕으로 모시다 | biarlah Yesus menjadi Raja | himoa si Jesus nga Hari |
| small group | 小グループ | 소그룹 | kelompok kecil | gamayng grupo |
| overcomer | 勝利者 | 이기는 자 | pemenang | mananaog |
| era / line of civilization | 時代 / 文明の流れ | 시대 / 문명의 줄기 | zaman / jalur peradaban | panahon / linya sa sibilisasyon |
| story / invention card | 物語 / 発明カード | 이야기 / 발명 카드 | kisah / kartu penemuan | sugilanon / kard sa imbensyon |
| 586 BC / AD 313 / c. 2000 BC | 紀元前586年 / 西暦313年（文脈が明らかなら313年） / 紀元前2000年ごろ | 주전 586년 / 주후 313년 / 주전 2000년경 | 586 SM / 313 M / sekitar 2000 SM | 586 BC / AD 313 / mga 2000 BC |
| century | 世紀 | 세기 | abad ke-… | siglo |
Bible versions: ja 口語訳, ko 개역한글판, id Alkitab Yang Terbuka (AYT), ceb Ang Pulong sa Dios (APSD).

## Finish
Run the checker on everything in your slice until all print `OK`. Reply with at most five lines: which files you wrote, that the checks are OK, and anything you were unsure about (terms, names). Do not paste translations in your reply.
