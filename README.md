# JARVIS Desktop Assistant

[繁體中文](README.zh-TW.md)

A small, extensible terminal-based assistant for Traditional Chinese speakers. It combines deterministic local commands, optional AI chat, and optional speech input/output.

**Status:** 0.5.1 preview, derived from the original JARVIS V0.4 project. Windows is the original voice development platform; voice support on other systems has not been validated. Text mode is intended for Windows, macOS and Linux.

## Features

- Local time, date, help and browser commands.
- Optional Groq-powered conversation with a short in-memory conversation history.
- Optional Google speech recognition and system speech synthesis.
- Explicitly activated single-utterance or continuous-listening mode.
- Text-only and local-only modes that do not require an AI account or microphone.
- A small separation between core logic and CLI, with offline unit tests.

## Quick start

Python 3.10+ is required. Run from the repository directory:

```sh
python main.py --local-only
```

Alternatively, install the package locally:

```sh
python -m venv .venv
python -m pip install -e .
python -m jarvis --local-only
```

Activate the virtual environment before installing if your shell does not already use it. On Windows PowerShell, you can avoid changing the execution policy:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe main.py --local-only
```

## Optional integrations

To install the original full set of integrations in an activated virtual environment:

```sh
python -m pip install -r requirements.txt
```

You can also install only `.[ai]` or `.[voice]` using pip. Voice recognition requires a microphone and working audio drivers; platform-specific audio installation may be needed.

AI chat is optional. If you already have an authorized Groq API key, make it available via the `GROQ_API_KEY` environment variable in your local environment. Do not place credentials in code, the repository, or shared logs. The model is configurable through `GROQ_MODEL` (default from V0.4: `openai/gpt-oss-20b`). Model availability depends on the provider. Start with `python main.py`, or use `--text-only` for AI chat without voice.

## Controls

| Input | Behavior |
| --- | --- |
| `t` | Type a question or command |
| Enter | Ask permission for one microphone utterance |
| `w` | Ask permission to enter continuous listening |
| `q` | Exit |
| Ctrl+C | Stop continuous listening or exit |
| `時間` / `time` | Local time |
| `日期` / `date` | Local date |
| `搜尋 Python` | Open search results in the default browser |
| `開啟 YouTube` | Open YouTube |
| `清除對話` / `clear` | Clear this session's AI conversation history |

## Privacy

Microphone input is off until explicitly enabled. Speech recognition uses Google's online service; continuous mode sends speech before the wake word is detected. It is **not** offline wake-word detection. Get permission from anyone whose voice might be captured. AI questions and recent conversation history are sent to Groq only when AI mode is enabled. This project does not write conversation history to disk, but third-party services may handle data under their own policies. The `--local-only` flag disables AI chat and voice features; explicit browser commands still open external websites. See [PRIVACY.md](PRIVACY.md).

## Architecture

```text
main.py / python -m jarvis
          |
     jarvis/cli.py  (input, output, integration setup)
          |
     jarvis/core.py (commands, wake-word extraction, conversation)
          |
 optional AI client / browser
```

## Development and contribution

```sh
python -m unittest discover -s tests -v
python main.py --version
```

The tests do not use credentials, microphones, or external services. Read [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance and [SECURITY.md](SECURITY.md) for reporting vulnerabilities. The [roadmap](ROADMAP.md) lists proposed features; none should be interpreted as already implemented.

## License

MIT; see [LICENSE](LICENSE). This is an independently developed utility and is not affiliated with any fictional character's rights holders or third-party AI providers.
