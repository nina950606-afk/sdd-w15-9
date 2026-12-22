# AI 讀書卡片產生器

貼上一段課堂筆記、選擇難度，系統請 Groq 產生 3 張「問題／答案」複習卡片。

## 執行

1. `pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key
3. `python app.py`（沒有 key：`python app.py --fake`）

## 測試

`python -m pytest -q`（不需要 key）

## 分層

| 檔案 | 職責 |
|---|---|
| config.py | 設定 |
| ai_client.py | AI 呼叫（真的 Groq 與假的 AI） |
| service.py | 應用邏輯 |
| app.py | 介面 |

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 |
|---|---|---|---|
<<<<<<< HEAD
| 1 | | | |
| 2 | 范阮越姜 | 411314725 | phamnguyenvietkhuong-lgtm |
| 3 | | | |
=======
| 1 | 陳凱甯| 411312587| nina950606-afk |
| 2 | 阮慶兒|411314741 | knhi280125-dot|
| 3 | 范阮越姜|411314725 | phamnguyenvietkhuong-lgtm|
>>>>>>> e1ff2fcd3bfe5495ae7e4882a60b10d05be82053
