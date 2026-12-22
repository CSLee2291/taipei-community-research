# 2026-12-22資料新近性查核與更新

查核截止：2026-12-22 09:22:52 UTC（臺北17:22:52）。資料版本：`2.0.0-refresh-20261222-draft`。

使用者明確要求先合併並更新資料。PR #18已合併，合併提交為`81cbb06c0e7526474e96330c94abff0727768140`。此次來源更新另外在PR #19處理，不能把合併或程式測試通過當作人工研究核准。TODO-E26-015及TODO-E26-016仍未解除。

## 目前資料分層

| 層級 | 本次取得／比對結果 | 發布資格與限制 |
| --- | --- | --- |
| 歷史協會主檔 | 33筆、31筆全市來源交叉比對 | 2026-02-12名冊與2026-03-31全市資料形成的歷史版，保留不覆寫 |
| 新版區公所名冊 | 2026-07-14版本32筆 | 獨立待覆核快照；不改寫歷史主檔與既有Dashboard母體 |
| 全市協會CSV | 371筆，其中萬華31筆 | 本次重新取得，與已保存CSV逐位元組相同；不是假定內容更新到12月 |
| 里別資料 | 36筆VillageProfile | draft／pending；官方行政代碼與有效期間未知，維持null |
| 官方當選公告 | 36筆VillageElection2026 | 2026-12-04公告附件第8–9頁的轉錄草稿，尚待雙人覆核 |
| 選舉公報 | 36里PDF全部取得 | 原件SHA256、URL、頁數已登錄；未逐件轉錄政見，也未完成人工內容審查 |
| 歷史政府核定方案 | 50筆、涵蓋18協會、15未匹配 | 原資料保留；本次115年來源網址404，最新完整性未知，不稱為已完成活動 |
| 任期、政見、分類、關係、SDG、合作、缺口、實施 | 其餘八表仍零筆 | scaffold_only；不得填造未來成果或候選人評分 |

新資料在交換層可供檢閱，但正式選舉統計仍為0筆。`record_status=draft`、`review_status=pending`、`reviewer_role=null`、`reviewed_on=null`；不是合成資料，也不是人工已核准資料。`result_status=official_declared`描述官方公告種類，不代表本專案已完成人工簽核。

## 官方來源與保存位置

