# 臺北市社區發展協會研究

這是一個長期、開源且可重製的臺北市社區發展協會研究平台，第一階段聚焦萬華區，研究期間為 2023–2026。

本 Repository 同時是研究資料庫、方法文件、互動式 Dashboard、公開網站與研究報告的單一版本來源。所有正式事實必須有可驗證來源；無法確認的資料維持空白並記錄限制，不使用 AI 推測補齊。

## V2升級：E01程式驗證完成，待人工驗收

2026-12-21新增2027–2030前瞻研究框架，保留2023–2026歷史資料。本輪只實作E01：現況稽核、十組空白CSV／JSON／schema、來源與TODO登錄、離線驗證器、30項正負測試，以及E02–E13規格。十組新表全部零筆，不代表36里選果、公報政見或政策成果已完成研究。

[現況稽核](docs/research-audit-2026-12.md)區分名冊資料、政府核定、完成成果、合成示例、缺值與待人審事項。核定不等於完成，未匹配不等於沒有服務；新層不評分或排名候選人，正式SDG對應須人工審核。

新入口：[研究方法](docs/election2026-methodology.md)、[十表資料字典](docs/election2026-data-dictionary.md)、[E01–E13規格](docs/sprints/election2026/README.md)、[驗證紀錄](docs/research-v2-validation-2026-12.md)。2026-12-22已在GitHub Actions完整checkout，以Python 3.12.16完成22項必要命令、30項Python測試與2項Dashboard測試；重製後tracked diff為空。修正只涉及CommunityActivities.json封套生成時間，50筆核定方案records不變。

人工方法／隱私／資料契約審核仍待完成（TODO-E26-015）。另有38項npm依賴弱點警告，`npm audit --json`退出1，列TODO-E26-016供人工安全審查；CI成功不代表安全核准。PR #18保留Draft，不自動合併，E02–E13未執行。完整命令、固定提交、run及artifact證據見驗證紀錄。

## 目前成果

- 以萬華區公所 2026-02-12 官方名冊確認 33 筆萬華區社區發展協會，並以社會局全市資料交叉比對其中 31 筆。
- 完成 Sprint 1 主檔：33 筆 `CommunityProfile` CSV／JSON、協會清冊、個別 Markdown 檔案與資料品質報告。
- 完成 Sprint 2 活動層：轉錄 2023–2026 臺北市社會局核定表 50 筆方案，涵蓋 18 個協會；其餘 15 個協會列入來源 TODO。
- 建立活動年度／類型統計、33 協會來源覆蓋矩陣、CSV／JSON 與 Dashboard 資料。
- 建立 CSV、JSON、JSON Schema 與六工作表人工檢閱檔。
- 建立 Google Maps 整合的萬華研究 Dashboard。
- 建立資料驗證、JSON 匯出、網站、報告、Release 與 GitHub Pages 工作流程。
- 建立研究方法、資料字典、評分模型與 Sprint 驗收規範。

活動資料已排除合成示例，但目前只證明政府核定與預定期間，不證明方案已完成。獎項、補助、SDG 與 AI 排名資料仍為清楚標示的合成教學示例，不代表任何協會的真實成果，也不得用於正式排名。

## 專案入口

| 文件／路徑 | 用途 |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Codex 與研究代理必須遵守的永久規則 |
| [`PROJECT_SPEC.md`](PROJECT_SPEC.md) | 資料、研究、Dashboard、網站、報告與 Release 規格 |
| [`docs/sprints/README.md`](docs/sprints/README.md) | Sprint 1–6 的交付與驗收條件 |
| [`docs/methodology.md`](docs/methodology.md) | 研究方法與證據標準 |
| [`docs/activity-research.md`](docs/activity-research.md) | 2023–2026 活動查核與 33 協會覆蓋矩陣 |
| [`docs/activity-statistics.md`](docs/activity-statistics.md) | 核定方案年度與類型統計 |
| [`docs/evaluation-model.md`](docs/evaluation-model.md) | 可解釋評分模型與公平性護欄 |
| [`docs/data-dictionary.md`](docs/data-dictionary.md) | 歷史六組與前瞻十組資料集定義 |
| [`ROADMAP.md`](ROADMAP.md) | 目前進度與下一階段 |
| [`CHANGELOG.md`](CHANGELOG.md) | 可追蹤的專案變更 |

## Repository 結構

| 路徑 | 用途 |
| --- | --- |
| `data/` | 外部、原始、schema、CSV、JSON 與處理後研究資料 |
| `docs/` | 方法、資料字典、評分、Sprint 與治理文件 |
| `dashboard/` | 互動式研究 Dashboard |
| `website/` | GitHub Pages 靜態網站 |
| `report/` | 萬華研究報告與 33 份協會檔案 |
| `research/` | 來源登錄、ID 映射與研究轉換程式 |
| `scripts/` | Repository 層級自動化入口說明 |
| `.github/workflows/` | CI/CD、資料驗證、報告與部署 |

## 本機驗證

需要 Node.js 22.13 以上；報告圖表與出版流程使用 Python 3.12。

```bash
node research/scripts/check-markdown-links.mjs
node research/scripts/validate-data-layer.mjs
node research/scripts/export-data-layer-json.mjs --check
node research/scripts/build-wanhua-database.mjs
node research/scripts/build-community-activities.mjs
node research/scripts/build-static-site.mjs

cd dashboard
npm ci
npm test
npm run lint
```

完整資料同步、JSON 匯出、Dashboard artifact、研究報告與 Release 都從 GitHub Actions 的 **Run workflow** 由使用者觸發。研究資料不設定每日自動更新。

## 研究原則

1. 每個正式事實皆可回溯至來源與處理步驟。
2. 來源原值、正規化值與衍生結果分層保存。
3. 查無資料不等於沒有活動或未營運。
4. 合成示例不得進入正式分析、圖表或排名。
5. AI 只能輔助抽取與檢查，正式判斷需人工覆核。
6. 不提交敏感資料、私人聯絡資訊或任何憑證。

## 授權

本 Repository 原創程式與文件採 [MIT License](LICENSE)。第三方資料依其原始授權條款使用；MIT License 不會取代政府開放資料或其他來源的權利與歸屬要求。

## 前瞻層驗證

```bash
python -m pip install -r research/requirements-election2026.txt
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
```

新驗證器檢查CSV／JSON、JSON Schema、主外鍵、來源校驗、合成隔離、人工審核狀態與證據語意，不取代上方歷史六表驗證。E02–E13尚未執行；研究蒐集仍須使用者手動授權，不新增排程外部蒐集。

E01完整補驗入口（需Python 3.12及完整Git歷史）：

```bash
python research/scripts/run-e01-validation.py
```

執行器涵蓋前瞻層、歷史資料、靜態網站、Dashboard npm ci／test／lint／build及資料保留檢查，逐項保留命令與退出碼。獨立E01 workflow僅針對PR #18／指定分支驗證，保留既有手動研究workflow、不新增schedule，也不自動核准或合併。安全稽核是額外診斷，須人工處理其結果。
