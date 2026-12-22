# V2 E01驗證紀錄

## 2026-12-22補驗：完整checkout已通過，人工驗收與安全審查待完成

本節是目前狀態；文末保留初次執行的環境限制與測試紀錄，不把早期未執行項目回填為當時已通過。

本次在GitHub Actions完整checkout執行，不是本地容器的部分工作區。程式驗證完成不等於研究契約已獲人工核准，也不表示取得選舉或政見資料。E02–E13仍未執行，PR #18已重新開啟且保留Draft；未合併、未開啟auto-merge、未刪除分支。

### 執行版本與證據

- 已完整驗證的提交：`8b6deb9cae136415941e47fed180687131ca3057`。
- 修復前比對基線：`6d80d34864446b4f529230fc5255486f6b99bab0`；main基線仍為`1bfd0e2043c2b624990eab575b11baff968e3644`。
- 環境：Python 3.12.16、Node.js 22.13.0、npm 10.9.2；jsonschema 4.26.0、referencing 0.37.0。
- 完整命令執行時間：2026-12-22 08:55:10–08:55:39 UTC，對應臺北16:55:10–16:55:39。
- [E01完整驗證run 51015818061](https://github.com/CSLee2291/taipei-community-research/actions/runs/51015818061)：success。
- [既有Build and Validate Project run 51015818025](https://github.com/CSLee2291/taipei-community-research/actions/runs/51015818025)：success。
- [既有Validate Research Data run 51015818067](https://github.com/CSLee2291/taipei-community-research/actions/runs/51015818067)：success。
- [完整紀錄artifact 17529595473](https://github.com/CSLee2291/taipei-community-research/actions/runs/51015818061/artifacts/17529595473)：25個檔案，含summary.json、每個命令的log、npm-audit.json及其退出碼。
- Artifact ZIP SHA256：`e4505f840da64266b9cb7b7b6ed7d4266747752abffe12b78465743894b08fee`；已下載並核對。GitHub保存期限至2027-01-05，維護者應在期限前保存所需證據。

本節記錄上述已完成的固定提交。後續文件／TODO更新之提交須另外查看PR Checks，不把舊提交的綠燈當成新提交的測試結果。

### 原失敗與最小修復

已讀取[原失敗run 50942031260](https://github.com/CSLee2291/taipei-community-research/actions/runs/50942031260)的job 157260254780。失敗步驟為`Check generated research files`，退出碼1；唯一列出的差異是CommunityActivities JSON封套的generated_at：

```diff
-  "generated_at": "2026-08-03T14:49:50.985Z",
+  "generated_at": "2026-08-03T12:00:00Z",
```

在[首次完整驗證run 51014614851](https://github.com/CSLee2291/taipei-community-research/actions/runs/51014614851)執行原有`node research/scripts/build-community-activities.mjs`；全部指定命令成功後，受限的一次性job再次重建、逐位元組檢查允許的時間戳差異、核對遠端分支head並執行非強制git push。產生修復提交`9045d3d041aacf8597e873e106f8d24328d0ea9c`，只改上述一行，沒有手動重寫50筆方案。

首次驗證容許此已知單一生成差異；它不是最後的乾淨重製驗收。隨後在`8b6deb9cae136415941e47fed180687131ca3057`移除workflow的寫入job與寫入權限，改為嚴格重跑，`allow_generated_at_fix=false`，最後`git diff --exit-code HEAD`為0。同步執行的修復前Build run 51014614664仍因舊時間戳失敗；修復後Build run 51015818025已成功，未隱藏前次失敗。

新增`research/scripts/run-e01-validation.py`與獨立`.github/workflows/e01-validation.yml`，只服務E01完整驗證；不是執行E12。既有八個workflow未修改，手動研究流程不變，沒有schedule、外部研究蒐集或自動合併。現行新增workflow只有contents: read，不再自行提交檔案。

### 實際命令與結果

下表按summary.json執行順序列出。`python`實際解析為`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python`；artifact的summary.json保留完整絕對指令、工作目錄、開始／結束時間及退出碼。除註明dashboard者外，工作目錄為repository根目錄。

| 順序 | 實際命令（Python路徑以上述解析值表示） | 退出碼／結果 |
| ---: | --- | --- |
| 1 | `python --version` | 0；3.12.16 |
| 2 | `node --version` | 0；v22.13.0 |
| 3 | `npm --version` | 0；10.9.2 |
| 4 | `python -m pip install -r research/requirements-election2026.txt` | 0 |
| 5 | `python research/scripts/validate-election2026.py` | 0；十表零筆，正式紀錄零筆 |
| 6 | `python -m unittest discover -s research/tests -p test_election2026.py -v` | 0；30項測試通過 |
| 7 | `python -m compileall -q research/scripts research/tests` | 0 |
| 8 | `node research/scripts/validate-data-layer.mjs` | 0；重製前六表驗證 |
| 9 | `node research/scripts/export-data-layer-json.mjs --check` | 0；重製前同步 |
| 10 | `node research/scripts/check-markdown-links.mjs` | 0；101份Markdown、0個失效本地連結 |
| 11 | `node research/scripts/build-wanhua-database.mjs` | 0；33筆主檔、31筆全市比對 |
| 12 | `node research/scripts/build-community-activities.mjs` | 0；50筆核定方案、18個匹配協會 |
| 13 | `node research/scripts/validate-data-layer.mjs` | 0；重製後六表驗證 |
| 14 | `node research/scripts/export-data-layer-json.mjs --check` | 0；重製後同步 |
| 15 | `node research/scripts/build-static-site.mjs` | 0；website/dist建置完成 |
| 16 | `npm ci`（dashboard） | 0；但回報安全警告，見下節 |
| 17 | `npm test`（dashboard） | 0；內含build及2項rendered HTML測試 |
| 18 | `npm run lint`（dashboard） | 0 |
| 19 | `npm run build`（dashboard） | 0；另行執行，不只沿用test內建置 |
| 20 | `python research/scripts/run-e01-validation.py --check-preservation` | 0；歷史資料及scaffold保留檢查 |
| 21 | `git diff --check` | 0 |
| 22 | `git diff --exit-code HEAD` | 0；重製後受版本控制檔案無差異 |

22項必要命令均成功；另外執行的`npm audit --json`退出1，是實際未通過的安全診斷，不列為測試通過。workflow將其明示為non-gating diagnostic並保存原始結果，不宣稱安全審核已通過。

### 資料完整性與證據邊界

逐位元組比對確認：對修復前基線，CommunityActivities.json只改封套generated_at；records陣列50筆完全相同。原始來源、來源登錄、COM識別碼、活動來源URL／頁碼註記、CSV、其餘JSON、schema、AGENTS、原有workflow、Dashboard及網站程式、E02–E13規格皆未變。

六表另用原JSON Schema及FormatChecker驗證，檢查主鍵非空白且唯一；既有資料驗證器檢查外鍵、型別、CSV／JSON、合成示例及核定證據。核定方案participant_count全部仍為null；政府核定不等於完成。33／31／50／18／15均由完整checkout重製或重算一致，不只轉錄部分ID欄。

50筆records以UTF-8、ensure_ascii=false、sort_keys=true、無額外空白的JSON計算SHA256：`67f1d1a945e3a7f508b3978f198a6575ea70d5f026a1b8fd968b2768270992a9`。

十組選舉相關資料仍為scaffold_only，JSON records=[]、record_count=0，CSV只有欄位列。新層實際外鍵檢查數為0，不能把空表通過說成真實選舉紀錄已驗證；含資料的有效／無效外鍵、null、來源校驗、合成隔離、人審門檻等由30項隔離測試驗證。三筆官方入口仍不是逐里公告或公報成果；未重新蒐集外部研究資料。

### 安全警告、其他限制與待辦

`npm ci`及獨立`npm audit --json`回報38項依賴弱點：1 low、17 moderate、16 high、4 critical。這是npm稽核結果，不是對部署環境可利用性的人工結論。未執行`npm audit fix`、未升級套件、未修改package-lock；不為了綠燈掩蓋警告。詳細依賴鏈、公告與修補建議保留於artifact。

建置另有punycode棄用、glob實驗功能及vinext路由靜態分析未分類的提示；命令退出0，不宣稱無警告。未執行人工跨裝置、Google Maps互動或完整無障礙驗收；前端程式未修改。

- TODO-E26-014：完整checkout程式驗證與重製已解除，狀態resolved，證據為上述run與artifact。
- TODO-E26-015：仍open；專案負責人須審核方法、隱私最小化與資料契約。代理不得代為核准，也不把此次驗證授權當成E02–E13研究授權。
- TODO-E26-016：新增blocked；維護者須審查38項依賴警告，判定實際暴露、修補計畫或有理由的風險接受，留存人工決定。此為合併／部署前的安全審查事項，不以CI綠燈替代。

PR保留Draft供人工審查；不合併、不啟用auto-merge、不刪分支。

---

## 初次執行紀錄（保留原始歷程）

日期：2026-12-21（UTC；對應臺北2026-12-22）。基線：`1bfd0e2043c2b624990eab575b11baff968e3644`。
環境：Python 3.13.5、jsonschema 4.26.0、referencing 0.37.0、Node.js 22.16.0。專案基準Python 3.12，本輪未在3.12重跑。

本輪新增E01文件、`generated_on`、`accessed_on`與TODO建立日期採執行環境的UTC日曆日；日期值2026-12-21對應此次臺北2026-12-22的作業。官方文件日期、選舉日期及既有歷史來源日期保留原意，不作此換算。

### 已執行

| 指令／檢查 | 結果 | 範圍限制 |
| --- | --- | --- |
| `python research/scripts/validate-election2026.py` | 通過 | 十表零筆，來源3筆及TODO15筆；不是完成研究 |
| `python -m unittest discover -s research/tests -p "test_election2026.py" -v` | 30項通過 | 暫存目錄的正負測試，非真實研究資料 |
| Python compileall | 通過 | 新增驗證器及測試檔 |
| 既有Markdown checker | 新增18份Markdown的本地連結通過 | 原腳本位元組校驗相符，在部分工作區執行；不是整庫連結檢查 |
| 來源CSV兩欄投影計數 | 50個唯一來源ID、18個協會ID | 由連接器讀到的檔案轉錄ID欄重算，非完整原CSV下載校驗 |

空表本身沒有實際外鍵值，不能因此宣稱實際選舉資料已具參照完整性。含資料的測試另外驗證有效關聯、缺失外鍵、合成父資料、重複ID及自然鍵。其他負測試涵蓋空字串替代null、CSV/JSON不同步、候選人評分欄位、相似名稱推定、SDG未人審、目標細項不符、PDF頁碼、來源校驗與路徑逸出、索引當證據、核定當成果、確認缺口無需求／供給證據、未來觀察與分類循環。

### 受阻及未執行

`git ls-remote https://github.com/CSLee2291/taipei-community-research.git HEAD`實際失敗，退出碼128：`Could not resolve host: github.com`。GitHub連接器可讀寫，不代表容器能取得完整工作樹。

既有`validate-data-layer.mjs`及`export-data-layer-json.mjs --check`的實際執行嘗試均退出1：`MODULE_NOT_FOUND`，因部分工作區未取得這兩支原腳本。因此尚未檢驗歷史資料，不記為通過。完整checkout的兩個資料builder、整庫Markdown檢查及衍生資料git diff未完成，列TODO-E26-014。

Dashboard與網站程式未修改；本輪未執行npm ci、npm test、npm run lint或網站完整建置，也沒有宣稱GitHub CI通過。建立PR後依授權停止；CI及維護者驗收仍需查看實際結果。

上述通過結果來自本輪先前已實際執行的測試。最後核對時，容器中的暫存工作區已不可取得，重跑嘗試出現FileNotFoundError；因此未完成最後遠端提交的乾淨checkout重跑。遠端檔案與變更清單已透過GitHub連接器讀回核對，不能將此檢閱等同整庫測試通過。

### 完整checkout補跑

```bash
python -m pip install -r research/requirements-election2026.txt
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
node research/scripts/validate-data-layer.mjs
node research/scripts/export-data-layer-json.mjs --check
node research/scripts/build-wanhua-database.mjs
node research/scripts/build-community-activities.mjs
node research/scripts/build-static-site.mjs
```

再檢查builder產物git diff，必要時依既有README執行Dashboard測試。新層不自動加入舊六表匯出器，E12才整合離線CI；研究蒐集排程不變。

### 人工門檻

TODO-E26-015仍開放。代理沒有核准真實SDG、政策可行性、服務缺口或完成成果。E01為已實作、待完整驗證及人審；E02–E13未執行。

[稽核報告](research-audit-2026-12.md)｜[E01規格](sprints/election2026/SprintE01.md)
