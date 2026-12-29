# Using Browser Use with Grok (xAI)

This fork is customized for easy use with **Grok**.

## Quick Start

1. Get an API key from [console.x.ai](https://console.x.ai)
2. Set it:
   ```bash
   export XAI_API_KEY=xai-your-key-here
   ```
3. Install:
   ```bash
   uv init --python 3.12 my-agent && cd my-agent
   uv add browser-use langchain-openai
   ```
4. Run the example:
   ```bash
   uv run examples/grok_example.py
   ```

## Models

Common working models (check console.x.ai for the latest):
- `grok-3`
- `grok-4`
- `grok-4.1-fast`
- `grok-2-1212`

The xAI API is OpenAI-compatible, so any model that supports tool/function calling works well with Browser Use.

## Local Chrome vs Cloud

- `Browser("chrome")` — uses your real Chrome with existing logins (recommended for most tasks)
- `Browser("chromium")` — clean isolated browser
- Or omit `browser=` to use Browser Use Cloud (requires their API key)

## Tips

- Set `use_vision=True` if you want Grok to look at screenshots
- For long tasks, increase `max_steps` if needed
- The agent writes Python that controls the browser via Chrome DevTools Protocol

Fork of the excellent [browser-use/browser-use](https://github.com/browser-use/browser-use). Enjoy!
