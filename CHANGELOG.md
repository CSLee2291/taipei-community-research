# 變更紀錄

本專案所有重要變更都記錄於此。格式參考 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)，開始發布版本化成果後採用[語意化版本](https://semver.org/lang/zh-TW/)。

## [尚未發布]

### V2.0 E01補驗 — 2026-12-22

- 以既有活動builder修正CommunityActivities.json封套generated_at為可重製固定值；50筆政府核定方案records及全部歷史來源不變，核定不等於完成。
- 新增E01完整checkout驗證執行器與獨立唯讀workflow；既有八個workflow與手動研究流程不變，不新增排程外部蒐集。受限的一次性時間戳提交job完成後已移除，不保留寫入權限。
- 在Python 3.12.16實際執行22項必要命令、30項Python測試、2項Dashboard測試、建置與lint，全部退出0；重製後tracked diff為空。三個工作流程於提交8b6deb9cae136415941e47fed180687131ca3057均成功，證據見驗證紀錄。
- 明列額外npm audit診斷退出1及38項依賴弱點（1 low、17 moderate、16 high、4 critical）；未執行audit fix或改動套件鎖檔，不把CI成功當成安全核准。
- 更新驗證文件、README、ROADMAP與E01規格；保留初次受阻歷程，TODO-E26-014解除、TODO-E26-015仍待人審，新增安全審查TODO-E26-016。
- PR #18重新開啟並保留Draft；E02–E13未執行。未合併、未啟用auto-merge、未刪除工作分支。

### V2.0 E01 — 2026-12-21

- 新增2026年12月現況稽核，區分既有名冊、50政府核定方案、未確認完成成果、合成示例、缺值與人工待審。
- 新增2027–2030前瞻層十組CSV／JSON／JSON Schema、來源及審核契約；目前全為零筆，不填造當選人、政見或SDG結論。
- 新增官方入口登錄、15項具體TODO、離線驗證器與30項隔離正負測試，涵蓋主外鍵、缺值、來源定位、合成隔離、SDG人審與核定／完成區分。
- 新增E01–E13規格；只實作E01，E02–E13未執行。
- 更新專案規格、README、ROADMAP、資料字典；修正Sprint索引仍稱歷史活動為合成示例的過時文字。
- 保留AGENTS、歷史資料、既有workflow與前端程式；不新增排程外部蒐集，不自動合併。
- 完整工作樹無法取得造成既有驗證受阻，人工驗收尚未完成；如實記錄，不將新層測試當成整庫通過。本次不是正式研究成果Release。

### 新增

- Codex 專案總指令 `AGENTS.md`，規範繁體中文、官方來源、禁止捏造、合成資料隔離及里程碑流程。
- `PROJECT_SPEC.md`，整合研究方法、資料來源、SDG、AI 評分、Dashboard、網站、報告、自動化、命名及 Release 規格。
- Sprint 1–6 執行手冊與真實進度標記，明確區分官方名冊成果、原型與待研究項目。
- 八個 GitHub Actions workflows，涵蓋建置、資料驗證、JSON 匯出、Dashboard、報告、GitHub Pages、Release 與手動完整同步。
- Dependabot 的 GitHub Actions 與 Dashboard npm 每週相依套件檢查。
- Markdown 連結檢查、資料層 JSON 匯出、GitHub Pages 靜態網站及研究報告產生程式。
- Repository 層級 `scripts/` 使用說明與本機驗證入口。
- 長期研究 Repository 結構、授權、專案目標、工作原則與資料處理指引。
- 社區、活動、SDG、獎項、補助的正規化 CSV schema 與整合 Profile JSON Schema。
- 版本化臺北市政府開放資料快照、萬華來源登錄與穩定 ID 映射。
- 萬華區公所 2026-02-12 官方名冊快照、隱私最小化轉錄及檔案校驗資訊。
- Sprint 1 萬華區 33 筆 `CommunityProfile` CSV／JSON、協會清冊、處理後 JSON、研究總覽、資料品質報告與個別協會檔案。
- Sprint 2 萬華區 2023–2026 活動資料：50 筆臺北市社會局核定方案、CSV／JSON、來源轉錄與來源登錄。
- 活動年度／類型統計、33 協會來源覆蓋矩陣、協會官網／Facebook TODO 清單與 Dashboard 活動資料。
- 萬華互動式研究 Dashboard，包含篩選、座標、時間分布、資料詳情與 JSON 下載。
- Google Maps 同步選取、多點標記、位置與大眾運輸路線整合。
- CSV、JSON、JSON Schema、原始資料規範、六工作表檢閱檔、研究方法、評分模型與資料字典。

### 變更

- README、ROADMAP、研究協定及各工作區入口文件改為繁體中文。
- README、ROADMAP、研究方法與來源登錄依區公所 33 筆官方名冊及社會局 31 筆交叉比對結果更新。
- 地址在兩個官方來源間不一致時，不沿用全市資料的舊址座標；缺值與待定位項目改以 TODO 揭露。
- `CommunityActivities` schema 升至 1.1.0，擴充志工、生態、防災、數位、青年與食物等活動類型；正式活動排除合成示例。
- 核定表的預計受益人數只保留於來源註記，不寫入實際 `participant_count`，並明示核定不等於完成。
- 清除獎項、SDG 與補助教學示例中指向已移除活動示例的可選外鍵，維持資料層參照完整性。
- 研究資料完整同步、匯出、Dashboard 與報告更新改為使用者手動觸發，不設定每日資料排程。
- 修正 Dashboard Sites Vite plugin 被 `.gitignore` 排除、導致乾淨 GitHub Actions runner 無法建置的問題。
