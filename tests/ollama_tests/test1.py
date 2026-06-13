from ollama import chat

response = chat(
    model='huihui_ai/gemma-4-abliterated:e4b',
    messages=[
        {
            'role': 'user',
            'content': 'Why is the sky blue?',
        }
    ],
)

print(response['message']['content'])