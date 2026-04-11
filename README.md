# xiaoqiu-games
中信小邱的遊戲屋

## Taiwan Real Estate Content System（繁體中文、合規、CapCut 友善）

這個工具專為台灣房仲的實務情境設計：快速產出可直接上線的短影音與社群文案，同時保留合規防線。

### 核心特性
- **雙風格輸出**：情感敘事版 / 理性邏輯版
- **短影音優化**：前 3 秒 Hook、30–45 秒口播、CapCut 分鏡建議、短句字幕
- **在地語境**：使用坪數、格局，並帶入汐止/內湖/南港等生活圈語感
- **合規防線**：過濾誇大、保證獲利、施壓成交等高風險用語
- **可擴充架構**：模組化函式，可延伸到 Web App 或 LINE Bot

### 輸入
- 坪數（可輸入坪或 sq ft，輸出統一為坪）
- 格局
- 地點
- 物件亮點

### 輸出（清楚分段）
1. Hook
2. 30秒影片口播（30–45 秒節奏）
3. Scene Suggestions（鏡位建議）
4. Subtitle Version（CapCut 短句字幕）
5. Threads貼文
6. Facebook貼文
7. YouTube說明

## 使用方式

### A) 指令參數模式
```bash
python3 real_estate_script_generator.py \
  --property-size "29坪" \
  --layout "3房2廳2衛" \
  --location "汐止 福德一路" \
  --key-selling-points "採光佳" "社區管理" "三房空間" "生活機能方便" \
  --format text
```

### B) 表單模式（適合忙碌時快速填寫）
```bash
python3 real_estate_script_generator.py --interactive --format text
```

### JSON 模式（供系統串接）
```bash
python3 real_estate_script_generator.py \
  --property-size "29坪" \
  --layout "3房2廳2衛" \
  --location "汐止 福德一路" \
  --key-selling-points "採光佳" "社區管理" "三房空間" "生活機能方便" \
  --format json
```
