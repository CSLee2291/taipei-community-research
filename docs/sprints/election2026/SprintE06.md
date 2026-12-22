# Sprint E06：服務主題分類

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

服務主題分類，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E05政策原文可追溯。

## 3. 資料來源（Data sources）

已核對公報、既有活動分類與公開服務分類方法。

## 4. 任務（Tasks）

訂定受控詞彙、定義及納入排除規則；配置PCAT ID；保留未分類null及歧義裁決。

## 5. 交付物（Deliverables）

PolicyCategory CSV/JSON、分類規則及政策分類審核紀錄。

## 6. 驗收條件（Acceptance criteria）

分類可重製、階層無循環、不含政治立場或個人優劣；未審分類不列正式統計。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

方法審核者處理歧義，第二人覆核重大分歧。

## 9. 停止條件（Stop conditions）

原文不足或分類要求猜測政治意圖時停止，不強制分類。

回到[本研究Sprint索引](README.md)。
