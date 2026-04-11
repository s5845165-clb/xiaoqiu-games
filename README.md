# xiaoqiu-games
中信小邱的遊戲屋

## 台灣房地產行銷文案產生器（繁體中文）

使用 `real_estate_script_generator.py` 產生符合台灣房仲行銷情境的文案，並盡量維持合規：
- 不使用直接價格施壓
- 不使用誇大或保證性銷售語句
- 不使用違規或易誤導用語
- 短影音口播加入前 3 秒 hook 與快節奏重點呈現
- 提供 CapCut 友善輸出（開場 hook、分鏡建議、短句字幕）

### 輸入
- 坪數（可輸入坪，或平方英尺，輸出會統一成坪）
- 格局
- 地點
- 物件亮點

### 輸出
1. 開場 Hook（前3秒）
2. 分鏡建議（CapCut）
3. 字幕樣式（短句）
4. 30秒短影片口播
5. Threads 貼文
6. Facebook 貼文
7. YouTube 影片說明

### 範例（新北市／汐止）

```bash
python3 real_estate_script_generator.py \
  --property-size "995 sq ft" \
  --layout "3房2廳2衛" \
  --location "新北市汐止區" \
  --key-selling-points "近台鐵汐科站" "採光通風佳" "社區管理完善" \
  --format text
```

若要串接其他工具，可改用 `--format json`。

`--format text` 會以 7 個清楚分段（含開場 hook、CapCut 分鏡與字幕）輸出，方便直接複製使用。
