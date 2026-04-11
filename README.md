# 台灣房地產內容產生器（本機網頁版）

這是給非技術使用者的簡單版本：
你只要開啟瀏覽器頁面、填 4 個欄位、按 **Generate**，就會得到可直接使用的內容。

## 輸入欄位
1. property size
2. layout
3. location
4. key selling points

## 產出區塊
1. Hook
2. 30-second video script
3. Scene suggestions
4. Subtitle version
5. Threads post
6. Facebook post
7. YouTube description

## 如何啟動（最簡單）
在專案資料夾執行：

```bash
python3 -m http.server 8000
```

然後在瀏覽器打開：

```text
http://localhost:8000/index.html
```

## 合規說明
- 內容為繁體中文、台灣房地產語境（坪數/格局）
- 內建不合規詞彙過濾（誇大、保證獲利、施壓成交等）
- 輸出文案含合規提醒，避免高風險廣告用語
