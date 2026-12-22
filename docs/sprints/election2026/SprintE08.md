# Sprint E08：政見與SDG潛在關聯

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

政見與SDG潛在關聯，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E05與E06。

## 3. 資料來源（Data sources）

公報原文、聯合國SDG目標及細項定義、公開方法。

## 4. 任務（Tasks）

提出候選對應、理由及可測指標；核對目標與細項；由人員審查，保留未審及拒絕紀錄。

## 5. 交付物（Deliverables）

PolicySDGsMapping CSV/JSON與人工審核紀錄。

## 6. 驗收條件（Acceptance criteria）

正式對應皆有角色、日期與理由；AI建議不能自動核准；承諾不算SDG成果或達成率。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

SDG方法審核者逐項核對；重大歧義第二人審查。

## 9. 停止條件（Stop conditions）

缺公報、目標來源或人工核准時停止正式對應，只留候選狀態。

回到[本研究Sprint索引](README.md)。
