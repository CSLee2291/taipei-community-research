# Sprint E11：2027–2030實施追蹤

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

2027–2030實施追蹤，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E05政策鍵穩定，E09與E10範圍經核准。

## 3. 資料來源（Data sources）

政府計畫、核定、執行與結案報告及具可核對日期的服務證據。

## 4. 任務（Tasks）

只依手動授權逐期新增觀察；區分計畫、核定、進行及完成；更正保留版本。

## 5. 交付物（Deliverables）

PolicyImplementation CSV/JSON、期間報告與缺證據紀錄。

## 6. 驗收條件（Acceptance criteria）

未來觀察不提前填完成；完成具成果來源、實際結束日期及人審；預計人數不填實際值；無排程蒐集。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

成果研究者核對執行與指標，第二人抽查完成紀錄。

## 9. 停止條件（Stop conditions）

只有承諾或核定、觀察日未到或未獲手動授權即停止相關實施判定。

回到[本研究Sprint索引](README.md)。
