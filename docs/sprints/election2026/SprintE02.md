# Sprint E02：36里主檔與行政識別

規格日期：2026-12-21。2026-12-22狀態：來源更新部分進行，36筆draft及VIL ID已建立；官方代碼、有效期及人審未完成，不宣稱Sprint驗收完成。

## 1. 目標（Objective）

36里主檔與行政識別，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E01經人工接受，另獲執行授權。本輪使用者另授權來源更新，但不代替尚未完成的E01人工方法審查；資料維持草稿。

## 3. 資料來源（Data sources）

萬華區公所行政清冊、政府行政代碼及有效界線資料。

## 4. 任務（Tasks）

封存來源及校驗值；核對36里、代碼、有效期間；永久配置VIL ID；處理更名與區界變更。

## 5. 交付物（Deliverables）

VillageProfile CSV/JSON、里ID登錄、來源快照與缺件清單。

## 6. 驗收條件（Acceptance criteria）

36筆或正式行政變更有說明；代碼與有效期不猜補；來源日期及定位完整。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
python research/scripts/validate-election2026.py --require-count VillageProfile=36
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

行政研究者逐里核對；第二人覆核更名、同名或界線衝突。

## 9. 停止條件（Stop conditions）

行政版本不一致、缺官方代碼或無法存取時停止相關欄位並建TODO；未核准紀錄不入正式統計。

回到[本研究Sprint索引](README.md)。
