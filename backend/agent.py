import json
from openai import OpenAI

from tools import TOOLS

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

SYSTEM_PROMPT = """
You are a tool-calling assistant.

Available tools:

get_weather(city)
get_stock_price(company)

Reply ONLY with JSON.

Tool call format:

{
  "tool":"tool_name",
  "input":"value"
}

If no tool is needed:

{
  "tool":"none",
  "answer":"your answer"
}
"""


def run_agent(query):
    try:

        response = client.chat.completions.create(
            model="qwen2.5:3b",
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": query
                }
            ],
            extra_body={
                "format": "json"
            }
        )

        result = json.loads(
            response.choices[0].message.content
        )

        tool = result.get("tool")

        if tool == "none":
            return result.get("answer", "")

        if tool not in TOOLS:
            return f"Unknown tool: {tool}"

        tool_input = result.get("input", "")

        return TOOLS[tool](tool_input)

    except Exception as e:
        return f"Error: {e}"