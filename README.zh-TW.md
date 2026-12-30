# JARVIS 桌面助理

[English](README.md)

JARVIS 是一個以繁體中文為主的終端機助理，整合本機指令、選用 AI 對話、語音辨識及語音播放。本版本由原始 V0.4 整理而來，為 0.5.0 預覽版。

## 功能

- 本機時間、日期、搜尋及瀏覽器指令。
- 選用 Groq AI 對話，保留最近六輪問答於記憶體。
- 選用 Google 語音辨識及系統語音播放。
- 單次語音及經確認後啟用的持續聆聽。
- 不需要外部 AI 或麥克風即可執行的本機文字模式。

原本的語音版本開發於 Windows。其他作業系統的語音功能尚未驗證；文字模式不依賴語音套件。

## 快速開始

需要 Python 3.10 以上。在專案資料夾執行：

```powershell
py main.py --local-only
```

Windows PowerShell 的完整選用套件安裝方式（不需變更腳本執行原則）：

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

如已具有合法授權的 Groq 服務金鑰，可在本機環境變數中設定 `GROQ_API_KEY`，不應將金鑰放進 GitHub。預設模型沿用 V0.4 的 `openai/gpt-oss-20b`，可透過 `GROQ_MODEL` 指定其他可用模型。語音播放速率可透過 `JARVIS_VOICE_RATE` 調整。

| 操作 | 功能 |
| --- | --- |
| t | 文字輸入 |
| Enter | 經確認後使用單次語音 |
| w | 經確認後使用持續聆聽 |
| q | 結束 |
| Ctrl+C | 停止聆聽或結束 |
| 時間、日期 | 本機時間及日期 |
| 搜尋 Python | 透過瀏覽器搜尋 |
| 開啟 YouTube | 開啟 YouTube |
| 清除對話 | 清除記憶體中的近期對話 |

## 隱私

語音辨識會把收音傳送至 Google；持續聆聽在判斷喚醒詞前也會傳送。使用前應取得附近可能被收音者的同意。AI 模式會傳送問題和近期對話至 Groq。程式沒有將對話歷史寫入檔案，但外部服務有自己的資料處理政策。若不希望使用麥克風或 AI，請用 `--local-only`；明確要求開啟網站的指令仍會啟動瀏覽器。

## 開發與測試

```powershell
py -m unittest discover -s tests -v
py main.py --version
```

目前提供自動測試流程與問題回報、貢獻、資安說明。開發計畫見 [ROADMAP.md](ROADMAP.md)。授權見 [LICENSE](LICENSE)。
