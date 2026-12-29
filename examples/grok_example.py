"""
Grok + Browser Use example

Setup:
1. Get an xAI API key from https://console.x.ai
2. export XAI_API_KEY=your_key_here
3. uv init --python 3.12 my-grok-agent && cd my-grok-agent && uv add 'browser-use'
4. uv run examples/grok_example.py

This uses your local Chrome (or Chromium) with Grok as the brain.
"""

import os
from browser_use import Agent, Browser
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

# Configure Grok via OpenAI-compatible endpoint
llm = ChatOpenAI(
    model="grok-3",  # or grok-4, grok-4.1-fast, etc. — check https://console.x.ai for current models
    base_url="https://api.x.ai/v1",
    api_key=SecretStr(os.getenv("XAI_API_KEY", "")),
)

# Use your local Chrome (keeps your logins) or Browser('chromium') for a clean one
browser = Browser("chrome")

agent = Agent(
    task="Go to https://github.com/browser-use/browser-use, read the star count, then go to https://x.ai and summarize what Grok is in one sentence.",
    llm=llm,
    browser=browser,
    use_vision=True,  # Grok supports vision
)

result = agent.run_sync()
print("\n=== Final Result ===")
print(result.final_result())
