# 研究現況稽核：2026年12月

稽核日：2026-12-21。Repository：CSLee2291/taipei-community-research。
固定基線：`1bfd0e2043c2b624990eab575b11baff968e3644`；main當時最後提交日期為2026-08-03。稽核只執行E01；後續研究未完成。

## 1. 方法與可重製範圍

透過GitHub連接器讀取規範、資料、腳本、workflow及前端，核對實際檔案而不是只沿用README。已讀AGENTS、PROJECT_SPEC、README、ROADMAP、CHANGELOG、研究方法、資料字典、評分模型及Sprint索引。

容器直接執行git讀取失敗：`Could not resolve host: github.com`。因此未取得完整checkout，不能聲稱重跑整庫pipeline或重新下載全部政府原件。下列33/31是對既有主檔、清冊與比對旗標的檔案稽核；31不代表本輪重新執行兩份政府原始名冊join。50/18另將來源CSV的source_record_id與community_id兩欄轉錄至暫存檔重算，與已提交統計一致；這不是原CSV的位元組下載校驗。完整重製列TODO-E26-014。

## 2. 基線核對

| 項目 | 實際檔案觀察 | 判定與限制 |
| --- | ---: | --- |
| 協會主檔 | 33 | `CommunityProfile`、區公所名冊及處理後主檔一致；不等於目前皆營運 |
| 既有全市名冊交叉比對 | 31 | 處理後檔旗標及quality_summary一致；COM-0032、COM-0033只有區公所來源 |
| 政府核定方案 | 50 | 來源轉錄50個唯一source_record_id；不等於完成活動 |
| 匹配核定方案的協會 | 18 | 50列community_id去重；不是全部服務供給母體 |
| 未匹配協會 | 15 | 33減18；只能說本次來源未匹配，不能說沒有活動或服務 |
| 可由本資料確認的完成場次 | 未知 | 核定表不提供完成證據；不得填0場或50場 |

年度核定方案：2023年5筆、2024年30筆、2025年10筆、2026年5筆。這是目前蒐集來源的分布，不代表各年度所有實際活動總量。

主要檔案證據：
- `research/sources/wanhua-district-office-roster-2026-02-12.csv`
- `data/csv/CommunityProfile.csv`及`data/json/CommunityProfile.json`
- `data/processed/wanhua-community-associations.json`
- `research/sources/wanhua-community-activity-approvals-2023-2026.csv`
- `research/sources/wanhua-community-activity-sources.json`
- `data/processed/wanhua-community-activity-statistics.json`
- `docs/community-list.md`及`docs/activity-research.md`

## 3. 證據類別與缺值

已驗證身分／名冊：33筆主檔標記verified，但organization_status仍unknown。主檔15筆有座標、28筆有成立日期、27筆有立案字號；33筆涉及25個地址所在里，不能等同服務36里中的25里。

政府核定：50筆正式方案是非合成、政府來源A級，但證據用途只到核定與預定期間。實際participant_count保持null；預計受益人數留在來源註記。A級來源不會自動使成果判斷成立。

合成示例：Awards 1筆、SDGs 2筆、Funding 1筆、AIRanking 3筆，共7筆，均不可進正式統計、排名或研究結論。它們不是已驗證獎項、補助成效、SDG成果或社區真實評價。

缺資料：15個未匹配協會仍需查證；協會自主管理官網／Facebook身分未完成確認。地址差異或缺少來源的座標不得猜補。COM-0032愛在孝德、COM-0033西門只有區公所名冊，不能憑名稱補全市來源。

待人審：正式SDG、合作可行性、確認服務缺口、成果判定、公開公職姓名最小化及V2方法契約。代理不自行核准。

## 4. 文件、程式與流程發現

Sprint索引仍把歷史活動稱為合成示例，與實際50筆核定資料及ROADMAP不符；本次修正文案，但不改稱完成成果。`community-list.md`的範圍用語與資料字典的地址所在里語意須審慎區分，E07前不自動轉成服務區關係。

既有validate-data-layer與export-data-layer-json腳本只涵蓋六組歷史資料；不能以舊驗證通過聲稱十組新表也通過。本次新增離線驗證器與隔離測試，CI接入留E12。

Dashboard採React/vinext與Google Maps；活動資料有approved_plan證據範圍。本次未改前端。靜態網站builder會複製所有data/json檔案，因此新表封套明確標示scaffold_only且零筆，不當正式統計。

nightly-sync雖有nightly檔名，實際是workflow_dispatch手動觸發；本次不改workflow，不新增schedule或外部自動蒐集。AGENTS及全部歷史資料保持不變。

## 5. 官方前瞻來源查找

2026-12-21可讀萬華區公所行政區域頁，列36里；頁面資料更新為2021-05-11，E02仍須核對2026行政代碼及有效版本。[行政區域頁](https://whdo.gov.taipei/cp.aspx?n=5E840899B0BFD62F)

臺北市選委會索引列2026-12-04「第15屆里長選舉當選人名單」公告。公告日期與2026-11-28選舉日期不同；本輪沒有取得逐里公告附件，不填當選人、票數或任期。[公告索引](https://web.cec.gov.tw/mect/article/list/3887)

中選會115年萬華區公報目錄列36份里別PDF，但本輪未逐件下載、視覺核對頁碼或轉錄政策。目錄只是入口，非已完成政策資料。[公報目錄](https://eebulletin.cec.gov.tw/?dir=115%2F01%E8%87%BA%E5%8C%97%E5%B8%82%2F03%E6%9D%91%E9%87%8C%E9%95%B7%2F%E8%90%AC%E8%8F%AF%E5%8D%80)

三筆來源以metadata_only或index_only保存，來源原件、授權、頁碼與校驗缺項都有具體TODO。未知文件日期維持null；不假造PDF頁碼或聲稱官方結果不存在。

## 6. E01交付與後續邊界

新增十組空白CSV/JSON/schema、來源與TODO登錄、離線驗證器、30項測試、方法／字典及E01–E13規格。2023–2026歷史層保留；2027–2030是前瞻研究窗口，不推定法定任期。新表全部零筆，沒有已完成的選果、政見、SDG對應或實施成果。

E02–E13未執行。正式選果只用官方公告，政見只用公報；不推定服務範圍，不評分候選人。建立PR後停止，不合併。E01仍待完整工作樹驗證及人工審核。

[驗證紀錄](research-v2-validation-2026-12.md)｜[方法](election2026-methodology.md)｜[Sprint規格](sprints/election2026/README.md)
