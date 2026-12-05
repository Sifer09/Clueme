# Clueme

An experimental desktop assistant that combines screen capture and AI analysis.

**Status:** early prototype / work in progress. This repository is a clean starter implementation, not a claim that every planned feature is complete.

## Features
- Manual screen capture with `Alt+Enter`
- Vision-model analysis through an OpenAI-compatible API
- PySide6 desktop window
- Configurable model, endpoint, and global hotkeys
- Screenshots are captured only after the user triggers analysis

## Setup
Requires Python 3.10+ and a vision-capable model/API key.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, add your API key, then run:

```bash
python main.py
```

Default shortcuts: `Alt+Enter` capture, `Ctrl+Alt+Q` quit, `Ctrl+Alt+R` clear.

## Configuration
`AI_API_KEY`, `AI_BASE_URL`, `AI_MODEL`, `CAPTURE_HOTKEY`, `QUIT_HOTKEY`, `RESET_HOTKEY`.

Default endpoint: `https://generativelanguage.googleapis.com/v1beta/openai/`
Default model: `gemini-2.5-flash`

Use a model that supports image input. Model availability depends on your provider.

## Privacy
The screenshot is sent to the API provider configured in `.env` only after the user triggers capture. Avoid capturing passwords, private messages, financial information, or other sensitive content. Review the provider's data-handling terms.

## Roadmap
- [ ] Region-based capture
- [ ] OCR-only mode
- [ ] Local model support
- [ ] User-controlled conversation history
- [ ] Windows packaging

Contributions and bug reports are welcome. Never include API keys or private screenshots in issues.

## License
MIT. See `LICENSE`.
