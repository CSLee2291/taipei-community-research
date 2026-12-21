# Sprint E05：當選人公報政見轉錄

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

當選人公報政見轉錄，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E03及E04。

## 3. 資料來源（Data sources）

2026官方里長選舉公報原PDF；宣傳品與社群不能替代原文。

## 4. 任務（Tasks）

每項承諾配置POL ID；保留原文、原序與頁碼，摘要分欄；不清晰文字及缺件留TODO。

## 5. 交付物（Deliverables）

VillageChiefPolicy CSV/JSON、逐項審核表及36里覆蓋清單。

## 6. 驗收條件（Acceptance criteria）

每項可回到公報畫面；摘要不擴張承諾；政策數量由原文決定，不為補齊里數而捏造政策。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

第二人逐項對照PDF；OCR僅輔助，不清楚的字不自動定稿。

## 9. 停止條件（Stop conditions）

候選人身分、候選號碼或原文不明時停止該筆；不得以推測完成。

回到[本研究Sprint索引](README.md)。
