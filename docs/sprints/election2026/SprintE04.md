# Sprint E04：當選結果與任期

規格日期：2026-12-21。2026-12-22狀態：來源更新部分進行，官方當選名單已轉錄36筆draft；候選號碼、任期與雙人覆核待完成，不宣稱Sprint驗收完成。

## 1. 目標（Objective）

當選結果與任期，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E02及E03。來源更新授權不代替未完成的人工門檻。

## 3. 資料來源（Data sources）

官方當選公告、選舉結果及就職／任期公告。

## 4. 任務（Tasks）

逐里轉錄當選人與可驗票數；與公報候選號碼核對；建立任期與更正版本，區分當選與就職。

## 5. 交付物（Deliverables）

VillageElection2026、VillageChiefTerm CSV/JSON及核對表。

## 6. 驗收條件（Acceptance criteria）

初始36里結果核對；任期未知維持null；2027–2030僅研究窗口；不排名候選人。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
python research/scripts/validate-election2026.py --require-count VillageElection2026=36
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

雙人核對姓名、里別、票數、候選號碼與任期來源；只保存必要公職姓名。

## 9. 停止條件（Stop conditions）

公告仍暫定、選果與公報衝突或缺任期來源時停止相關欄位；當選不表示已就任，未覆核轉錄不入正式統計。

回到[本研究Sprint索引](README.md)。
