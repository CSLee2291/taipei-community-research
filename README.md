# 臺北市社區發展協會研究

這是一個長期、開源且可重製的臺北市社區發展協會研究平台，第一階段聚焦萬華區，保留2023–2026歷史研究，另建立2027–2030前瞻研究層。

本 Repository 同時是研究資料庫、方法文件、互動式 Dashboard、公開網站與研究報告的單一版本來源。所有正式事實必須有可驗證來源；無法確認的資料維持空白並記錄限制，不使用 AI 推測補齊。

## 2026-12-22資料更新

PR #18已依使用者明確指示合併，合併提交為`81cbb06c0e7526474e96330c94abff0727768140`；方法與安全審查待辦不因合併自動解除。

本次另外查核目前可取得的官方來源，保存URL、實際存取時間、文件版本、頁碼與SHA256。不是把所有欄位的日期改成今天，也不是宣稱研究已全面完成。

| 資料層 | 更新結果 | 限制 |
| --- | --- | --- |
| 2026-07-14區公所協會名冊 | 32筆獨立快照；5處地址及5處屆次差異 | draft／pending；原33筆歷史主檔保留 |
| 社會局全市CSV | 371筆、其中萬華31筆；與原檔逐位元組一致 | 來源內容版本仍為2026-03-31 |
| VillageProfile | 36筆草稿與永久VIL ID | 官方里代碼及有效期維持null |
| VillageElection2026 | 官方2026-12-04當選公告轉錄36筆草稿 | 雙人覆核待完成；不推定已就任或任期 |
| 115年萬華區里長公報 | 36份PDF取得並保存校驗值 | 未逐件轉錄政見、未完成人審 |
| 歷史政府核定方案 | 原50筆完整保留 | 115年既有來源404，最新完整性未知；核定不等於完成 |

新增里別與選果資料都是`record_status=draft`、`review_status=pending`，不進入正式統計；其他八組前瞻資料仍為scaffold_only。COM-0027忠德社區發展協會僅是新版名冊未列入，不能推定解散或沒有服務。

詳見[本次來源更新與限制](docs/source-refresh-2026-12-22.md)、[最新名冊快照](research/updates/2026-12-22/community-roster-snapshot.json)、[差異摘要](research/updates/2026-12-22/freshness-summary.json)、[里別CSV](data/csv/VillageProfile.csv)及[當選結果CSV](data/csv/VillageElection2026.csv)。原件暫存artifact至2027-01-05，長期合規封存及來源覆核列TODO。

公開Dashboard仍呈現歷史33筆母體，沒有把待審快照混進正式指標。GitHub Pages在合併後的Configure GitHub Pages階段回報404；靜態建置成功不代表已成功部署，需管理者確認Pages設定。

## V2升級：E01歷程與人工門檻

2026-12-21建立E01框架：現況稽核、十組初始空白CSV／JSON／schema、來源與TODO登錄、離線驗證器、30項正負測試及E02–E13規格。上述「十表空白」是初始化狀態；本次來源更新後，里別及選果兩表已有草稿，其餘八表仍空白。

[原始稽核](docs/research-audit-2026-12.md)保留名冊、政府核定、完成成果、合成示例、缺值與待人審的區分。新入口：[研究方法](docs/election2026-methodology.md)、[十表資料字典](docs/election2026-data-dictionary.md)、[Sprint狀態](docs/sprints/election2026/README.md)、[E01驗證紀錄](docs/research-v2-validation-2026-12.md)。

E01曾在GitHub Actions完整checkout，以Python 3.12.16完成22項必要命令、30項Python測試與2項Dashboard測試；歷史核定資料僅修正JSON封套生成時間，50筆records不變。該固定提交驗證紀錄不代替之後提交的CI。

人工方法／隱私／資料契約審核仍待完成（TODO-E26-015）。另有38項npm依賴弱點警告，npm audit退出1，列TODO-E26-016；CI成功不代表安全核准。本次來源更新部分涉及E02–E04前置資料作業，未宣稱Sprint驗收完成；E05–E13未執行。

## 歷史層成果（2026-08-03資料版）

