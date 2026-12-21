# Sprint E09：服務合作可行性

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

服務合作可行性，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E05–E08；先有可追溯里與協會關係。

## 3. 資料來源（Data sources）

政策原文、服務紀錄、關係證據、資源及權責資料。

## 4. 任務（Tasks）

建立協會政策對應；評估資源、權責、對象、時程及風險；分開潛在與既有合作。

## 5. 交付物（Deliverables）

CommunityPolicyAlignment CSV/JSON、機會與限制說明。

## 6. 驗收條件（Acceptance criteria）

只評估服務及專案，不對候選人打分或排名；核定不當已完成能力證據；關聯里與協會一致。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

社區合作及方法審核者檢查證據、限制與利益衝突。

## 9. 停止條件（Stop conditions）

只有名稱、政策文字相似或服務區不明時停止正式可行性結論。

回到[本研究Sprint索引](README.md)。
