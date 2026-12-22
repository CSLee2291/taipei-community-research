# Sprint E01：現況稽核與研究契約

規格日期：2026-12-21。2026-12-22更新：已實作且完整checkout程式驗證通過；人工方法／隱私／契約審查及依賴安全審查待完成，不宣稱全部驗收完成。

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

新表全部零筆；不把核定當完成；實際與受阻測試分列；歷史研究紀錄、AGENTS及既有workflow不變；後續Sprint未執行。

2026-12-22依使用者補驗授權，只將CommunityActivities.json封套generated_at同步至原builder的固定值；50筆records不變。另新增E01專用唯讀驗證workflow及執行器，既有手動workflow未改、不新增排程外部蒐集，不代表E12已執行。驗證及安全警告詳見[補驗紀錄](../../research-v2-validation-2026-12.md)。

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

完整補驗入口：`python research/scripts/run-e01-validation.py`。此入口在Python 3.12執行上述命令、靜態網站建置、Dashboard npm ci／test／lint／build、資料保留檢查與嚴格git diff，逐項保留退出碼。另以`npm audit --json`保存安全診斷，不自動修復依賴。

## 8. 人工審核（Human review requirements）

專案負責人審核方法、隱私與資料契約（TODO-E26-015）。完整checkout補驗已解除TODO-E26-014；38項npm依賴弱點警告另列TODO-E26-016，須人工評估、修補或記錄風險接受；CI綠燈不代表安全核准。

## 9. 停止條件（Stop conditions）

本次補驗授權完成PR #18修復、驗證與文件更新後停止，不合併、不啟用auto-merge、不刪分支。人工審核或安全評估未完成時保留Draft並明列阻礙；E02–E13未執行。

回到[本研究Sprint索引](README.md)。
