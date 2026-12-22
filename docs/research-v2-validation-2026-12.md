# V2 E01驗證紀錄

日期：2026-12-21（UTC；對應臺北2026-12-22）。基線：`1bfd0e2043c2b624990eab575b11baff968e3644`。
環境：Python 3.13.5、jsonschema 4.26.0、referencing 0.37.0、Node.js 22.16.0。專案基準Python 3.12，本輪未在3.12重跑。

本輪新增E01文件、`generated_on`、`accessed_on`與TODO建立日期採執行環境的UTC日曆日；日期值2026-12-21對應此次臺北2026-12-22的作業。官方文件日期、選舉日期及既有歷史來源日期保留原意，不作此換算。

## 已執行

| 指令／檢查 | 結果 | 範圍限制 |
| --- | --- | --- |
| `python research/scripts/validate-election2026.py` | 通過 | 十表零筆，來源3筆及TODO15筆；不是完成研究 |
| `python -m unittest discover -s research/tests -p "test_election2026.py" -v` | 30項通過 | 暫存目錄的正負測試，非真實研究資料 |
| Python compileall | 通過 | 新增驗證器及測試檔 |
| 既有Markdown checker | 新增18份Markdown的本地連結通過 | 原腳本位元組校驗相符，在部分工作區執行；不是整庫連結檢查 |
| 來源CSV兩欄投影計數 | 50個唯一來源ID、18個協會ID | 由連接器讀到的檔案轉錄ID欄重算，非完整原CSV下載校驗 |

空表本身沒有實際外鍵值，不能因此宣稱實際選舉資料已具參照完整性。含資料的測試另外驗證有效關聯、缺失外鍵、合成父資料、重複ID及自然鍵。其他負測試涵蓋空字串替代null、CSV/JSON不同步、候選人評分欄位、相似名稱推定、SDG未人審、目標細項不符、PDF頁碼、來源校驗與路徑逸出、索引當證據、核定當成果、確認缺口無需求／供給證據、未來觀察與分類循環。

## 受阻及未執行

`git ls-remote https://github.com/CSLee2291/taipei-community-research.git HEAD`實際失敗，退出碼128：`Could not resolve host: github.com`。GitHub連接器可讀寫，不代表容器能取得完整工作樹。

既有`validate-data-layer.mjs`及`export-data-layer-json.mjs --check`的實際執行嘗試均退出1：`MODULE_NOT_FOUND`，因部分工作區未取得這兩支原腳本。因此尚未檢驗歷史資料，不記為通過。完整checkout的兩個資料builder、整庫Markdown檢查及衍生資料git diff未完成，列TODO-E26-014。

Dashboard與網站程式未修改；本輪未執行npm ci、npm test、npm run lint或網站完整建置，也沒有宣稱GitHub CI通過。建立PR後依授權停止；CI及維護者驗收仍需查看實際結果。

上述通過結果來自本輪先前已實際執行的測試。最後核對時，容器中的暫存工作區已不可取得，重跑嘗試出現FileNotFoundError；因此未完成最後遠端提交的乾淨checkout重跑。遠端檔案與變更清單已透過GitHub連接器讀回核對，不能將此檢閱等同整庫測試通過。

## 完整checkout補跑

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

## 人工門檻

TODO-E26-015仍開放。代理沒有核准真實SDG、政策可行性、服務缺口或完成成果。E01為已實作、待完整驗證及人審；E02–E13未執行。

[稽核報告](research-audit-2026-12.md)｜[E01規格](sprints/election2026/SprintE01.md)
