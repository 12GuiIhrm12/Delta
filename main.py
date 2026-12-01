from ollama import chat

messages = [
    {
        'role': 'user',
        'content': 'Quanto é 9 x 9?'
    }
]

response = chat(
    model = "delta1.0:9b",
    think = False,
    messages=messages,
)

print("Delta:", response.message.content)