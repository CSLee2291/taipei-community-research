# 變更紀錄

本專案所有重要變更都記錄於此。格式參考[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)，開始發布版本化成果後採用[語意化版本](https://semver.org/lang/zh-TW/)。

## [尚未發布]

### 官方來源更新與PR #18合併 — 2026-12-22

- 依使用者明確指示，將已驗證的PR #18合併至main，提交81cbb06c0e7526474e96330c94abff0727768140；不啟用auto-merge、不刪除原分支。人工方法及38項依賴弱點待辦仍保留。
- 另於PR #19查核官方新近性：取得2026-07-14區公所32筆名冊、2026-12-04正式當選公告與36份里別公報，保存URL、原件SHA256、頁數及存取結果。
- 全市協會CSV與原2026-03-31檔案逐位元組相同，仍為371筆全市、31筆萬華；沒有把存取日當成資料更新日。
- 新版32筆名冊另存待覆核快照，沿用COM ID；比對出5處地址、5處屆次變更及COM-0027本次未列入。原33筆歷史主檔保留，不推定協會解散。
- VillageProfile及VillageElection2026各新增36筆非合成draft／pending紀錄，保留來源定位；官方代碼、有效期、候選號碼及任期缺值不猜補。正式選舉統計仍0，其餘八表維持scaffold-only。
- 來源schema向後相容新增downloaded_pending_review狀態，不放寬正式verified_snapshot或人工核准條件。來源登錄由3筆增為44筆；新增TODO-E26-017至020。
- 新增離線重製與歷史保留檢查腳本。臨時來源下載／受限提交job改為唯讀離線驗證；沒有schedule，既有workflow保持不變。
- 115年既有核定表網址404，保留50筆歷史核定方案，揭露最新完整性未知；不當作完成活動。公報取得不代表政見轉錄或SDG研究已完成。
- 記錄Pages部署設定查詢404；靜態建置成功不等於公開網站已更新。更新README、ROADMAP、來源更新報告及E02–E04部分進度，未將後續Sprint勾選完成。

### V2.0 E01補驗 — 2026-12-22（本節保留當時狀態）

- 以既有活動builder修正CommunityActivities.json封套generated_at為可重製固定值；50筆政府核定方案records及全部歷史來源不變，核定不等於完成。
- 新增E01完整checkout驗證執行器與獨立唯讀workflow；既有八個workflow與手動研究流程不變，不新增排程外部蒐集。受限的一次性時間戳提交job完成後已移除，不保留寫入權限。
- 在Python 3.12.16實際執行22項必要命令、30項Python測試、2項Dashboard測試、建置與lint，全部退出0；重製後tracked diff為空。三個工作流程於提交8b6deb9cae136415941e47fed180687131ca3057均成功，證據見驗證紀錄。
- 明列額外npm audit診斷退出1及38項依賴弱點（1 low、17 moderate、16 high、4 critical）；未執行audit fix或改動套件鎖檔，不把CI成功當成安全核准。
- 更新驗證文件、README、ROADMAP與E01規格；保留初次受阻歷程，TODO-E26-014解除、TODO-E26-015仍待人審，新增安全審查TODO-E26-016。
- 當時PR #18重新開啟並保留Draft，E02–E13未執行。後續使用者授權合併及來源更新另見本頁最新章節，不回填為當時已完成。

### V2.0 E01 — 2026-12-21

- 新增2026年12月現況稽核，區分既有名冊、50政府核定方案、未確認完成成果、合成示例、缺值與人工待審。
- 新增2027–2030前瞻層十組CSV／JSON／JSON Schema、來源及審核契約；初始化全為零筆，不填造當選人、政見或SDG結論。
- 新增官方入口登錄、15項具體TODO、離線驗證器與30項隔離正負測試，涵蓋主外鍵、缺值、來源定位、合成隔離、SDG人審與核定／完成區分。
- 新增E01–E13規格；當時只實作E01，E02–E13未執行。
- 更新專案規格、README、ROADMAP、資料字典；修正Sprint索引仍稱歷史活動為合成示例的過時文字。
- 保留AGENTS、歷史資料、既有workflow與前端程式；不新增排程外部蒐集，不自動合併。
- 當時完整工作樹無法取得造成既有驗證受阻，人工驗收未完成；如實記錄，不將新層測試當成整庫通過。不是正式研究成果Release。

### 新增

- Codex專案總指令AGENTS.md，規範繁體中文、官方來源、禁止捏造、合成隔離及里程碑流程。
- PROJECT_SPEC.md，整合方法、來源、SDG、AI評分、資料、Dashboard、網站、報告、自動化、命名及Release規格。
- Sprint 1–6執行手冊與真實進度，區分官方名冊成果、原型與待研究項目。
- 八個GitHub Actions workflows，涵蓋建置、資料驗證、JSON匯出、Dashboard、報告、GitHub Pages、Release與手動完整同步。
- Dependabot每週檢查GitHub Actions及Dashboard npm相依套件。
- Markdown連結檢查、JSON匯出、靜態網站及報告產生程式；Repository層級scripts入口。
- 長期研究Repository結構、授權、目標、工作原則與資料處理指引。
- 社區、活動、SDG、獎項、補助CSV schema與整合Profile JSON Schema。
- 版本化政府開放資料、來源登錄、穩定ID映射及隱私最小化轉錄。
- 2026-02-12區公所名冊快照與校驗資訊；歷史33筆Profile、協會清冊、總覽、品質報告與個別檔案。
- 2023–2026共50筆社會局核定方案、CSV／JSON、來源轉錄及登錄。
- 活動年度／類型統計、33協會來源覆蓋矩陣、官網／Facebook TODO及Dashboard活動資料。
- 響應式Dashboard，包含篩選、座標、時間分布、詳情、JSON下載、Google Maps同步選取與交通路線。
- CSV、JSON、JSON Schema、原始資料規範、六工作表檢閱檔、方法、評分模型與資料字典。

### 變更

- README、ROADMAP、研究協定及入口文件改為繁體中文。
- 歷史文件依區公所33筆名冊及社會局31筆交叉比對更新。
- 地址不一致時不沿用舊址座標；缺值與待定位列TODO。
- CommunityActivities schema升至1.1.0，擴充志工、生態、防災、數位、青年與食物類型，正式活動排除合成示例。
- 預計受益人數只留來源註記，不填實際participant_count，核定不等於完成。
- 清除教學示例指向已移除活動示例的可選外鍵，維持參照完整性。
- 完整同步、匯出、Dashboard及報告改為使用者手動觸發，不設定每日研究資料排程。
- 修正Dashboard Sites Vite plugin被.gitignore排除、導致乾淨Actions runner無法建置的問題。
