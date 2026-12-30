"""Interactive terminal application with optional AI and speech support."""
import os
import argparse

from . import __version__
from .core import Assistant, extract_wake


def confirm(prompt):
    return input(f"{prompt} [y/N] > ").strip().lower() in ("y", "yes")


def create_assistant(local_only=False):
    key = os.getenv("GROQ_API_KEY", "").strip()
    if local_only or not key:
        return Assistant()
    try:
        from groq import Groq, APIError, APIConnectionError, RateLimitError
    except ImportError:
        print("未安裝 AI 選用套件；目前使用本機模式。")
        return Assistant()
    if not confirm("啟用 AI？提問和近期對話會傳送至 Groq。"):
        return Assistant()
    return Assistant(Groq(api_key=key), api_errors=(APIError, APIConnectionError, RateLimitError))


def create_voice():
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.setProperty("rate", int(os.getenv("JARVIS_VOICE_RATE", "185")))
        return engine
    except Exception:
        print("無法啟動語音播放，將以文字顯示。")
        return None


def speak(engine, text):
    if not text:
        return
    print("JARVIS >", text, flush=True)
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception:
            print("語音播放失敗，請閱讀上方文字。")


def recognize(sr, recognizer, source, timeout=3, limit=10):
    audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=limit)
    return recognizer.recognize_google(audio, language="zh-TW").strip()


def wake_mode(sr, recognizer, assistant, engine):
    if not confirm("持續聆聽會將每段收音傳送至 Google（含喚醒前語音）。請確認周圍的人同意"):
        return
    print("持續聆聽中。說「Jarvis」或「賈維斯」。按 Ctrl+C 停止。")
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            while True:
                try:
                    text = recognize(sr, recognizer, source)
                    query = extract_wake(text)
                    if query is None:
                        continue
                    if not query:
                        speak(engine, "我在。")
                        query = recognize(sr, recognizer, source, timeout=7, limit=12)
                    print("你 >", query, flush=True)
                    if query.strip() in ("停止聆聽", "停止監聽"):
                        speak(engine, "已停止持續聆聽。")
                        return
                    reply, active = assistant.answer(query)
                    speak(engine, reply)
                    if not active:
                        return
                except (sr.WaitTimeoutError, sr.UnknownValueError):
                    continue
                except sr.RequestError:
                    print("Google 語音辨識連線失敗，已回到主選單。")
                    return
    except KeyboardInterrupt:
        print("\n已停止持續聆聽。")
    except (OSError, AttributeError, ImportError):
        print("麥克風無法使用，可改用文字模式。")


def main(argv=None):
    parser = argparse.ArgumentParser(description="JARVIS desktop assistant")
    parser.add_argument("--text-only", action="store_true", help="Disable microphone and speech output")
    parser.add_argument("--local-only", action="store_true", help="Disable AI chat and voice input; explicit web commands still open the browser")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)

    try:
        assistant = create_assistant(args.local_only)
        sr = None
        recognizer = None
        if not (args.text_only or args.local_only):
            try:
                import speech_recognition as sr
                recognizer = sr.Recognizer()
            except ImportError:
                print("未安裝語音辨識套件，可使用文字模式。")
        engine = None if args.text_only or args.local_only else create_voice()
        print(f"JARVIS {__version__} 已啟動。")
        if assistant.client is None:
            print("本機指令模式：AI 對話未啟用。")
        while True:
            mode = input("\nw 持續聆聽 / Enter 單次語音 / t 文字 / q 結束 > ").strip().lower()
            if mode == "q":
                break
            if mode == "t":
                text = input("你 > ").strip()
            elif mode in ("", "w"):
                if sr is None:
                    print("語音輸入未啟用，請使用 t。")
                    continue
                if mode == "w":
                    wake_mode(sr, recognizer, assistant, engine)
                    continue
                if not confirm("本次語音將傳送至 Google 進行辨識，是否繼續？"):
                    continue
                try:
                    with sr.Microphone() as source:
                        recognizer.adjust_for_ambient_noise(source, duration=0.7)
                        print("請說話……")
                        text = recognize(sr, recognizer, source, timeout=7, limit=12)
                    print("你 >", text)
                except (sr.WaitTimeoutError, sr.UnknownValueError):
                    print("沒有聽清楚，請再試一次。")
                    continue
                except (sr.RequestError, OSError, AttributeError, ImportError):
                    print("語音辨識無法使用，可改用文字模式。")
                    continue
            else:
                print("請按 Enter，或輸入 w / t / q。")
                continue
            reply, active = assistant.answer(text)
            speak(engine, reply)
            if not active:
                break
    except (KeyboardInterrupt, EOFError):
        print("\nJARVIS > 再見。")


if __name__ == "__main__":
    main()
