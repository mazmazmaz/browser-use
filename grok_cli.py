#!/usr/bin/env python3
"""
Simple CLI wrapper for running Grok-powered Browser Use tasks.

Usage:
  export XAI_API_KEY=your_key
  python grok_cli.py "Go to example.com and summarize the page"
"""

import os
import sys
from browser_use import Agent, Browser
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

def main():
    if len(sys.argv) < 2:
        print("Usage: python grok_cli.py \"your task here\"")
        sys.exit(1)

    task = " ".join(sys.argv[1:])
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        print("Error: Set XAI_API_KEY environment variable")
        sys.exit(1)

    llm = ChatOpenAI(
        model="grok-3",
        base_url="https://api.x.ai/v1",
        api_key=SecretStr(api_key),
    )

    browser = Browser("chrome")
    agent = Agent(task=task, llm=llm, browser=browser, use_vision=True)
    result = agent.run_sync()
    print(result.final_result())

if __name__ == "__main__":
    main()
