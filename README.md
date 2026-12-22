# 321人類文明史

以神的創造與救恩歷史為主幹，以人類文明的發明發展為枝子，看見神在歷史中拯救人、建立祂的國。純靜態 PWA，部署於 GitHub Pages。

- 主幹：十二個時代，每個時代十篇故事（`src/uNN*.json`，同一時代可分成幾個檔）
- 枝子：十二條文明線，每條十二張發明卡（`src/lNN.json`）
- 雙軌長河：`src/events.txt`（s＝救恩主軸，c＝人類文明）
- 重製：`python3 tools/build.py [和合本資料夾]`，產生 `data/`、`index.html`、`sw.js`、`version.json`
- 經文：和合本，由 321互動聖經的經文資料機械取出，不手打；`{{書 章:節}}` 取整節，`{{書 章:節|其中一段}}` 取節內一段並核對；和合本全文不放進本 repo
- 四類標記：每篇的 `notes` 逐則標明 經（聖經記載）、史（歷史事實）、思（信仰省思）、考（傳說待考），`src` 列參考來源
- 朗讀與背景音樂：`tts321.js`、`bgm321.js`、`spk.css`，與 321世界歷史同一份
- 主視覺與圖示：目前是 `tools/art.py` 產生的暫用圖；正式主視覺到了以後換掉 `img/cover.jpg` 與各 icon
- 署名：貴格會新埔教會 · 國度321空中團契

## 目前內容

- 十二個時代，共 120 篇主幹故事（全部完成）
- 十二條文明線，共 144 張發明卡（全部完成）
- 十二個時代的對照年表（長河）

## 簡體版與獎章（1.3 版起）

- 簡體版放在 `sc/`，由 `tools/build.py` 用 `tools/sc321.py` 整份轉出（只轉字、不換詞，經文也只轉字）。建置需要 `pip install opencc-python-reimplemented`；沒有裝就只出繁體版。
- 右上角「简／繁」按鈕在兩版之間切換，停在同一篇。兩版共用同一份閱讀進度。
- 「我的」分頁有讀書獎章：每個時代、每條文明線各一枚，另有起步、走完長河、文明樹、得勝者四枚。

## 小測驗與使用手冊（1.3 版起）

- 小測驗：`src/quizNN.txt`，每篇故事五題，格式 `題目|正確答案|錯誤一|錯誤二`（App 會打亂選項）。答對四題算通過。
- 英文版放在 `en/`，由 `tools/build_en.py` 產生（`build.py` 最後會自動執行）。介面字串在 `tools/en_ui.py`；內容在 `src/en/`：`meta_en.py`（時代、文明線）、`events.txt`（長河，行數與順序要和中文相同）、`maps_en.py`、`uNN.json`（故事）、`lNN.json`（發明卡）、`quizNN.txt`。英文檔只放翻譯的文字欄位，年代、連結、分類都取自中文來源。還沒翻譯的故事和發明卡不會出現在英文版。英文經文用 World English Bible（公有領域），寫成 `{{Gen 1:1}}` 或 `{{Gen 4:9|片段}}`，建置時自動帶入並核對。
- 使用手冊：`manual.html`（繁）、`sc/manual.html`（簡），由 `tools/manual.py` 產生；截圖由 `tools/manshots.py` 產生（先在專案根目錄開 `python3 -m http.server 8765`）。畫面有改動時，重跑這兩支。

## 歷史地圖（1.4 版起）

- 內容在 `src/maps_src.py`（點的座標、路線、每一站的說明）。入口在首頁「歷史地圖」。
- 海岸線 `src/mapland.json` 由 `tools/mapland.py <放 land-50m.geojson、land-110m.geojson 的資料夾>` 產生（資料是 Natural Earth，公有領域；需要 `pip install shapely`）。只有改了某張地圖的範圍 `bb` 才要重跑，平常建置不必。
