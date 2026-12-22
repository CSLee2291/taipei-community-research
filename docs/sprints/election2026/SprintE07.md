# Sprint E07：里與協會關係

規格日期：2026-12-21。狀態：規格已備妥；未執行、未完成。

## 1. 目標（Objective）

里與協會關係，保留2023–2026歷史研究及原始證據邊界。

## 2. 依賴（Dependencies）

E02與既有CommunityProfile；沿用COM ID。

## 3. 資料來源（Data sources）

官方組織名冊、章程登記區域、正式活動紀錄、合作協議及經審查空間資料。

## 4. 任務（Tasks）

分開地址所在里、登記區域、服務區與合作；保存多對多、有效期間與證據定位。

## 5. 交付物（Deliverables）

VillageCommunityMapping CSV/JSON及逐筆證據審核表。

## 6. 驗收條件（Acceptance criteria）

每項正式關係有證據；不得由同名、地址或地圖點位推定服務範圍。

## 7. 驗證指令（Validation commands）

```bash
python research/scripts/validate-election2026.py
python -m unittest discover -s research/tests -p "test_election2026.py" -v
node research/scripts/check-markdown-links.mjs
```

Python以3.12為基準；先安裝`research/requirements-election2026.txt`。結構檢查不代替人工來源審查。

## 8. 人工審核（Human review requirements）

社區研究者核對章程、服務紀錄或協議；必要查證須先獲授權。

## 9. 停止條件（Stop conditions）

僅有名稱相似或地址時停止服務範圍映射；衝突保留待裁決。

回到[本研究Sprint索引](README.md)。