- 以萬華區公所2026-02-12名冊確認33筆協會，並以社會局全市資料交叉比對31筆。
- 完成Sprint 1主檔：33筆CommunityProfile CSV／JSON、協會清冊、個別Markdown與品質報告。
- 完成Sprint 2核定方案層：2023–2026共50筆政府核定方案，涵蓋18協會；15個未匹配協會列來源TODO。
- 建立年度／類型統計、來源覆蓋矩陣、CSV／JSON及Dashboard資料。
- 建立CSV、JSON Schema、六工作表人工檢閱檔、Google Maps Dashboard、網站與研究報告流程。

活動資料排除合成示例，但只證明政府核定與預定期間，不證明完成。獎項、補助、SDG與AI排名仍為清楚標示的合成教學示例，不代表協會真實成果，也不得用於正式排名。

## 專案入口

| 文件／路徑 | 用途 |
| --- | --- |
| [AGENTS.md](AGENTS.md) | 研究代理永久規則 |
| [PROJECT_SPEC.md](PROJECT_SPEC.md) | 資料、研究、前端、報告與Release規格 |
| [來源更新報告](docs/source-refresh-2026-12-22.md) | 本次新近性、版本差異、證據及阻礙 |
| [Sprint執行手冊](docs/sprints/README.md) | 歷史Sprint交付與驗收 |
| [前瞻Sprint索引](docs/sprints/election2026/README.md) | E01–E13目前狀態 |
| [研究方法](docs/methodology.md) | 歷史研究方法與證據標準 |
| [活動研究](docs/activity-research.md) | 2023–2026核定方案查核與覆蓋矩陣 |
| [活動統計](docs/activity-statistics.md) | 歷史核定方案年度與類型統計 |
| [評分模型](docs/evaluation-model.md) | 可解釋模型與公平性護欄 |
| [資料字典](docs/data-dictionary.md) | 歷史六組與前瞻十組定義 |
| [ROADMAP](ROADMAP.md) | 進度及未完成門檻 |
| [CHANGELOG](CHANGELOG.md) | 可追蹤變更 |

## Repository結構

| 路徑 | 用途 |
| --- | --- |
| data/ | 外部、原始、schema、CSV、JSON與正式衍生資料 |
| docs/ | 方法、資料字典、Sprint與治理文件 |
| dashboard/ | 互動研究Dashboard |
| website/ | GitHub Pages網站來源 |
| report/ | 研究報告與協會檔案 |
| research/ | 來源、穩定ID映射、轉換程式與待覆核版本更新 |
| scripts/ | Repository層級自動化入口說明 |
| .github/workflows/ | CI/CD、驗證、報告與部署 |

## 本機驗證

使用Python 3.12、Node.js 22.13以上；需要完整Git歷史以進行歷史保留比對。

```bash
python -m pip install -r research/requirements-election2026.txt
python research/scripts/refresh-20261222.py --check
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
node research/scripts/validate-data-layer.mjs
node research/scripts/export-data-layer-json.mjs --check
node research/scripts/build-wanhua-database.mjs
node research/scripts/build-community-activities.mjs
node research/scripts/build-static-site.mjs
(cd dashboard && npm ci && npm test && npm run lint && npm run build)
git diff --exit-code HEAD
```

新層驗證不取代歷史六表驗證。已提交最小化轉錄可離線重製，不需重新抓外部研究資料；重新從本輪原件抽取時另需PyMuPDF 1.26.7與校驗值一致的來源artifact。

`run-e01-validation.py`保留為E01初始化固定版本的驗證器，包含十表空白限制，不應套用本次已含草稿的版本；不得為了通過舊初始化檢查而清空新資料。

完整資料同步、JSON匯出、Dashboard artifact、報告與Release仍由使用者在GitHub Actions手動觸發。新來源驗證workflow只讀取已提交資料、不再自行下載研究來源或寫入分支，沒有每日排程。

## 研究原則

1. 每個正式事實可回溯至來源與處理步驟，版本與存取日期分開。
2. 來源原值、正規化值與衍生結果分層保存，不用新版覆寫歷史證據。
3. 查無公開資料、來源失效或名冊未列入，不等於沒有活動或未營運。
4. 合成示例及未審核推論不進正式分析、圖表或排名。
5. AI輔助抽取與檢查，不能代替人工來源覆核與方法核准。
6. 不提交敏感資料、私人聯絡資訊或憑證；不評分政治候選人。

## 授權

原創程式與文件採[MIT License](LICENSE)。第三方資料依原始授權條款使用；MIT不取代政府開放資料或其他來源的權利與歸屬要求。
