from ollama import chat
import time

def calculator(expression: str):
    return str(eval(expression, {"__builtins__": {}}))

def get_time():
    import time as t
    return t.ctime()

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate math expressions",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string"}
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "Get current time",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
]

TOOL_MAP = {
    "calculator": calculator,
    "get_time": lambda **kwargs: get_time(),
}

messages = [
    {"role": "system", "content": "You are a helpful assistant. you should use the tool results"}
]

model = "huihui_ai/gemma-4-abliterated:e4b"
model = "huihui_ai/qwen2.5-1m-abliterated:7b"

while True:
    user_input = input("You: ")
    if user_input.lower() in {"exit", "quit"}:
        break

    messages.append({"role": "user", "content": user_input})

    print("Assistant: ", end="", flush=True)

    stream = chat(
        model=model,
        messages=messages,
        tools=tools,
        stream=True,
    )

    full_content = ""
    tool_calls = None

    # 1. Stream output
    for chunk in stream:
        msg = chunk["message"]

        if "content" in msg and msg["content"]:
            print(msg["content"], end="", flush=True)
            full_content += msg["content"]

        # tool_calls may appear only at the end
        if msg.get("tool_calls"):
            tool_calls = msg["tool_calls"]

        time.sleep(0.01)

    print()

    assistant_message = {
        "role": "assistant",
        "content": full_content,
    }

    messages.append(assistant_message)

    # 2. If tool calls exist → execute tools
    if tool_calls:
        tool_messages = []

        for call in tool_calls:
            name = call["function"]["name"]
            args = call["function"]["arguments"]

            print(f"[Tool: {name} -> {args}]")

            result = TOOL_MAP[name](**args)
            print("results : ", result)

            tool_messages.append({
                "role": "tool",
                "name": name,
                "content": result,
            })

        messages.extend(tool_messages)

        # 3. Ask model to continue after tool result
        final = chat(
            model=model,
            messages=messages,
        )

        final_msg = final["message"]["content"]

        print("Assistant:", final_msg)

        messages.append({
            "role": "assistant",
            "content": final_msg,
        })