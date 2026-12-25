from openai import OpenAI
from pydantic import BaseModel, Field


class Event(BaseModel):
    name: str = Field(..., description="The name of the event")
    date: str = Field(...,
                      description="The date of the event in YYYY-MM-DD format")
    attendees: list[str] = Field(...,
                                 description="The names of attendees for the event")


client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

responses = client.chat.completions.create(
    model="qwen3.5:2b",
    messages=[
        {"role": "system", "content": "Extract Event information from the following text"}, {
            "role": "user", "content": "Event: AI Conference 2024, Date: 2024-09-15, Attendees: Alice, Bob, Charlie"}],
    response_format=Event  # type:ignore
)
print(responses.choices[0].message.content)
