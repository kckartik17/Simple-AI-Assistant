import json

from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP

load_dotenv()

client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

messages = []

messages.append(
    {
        "role": "system",
        "content": "Act as a very humble and helpful assistant. Always respond under 20 words.",
    }
)

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit", "bye", "goodbye", "stop", "end", "close"]:
        print("Exiting the chat. Goodbye!")
        break

    messages.append({"role": "user", "content": user_input})

    while True:
        response = client.chat.completions.create(
            model=os.getenv("MODEL"), messages=messages, tools=TOOLS
        )

        msg = response.choices[0].message

        if msg.tool_calls:
            messages.append({"role": "assistant", "content": msg.content})

            for tool_call in msg.tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments or "{}")

                if func_name in FUNCTION_NAME_TO_FUNCTION_MAP:
                    func = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
                    result = func(**func_args)
                    messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": str(result),
                        }
                    )
        else:
            break

        msg = response.choices[0].message

    messages.append({"role": "assistant", "content": msg.content})

    print(f"Assistant: {msg.content}")
