# Sprint E13：研究報告與發布審查

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

研究報告與發布審查，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E02–E12必要驗收完成；未完成項目仍公開列待辦。

## 3. 資料來源（Data sources）

同版資料、來源、授權、人工審核與測試紀錄。

## 4. 任務（Tasks）

生成可重製報告、限制與引用；核對CSV/JSON/網站一致；準備release notes與回復方法，經人員授權發布。

## 5. 交付物（Deliverables）

版本化研究報告、資料包、驗證紀錄與發布PR。

## 6. 驗收條件（Acceptance criteria）

結論可追溯至日期、頁碼與授權；歷史／前瞻分離；未執行測試如實標記；不自動合併。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
node research/scripts/validate-data-layer.mjs
node research/scripts/export-data-layer-json.mjs --check
node research/scripts/build-wanhua-database.mjs
node research/scripts/build-community-activities.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

方法、資料、隱私及發布負責人核准；重要結論第二人回溯原件。

## 9. 停止條件（Stop conditions）

來源、授權、必要人審或驗證缺一即停止正式發布並建立修復TODO。

回到[本研究Sprint索引](README.md)。
