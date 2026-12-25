from openai import OpenAI
# openai using ollama
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
model = "qwen3.5:2b"
messages: list[dict] = [
    {"role": "system", "content": "You are a helpful assistant."},
]
user_input = ""
while True:
    user_input = input("User: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    res = client.chat.completions.create(
        model=model,
        messages=messages  # type:ignore
    )
    messages.append({"role": "user", "content": user_input})
    messages.append(
        {"role": "assistant", "content": res.choices[0].message.content})
    print("Assistant:", res.choices[0].message.content)
