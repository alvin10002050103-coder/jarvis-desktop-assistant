import contextlib
import io
import unittest
from unittest.mock import patch

from jarvis.cli import main


class CliTests(unittest.TestCase):
    def test_local_only_does_not_request_cloud_or_voice(self):
        output = io.StringIO()
        with patch.dict("os.environ", {"GROQ_API_KEY": "test-not-a-real-key"}):
            with patch("builtins.input", side_effect=["w", "", "t", "時間", "q"]):
                with patch("jarvis.cli.create_voice") as voice:
                    with contextlib.redirect_stdout(output):
                        main(["--local-only"])
                voice.assert_not_called()
        self.assertIn("語音輸入未啟用", output.getvalue())
        self.assertIn("現在時間", output.getvalue())

    def test_version(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            with self.assertRaises(SystemExit) as error:
                main(["--version"])
        self.assertEqual(error.exception.code, 0)
        self.assertIn("0.5.0", output.getvalue())


if __name__ == "__main__":
    unittest.main()