主要來源為[萬華區公所協會名冊索引](https://whdo.gov.taipei/News.aspx?n=A3813AE59DE1A842&sms=C4FA84D6D2BF6B59)、[行政區域頁](https://whdo.gov.taipei/cp.aspx?n=5E840899B0BFD62F)、[社會局全市協會資料](https://data.taipei/dataset/detail?id=e81a07f7-8137-4019-a96f-210a00ef72a3)、[臺北市選委會正式當選公告](https://web.cec.gov.tw/mect/article/66479)與[115年萬華區公報目錄](https://eebulletin.cec.gov.tw/?dir=115%2F01%E8%87%BA%E5%8C%97%E5%B8%82%2F03%E6%9D%91%E9%87%8C%E9%95%B7%2F%E8%90%AC%E8%8F%AF%E5%8D%80)。

| 檔案 | 用途 |
| --- | --- |
| [來源存取紀錄](../research/sources/refresh-2026-12-22/source-manifest.json) | 48次來源嘗試，47個檔案成功；逐件URL、實際存取時間、SHA256及失敗資訊 |
| [最小化轉錄](../research/sources/refresh-2026-12-22/minimal-extract.json) | 36里、36個當選結果、32筆名冊與36份公報檔案清單 |
| [新版名冊CSV](../research/sources/refresh-2026-12-22/association-roster.csv) | 官方編號、沿用COM ID、來源列示里、地址、屆次、頁碼與待覆核狀態 |
| [新版名冊JSON](../research/updates/2026-12-22/community-roster-snapshot.json) | 32筆獨立快照，不覆寫CommunityProfile |
| [差異與新近性摘要](../research/updates/2026-12-22/freshness-summary.json) | 版本差異、未知完成場次與來源阻礙 |
| [里ID登錄](../research/mappings/village-id-map.csv) | 初次配置的36個VIL ID，往後不得因排序或改名重新編號 |
| [來源登錄](../research/sources/election2026-sources.json) | 原有3筆來源保留，新增41筆，共44筆；人審及授權尚待完成 |

本次原件保存在[來源審查artifact](https://github.com/CSLee2291/taipei-community-research/actions/runs/51021127402/artifacts/17531322360)，保存期限至2027-01-05。ZIP SHA256為`4c5482e87e16cdbb24d6c76e36ded79d16e8cdbf281b3449bfc83899fe980434`。原始manifest SHA256為`c80020c54d030421e74ea37b1fa897b141109df2eef4d667217cb3e71f0a9e0d`。下載後已逐件核對SHA256；正式長期封存與再利用授權仍列TODO-E26-019。

公開Git資料只保留必要轉錄及來源metadata，不新增生日、性別、政黨、私人電話或協會理事長姓名。原始PDF表格包含這些欄位，保留在待審查原件，不將其擴散至新交換表。PDF文字抽取沒有使用OCR；名冊第1–3頁與當選名單第8–9頁另有渲染視覺核對，但代理核對不等於第二位研究者人工簽核。

## 新版協會名冊差異

本次32筆皆依官方協會全名精確連回既有COM ID，未使用相似名稱推定。與2026-02-12名冊相比，有5處地址及5處屆次變更：

| COM ID | 協會 | 變更欄位 |
| --- | --- | --- |
| COM-0001 | 華江 | 屆次8→9；地址改為環河南路二段280巷13號 |
| COM-0003 | 雙園 | 屆次8→9 |
| COM-0008 | 忠恕 | 地址改為中華路二段364巷22弄3號 |
| COM-0012 | 萬大 | 屆次5→6 |
| COM-0017 | 綠堤 | 地址改為環河南路2段175巷3號1樓 |
| COM-0018 | 日祥 | 屆次8→9；地址改為青年路152巷30號9樓之1 |
| COM-0031 | 新起 | 屆次3→4 |
| COM-0005 | 中正新城 | 地址改為青年路66號4樓之3 |

COM-0027忠德社區發展協會未出現在本次名冊，僅標記`not_listed`，營運狀態仍未知；不推論解散、停辦或沒有服務。原33筆歷史資料及全部來源不刪除。來源「社區範圍（以里為單位）」保留為來源列示里別，不自動變成實際服務區、地址行政里或已驗證村里—協會服務關係。

## 選舉資料的證據界線

官方公告封面日期為2026-12-04，文號北市選一字第11531502241號；與2026-11-28投票日分欄保存。36筆當選結果來自正式附件第8–9頁，不由新聞、現任里長頁或公報候選人名單推定。票數只作事實轉錄，不排名或評分候選人。

當選不表示已就任。候選號碼與正式任期尚未核對，因此候選號碼為null，VillageChiefTerm仍空表；2027–2030仍只是研究窗口。行政區域頁的內容日期是2021-05-11，不能把2026-12-22存取日當作行政版本日期。里官方代碼、有效期維持null並列TODO。

## Schema與發布資格

Election2026Sources的`access_status`新增向後相容值`downloaded_pending_review`，用於原件已取得但授權、人工審查或長期快照未完成的來源。此值不等於`verified_snapshot`；既有正式資料資格條件未放寬。

44筆來源中的原有3筆存取紀錄未改寫；新增來源帶原件SHA256與artifact位置，`license`及`snapshot_path`未完成時維持null。這使其不能被誤升格為正式已覆核來源。公報未知文件日期仍為null，不以HTTP Last-Modified代替。

## 驗證與重製

[匯入及驗證run 51023043374](https://github.com/CSLee2291/taipei-community-research/actions/runs/51023043374)在Python 3.12以固定manifest及全部原件SHA256重做抽取，提交`126ce8ffc9b5de0f9b32fa41fdda0802430d66b4`。已執行：原件匯入、離線重製檢查、既有30項隔離測試、歷史六表驗證、CSV／JSON一致性、兩個歷史builder及變更保留檢查；皆成功。遠端產生的13個資料檔與腳本共14個檔案，已下載bundle與本地已測試位元組逐一比對一致。

初次取得公報時中文URL未編碼而失敗；修正URL百分比編碼後36份全部成功。初次失敗紀錄未用成功假裝覆寫。115年既有核定表的404並未解決。

後續文件與唯讀驗證workflow提交仍須查看該提交的PR Checks，不把上述固定提交測試視為未執行提交已通過。完整驗證分為既有Build／Validate Research Data及新增Validate Source Refresh；新增流程只重製已提交資料，不再下載研究來源、不自行提交、不設schedule。

```bash
python -m pip install -r research/requirements-election2026.txt
python research/scripts/refresh-20261222.py --check
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p test_election2026.py -v
node research/scripts/check-markdown-links.mjs
node research/scripts/validate-data-layer.mjs
node research/scripts/export-data-layer-json.mjs --check
node research/scripts/build-wanhua-database.mjs
node research/scripts/build-community-activities.mjs
node research/scripts/build-static-site.mjs
(cd dashboard && npm ci && npm test && npm run lint && npm run build)
git diff --exit-code HEAD
```

E01舊執行器固定檢查初始化時十張空表；它是PR #18歷史驗證，不適用於本次已含草稿的新版資料，不為通過它而清空最新紀錄。

## 尚未完成與阻礙

- TODO-E26-001、017、018、019：官方里代碼／有效期、名冊差異、選果雙人覆核、36份公報逐頁轉錄及長期合規封存仍未完成；這次僅部分涉及E02–E04，沒有把Sprint整體勾選完成。
- TODO-E26-020：既有S115-P56核定表網址回傳HTTP404；50筆歷史核定方案保留，最新完整性與已完成活動數維持未知。
- TODO-E26-015、016：方法／隱私與38項依賴弱點的人工審查未因合併解除；未擅自升級套件或執行npm audit fix。
- GitHub Pages：PR #18合併後[部署run 51019921070](https://github.com/CSLee2291/taipei-community-research/actions/runs/51019921070)在Configure GitHub Pages回報Not Found（404）；資料驗證與靜態建置成功，但網站部署未完成。需管理者確認Settings → Pages已啟用並選擇GitHub Actions。沒有修改既有Pages workflow或繞過權限。

因此本次可以說「已查核目前可取得的官方來源，並更新待覆核資料」，不能宣稱所有正式研究、活動成果、政見與網站均已完整更新到今日。
