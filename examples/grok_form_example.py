"""
Grok form-filling example with Browser Use

Demonstrates selecting options, filling forms, and submitting.
Requires XAI_API_KEY environment variable.
"""

import os
from browser_use import Agent, Browser
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

llm = ChatOpenAI(
    model="grok-3",
    base_url="https://api.x.ai/v1",
    api_key=SecretStr(os.getenv("XAI_API_KEY", "")),
)

browser = Browser("chrome")

agent = Agent(
    task="""
    Go to https://httpbin.org/forms/post
    Fill out the form:
    - Customer name: Alex Grok
    - Telephone: 555-1234
    - E-mail: test@example.com
    - Size: Medium
    - Topping: select Bacon and Cheese
    - Delivery time: 12:00
    - Comments: Testing Grok browser automation
    Then submit the form and report the response.
    """,
    llm=llm,
    browser=browser,
    use_vision=True,
)

result = agent.run_sync()
print("\n=== Form Result ===")
print(result.final_result())
