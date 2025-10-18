# YouTube 影片下載器

這是一個使用 Python 和 yt-dlp 的 YouTube 影片下載工具。

## 功能特色

- 下載 YouTube 影片為 MP4 格式
- 自動建立下載資料夾
- 支援互動式操作
- 使用虛擬環境，不污染系統環境

## 安裝與使用

### 1. 啟動虛擬環境
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. 執行程式
```bash
python youtube_downloader.py
```

### 3. 使用方式
1. 執行程式後，輸入 YouTube 影片網址
2. 程式會自動下載影片到 `./download` 資料夾
3. 輸入 'quit' 結束程式

## 檔案結構

```
work01/
├── venv/                    # 虛擬環境
├── download/                # 下載資料夾
├── youtube_downloader.py    # 主程式
├── test_downloader.py      # 測試程式
└── README.md               # 說明檔案
```

## 注意事項

- 請確保網路連線正常
- 下載的影片會儲存在 `./download` 資料夾中
- 程式會自動選擇最佳品質的 MP4 格式
- 請遵守 YouTube 的使用條款和版權規定

