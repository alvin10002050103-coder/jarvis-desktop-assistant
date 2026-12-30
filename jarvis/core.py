"""Text commands and conversation logic; no hardware or network dependency."""
import os
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus

SYSTEM = {
    "role": "system",
    "content": "你叫 JARVIS，是一位實用的語音助理。請預設使用繁體中文，回答自然且簡潔。不要聲稱已經操作電腦或查詢即時資料，除非確實有執行。",
}
LOCAL_ONLY = "尚未設定或啟用 AI 對話。本機指令仍可使用。"


def extract_wake(text):
    lower = text.lower()
    candidates = ("jarvis", "賈維斯", "贾维斯", "傑維斯", "杰维斯")
    matches = [(lower.find(word), word) for word in candidates if lower.find(word) >= 0]
    if not matches:
        return None
    position, word = min(matches, key=lambda pair: pair[0])
    return text[position + len(word):].strip(" ，。！？,.!?")


class Assistant:
    def __init__(self, client=None, model=None, api_errors=(), opener=None, clock=None):
        self.client = client
        self.model = model or os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
        self.api_errors = api_errors
        self.opener = opener or webbrowser.open
        self.clock = clock or datetime.now
        self.history = []

    def local_command(self, text):
        text = text.strip()
        lower = text.lower()
        if lower in ("離開", "退出", "exit", "quit"):
            return "再見。", False
        if lower in ("清除對話", "清除記憶", "clear"):
            self.history.clear()
            return "已清除本次對話紀錄。", True
        if lower in ("幫助", "指令", "help"):
            return "可以問我問題，也可以說時間、日期、搜尋加上關鍵字、開啟 YouTube、清除對話或離開。", True
        if lower in ("時間", "現在時間", "現在幾點", "time"):
            now = self.clock()
            return f"現在時間 {now.hour:02d} 點 {now.minute:02d} 分。", True
        if lower in ("日期", "今天日期", "今天幾號", "date"):
            now = self.clock()
            return f"今天是 {now.year:04d} 年 {now.month:02d} 月 {now.day:02d} 日。", True
        url = None
        if lower.replace(" ", "") == "開啟youtube":
            url = "https://www.youtube.com"
        elif text.startswith("搜尋") and text[2:].strip():
            url = "https://www.google.com/search?q=" + quote_plus(text[2:].strip())
        if url:
            try:
                if self.opener(url):
                    return "已請瀏覽器開啟網頁。", True
            except (OSError, webbrowser.Error):
                pass
            return "無法開啟瀏覽器。", True
        return None

    def answer(self, text):
        if not text.strip():
            return "", True
        result = self.local_command(text)
        if result is not None:
            return result
        if self.client is None:
            return LOCAL_ONLY, True
        messages = [SYSTEM, *self.history, {"role": "user", "content": text}]
        try:
            completion = self.client.chat.completions.create(
                model=self.model, messages=messages, max_completion_tokens=400, timeout=30
            )
            reply = completion.choices[0].message.content
            if not reply or not reply.strip():
                return "AI 沒有回傳文字，請再試一次。", True
            self.history.extend([
                {"role": "user", "content": text},
                {"role": "assistant", "content": reply},
            ])
            del self.history[:-12]
            return reply, True
        except self.api_errors as exc:
            return f"AI 服務發生問題，請檢查網路、額度及設定。錯誤類型：{type(exc).__name__}", True
