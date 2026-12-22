# Sprint E10：需求與服務缺口

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

需求與服務缺口，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E07、E09及明確評估期間。

## 3. 資料來源（Data sources）

里級人口需求、可驗服務供給與可近用性資料；政見只作需求主張線索。

## 4. 任務（Tasks）

定義需求、供給、單位及分母；區分證據缺口、潛在缺口與確認服務不足；保存兩類來源。

## 5. 交付物（Deliverables）

CommunityServiceGap CSV/JSON、缺口方法與補件TODO。

## 6. 驗收條件（Acceptance criteria）

確認缺口須需求及供給證據與人審；15未匹配協會不等於15服務缺口；缺資料不填零服務。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

服務研究者核對期間、分母、單位及來源可比性，重要結論雙人覆核。

## 9. 停止條件（Stop conditions）

需求或供給任一證據不足時不得標記confirmed_service_gap。

回到[本研究Sprint索引](README.md)。
