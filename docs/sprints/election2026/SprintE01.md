# Sprint E01：現況稽核與研究契約

規格日期：2026-12-21。狀態：已實作；尚待完整工作樹驗證及人工審查，不宣稱驗收完成。

## 1. 目標（Objective）

現況稽核與研究契約，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

既有AGENTS、專案規格、方法及歷史資料。

## 3. 資料來源（Data sources）

固定基線commit的名冊、核定方案、處理後資料、schema、腳本、workflow及前端；官方選舉入口只登錄線索。

## 4. 任務（Tasks）

核對33/31/50/18/15及證據邊界；建立十表空白契約、來源和TODO登錄；完成驗證與後續規格；更新文件並提交PR。

## 5. 交付物（Deliverables）

稽核報告、十表CSV/JSON/schema、驗證器、測試、E01–E13規格及PR。

## 6. 驗收條件（Acceptance criteria）

新表全部零筆；不把核定當完成；實際與受阻測試分列；歷史資料、AGENTS及workflow不變；後續Sprint未執行。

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

專案負責人審核方法、隱私與資料契約；完整checkout補跑既有驗證。

## 9. 停止條件（Stop conditions）

PR建立後停止，不合併；來源、權限或環境阻礙明列，不宣稱驗收完成。

回到[本研究Sprint索引](README.md)。
