# Sprint E03：官方選果與公報封存

規格日期：2026-12-21。2026-12-22狀態：來源更新部分進行，公告與36份公報原檔已取得；逐頁人審、授權及長期封存待完成，不宣稱Sprint驗收完成。

## 1. 目標（Objective）

官方選果與公報封存，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E02；官方索引不等於逐里證據。來源更新授權不代替未完成的人工門檻。

## 3. 資料來源（Data sources）

中選會、臺北市選委會當選公告、正式選果及115年萬華區里長公報。

## 4. 任務（Tasks）

取得公告原文、附件及更正；封存36里公報；記錄URL、原文件日、頁數、存取日、授權與SHA256。

## 5. 交付物（Deliverables）

來源登錄、原檔快照、36里公報覆蓋表、不可存取TODO。

## 6. 驗收條件（Acceptance criteria）

逐里有當年正式選果與公報或明確缺件；PDF實際頁面核對；索引與downloaded_pending_review不升格verified_snapshot。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

核對年份、里別、公告更正及公報候選號碼；審查再利用授權。

## 9. 停止條件（Stop conditions）

年份錯誤、原件不可取、PDF損壞或授權未明即停止正式發布該件，不改用新聞推定。已取得未審原件與metadata可保存供覆核，不當研究完成。

回到[本研究Sprint索引](README.md)。
