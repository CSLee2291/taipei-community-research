# Sprint E12：Dashboard、網站與離線CI

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

Dashboard、網站與離線CI，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E08–E11具可發布資料或明確缺件標記。

## 3. 資料來源（Data sources）

同版通過驗證資料、統計資格規則及現有React/vinext/Google Maps程式。

## 4. 任務（Tasks）

新增歷史與前瞻篩選、證據狀態及來源；區分交換下載與正式統計；整合離線新層驗證，保留手動研究流程。

## 5. 交付物（Deliverables）

前端功能、測試、無障礙紀錄與離線CI驗證。

## 6. 驗收條件（Acceptance criteria）

未審、合成及承諾不混入成果；無候選人評比；保留Google Maps；build/test/lint及跨裝置有執行紀錄。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
node research/scripts/build-static-site.mjs
cd dashboard
npm ci
npm test
npm run lint
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

研究者核對統計口徑；前端審核者核對手機、桌面、鍵盤及地圖替代資訊。

## 9. 停止條件（Stop conditions）

測試失敗、資料資格不明、破壞既有功能或要求新增排程外部抓取時停止發布。

回到[本研究Sprint索引](README.md)。
