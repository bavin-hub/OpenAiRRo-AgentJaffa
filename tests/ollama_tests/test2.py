from ollama import chat
import time

# Conversation history
messages = [
    {
        'role': 'system',
        'content': 'You are a helpful assistant.',
    }
]

while True:
    user_input = input("You: ")

    if user_input.lower() in {"exit", "quit"}:
        break

    # Add user message to history
    messages.append({
        'role': 'user',
        'content': user_input,
    })

    print("Assistant: ", end="", flush=True)

    assistant_response = ""

    # Stream tokens as they are generated
    stream = chat(
        model='huihui_ai/gemma-4-abliterated:e4b',
        messages=messages,
        stream=True,
    )

    for chunk in stream:
        content = chunk["message"]["content"]
        assistant_response += content
        print(content, end="", flush=True)
        time.sleep(0.01)

    print("\n")

    # Add assistant response to history
    messages.append({
        'role': 'assistant',
        'content': assistant_response,
    })