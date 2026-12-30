# Privacy and data flow

- Local commands read the current time or respond locally. Explicit browser commands may send the search query to a website.
- Microphone access requires explicit interactive confirmation. Google speech recognition receives audio, including speech before detection of the wake word in continuous mode. This is not local wake-word detection.
- If Groq integration is configured and enabled, the input text and up to six recent user/assistant turns are sent to the configured model. The application does not persist them to disk. The clear command clears in-memory history, not any third-party copies.
- Console output may display queries and replies; avoid sharing logs containing personal information.
- The API key must be kept in local environment variables. Do not commit it.
- The flags `--text-only` and `--local-only` allow reduced-data modes. No background microphone startup or automatic recording is implemented.
- External providers and websites have their own privacy policies and data retention practices.
