import unittest
from datetime import datetime
from types import SimpleNamespace
from unittest.mock import Mock
from urllib.parse import quote_plus

from jarvis.core import Assistant, LOCAL_ONLY, extract_wake


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.opener = Mock(return_value=True)
        self.assistant = Assistant(opener=self.opener, clock=lambda: datetime(2026, 12, 29, 19, 30))

    def test_wake_words(self):
        self.assertEqual(extract_wake("Jarvis，現在幾點"), "現在幾點")
        self.assertEqual(extract_wake("賈維斯"), "")
        self.assertIsNone(extract_wake("現在幾點"))

    def test_time_and_date(self):
        self.assertIn("19", self.assistant.answer("時間")[0])
        self.assertIn("2026 年 12 月 29 日", self.assistant.answer("日期")[0])

    def test_search_only_opens_explicit_https_url(self):
        self.assistant.answer("搜尋 Python 中文")
        self.opener.assert_called_once_with("https://www.google.com/search?q=" + quote_plus("Python 中文"))

    def test_youtube(self):
        self.assistant.answer("開啟 YouTube")
        self.opener.assert_called_once_with("https://www.youtube.com")

    def test_failed_browser(self):
        self.opener.return_value = False
        self.assertIn("無法", self.assistant.answer("開啟 YouTube")[0])

    def test_quit_and_offline(self):
        self.assertFalse(self.assistant.answer("離開")[1])
        self.assertEqual(self.assistant.answer("其他問題"), (LOCAL_ONLY, True))

    def test_history_limit_and_clear(self):
        client = Mock()
        client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="你好"))]
        )
        assistant = Assistant(client=client)
        for idx in range(8):
            assistant.answer(f"question {idx}")
        self.assertEqual(len(assistant.history), 12)
        self.assertEqual(assistant.history[0]["content"], "question 2")
        assistant.answer("清除對話")
        self.assertEqual(assistant.history, [])

    def test_api_failure_does_not_change_history(self):
        client = Mock()
        client.chat.completions.create.side_effect = ConnectionError("network")
        assistant = Assistant(client=client, api_errors=(ConnectionError,))
        self.assertIn("ConnectionError", assistant.answer("你好")[0])
        self.assertEqual(assistant.history, [])


if __name__ == "__main__":
    unittest.main()
