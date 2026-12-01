from ollama import chat

messages = [
    {
        'role': 'user',
        'content': 'What is 17 × 23?'
    }
]

response = chat(
    model = "dolphin-mistral:7b",
    think = False,
    messages=messages,
)

print("Delta:", response.message.content)