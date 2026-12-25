from openai import OpenAI
import json
from pydantic import BaseModel, Field


class MyResponse(BaseModel):
    name: str = Field(..., description="The name of the user")
    date_time: str = Field(..., description="The current date and time")

    
def getDateTime(name: str):
    """Get the current date and time for the given name  """
    from datetime import datetime
    return f'Hello {name}: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}'


client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
tools = [
    {
        "type": "function",
        "function": {
            "name": "getDateTime",
            "description": "Get the current date and time.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {"name": {"type": "string"}},
                "required": ["name"],
                "additionalProperties": False
            }
        }
    }
]
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "My name is Alice. Get the current date and time."}
]
res = client.chat.completions.parse(
    model="qwen3.5:2b",
    messages=messages,  # type:ignore
    tools=tools,  # type:ignore
    response_format=MyResponse  # type:ignore
)
print(res.model_dump())


def call_function(name: str, arguments: dict):
    if name == "getDateTime":
        return getDateTime(**arguments)
    else:
        raise ValueError(f"Unknown function: {name}")

for t in res.choices[0].message.tool_calls:  # type:ignore
    name = t.function.name
    arguments = json.loads(t.function.arguments)
    results = call_function(name, arguments)
    messages.append({"role": "tool", "tool_call_id": t.id,
                    "content": f"Tool call: {name} with arguments {arguments}"})
