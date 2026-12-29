"""
Grok + Browser Use example (browser-use 1.0 compatible)

Setup:
1. Get an xAI API key from https://console.x.ai
2. export XAI_API_KEY=your_key_here
3. uv add 'browser-use==1.0.12'
4. uv run examples/grok_example.py

Uses browser_use.ChatOpenAI with the xAI OpenAI-compatible endpoint.
"""

import os
from browser_use import Agent, Browser, ChatOpenAI

api_key = os.getenv("XAI_API_KEY")
if not api_key:
    raise SystemExit("Set XAI_API_KEY environment variable first")

# Grok via OpenAI-compatible endpoint
llm = ChatOpenAI(
    model="grok-3",  # or grok-4, grok-4.1-fast, etc.
    base_url="https://api.x.ai/v1",
    api_key=api_key,
)

# Your open Chrome (with logins) or Browser("chromium") for a fresh one
browser = Browser("chrome")

agent = Agent(
    task="Go to https://github.com/browser-use/browser-use, read the star count, then go to https://x.ai and summarize what Grok is in one sentence.",
    llm=llm,
    browser=browser,
)

result = agent.run_sync()
print("\n=== Final Result ===")
print(result.final_result())
