from ollama import chat
import time


MODEL = "huihui_ai/gemma-4-abliterated:e4b"
MODEL = "huihui_ai/qwen2.5-1m-abliterated:7b"
MODEL = "huihui_ai/qwen3.5-abliterated:9b"

SYSTEM_BIO_PATH = "/home/bavin/ws/OpenAiRRo-AgentJaffa/configs/system_bio.md"
SYSTEM_PROMPT_PATH = "/home/bavin/ws/OpenAiRRo-AgentJaffa/configs/system_prompt.md"

SYSTEM_BIO = ''''''
SYSTEM_PROMPT = ''''''

with open(SYSTEM_BIO_PATH, 'r', encoding='utf-8') as file:
    content = file.read()
    SYSTEM_BIO += content
    SYSTEM_BIO += '\n\n'

with open(SYSTEM_PROMPT_PATH, 'r', encoding='utf-8') as file:
    content = file.read()
    SYSTEM_BIO += content


# print(SYSTEM_BIO)


# 40.4371792,-79.9253822

def get_weather(city):
    return f"The weather in {city} is cold."


def play_music(artist_name, movie_name):
    return "Playing the song now"

def web_browser(search_query):
    results = ["https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://docs.pytorch.org/tutorials/beginner/basics/intro.html&ved=2ahUKEwikzvbWgoWVAxWXK1kFHUnEKuQQFnoECBkQAQ&usg=AOvVaw1AfuCBDeCSPZbDz6aDiKz8",
               "https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://www.learnpytorch.io/&ved=2ahUKEwikzvbWgoWVAxWXK1kFHUnEKuQQFnoECB0QAQ&usg=AOvVaw1VDU2-SEv9r0wwUIEBuCZd"]
    return f"here are the search results : {results}"


def control_drone(lat, long):
    return "the drone is going to this lat and long"

def control_humanoid(query):
    return f"executing the command - {query}"

def mail_access(to, content):
    return "sent mail successfully"

def home_control(command):
    return f"successfully executed the command {command}"


def video_control(video_query):
    return f"successfully playing the requested video"

def pc_control(pc_query):
    return f"successfully executing the pc query"

TOOLS = {
    "get_weather": get_weather,
    "play_music": play_music,
    "web_browser":web_browser,
    "control_drone":control_drone,
    "mail_access": mail_access,
    "control_humanoid": control_humanoid,
    "home_control": home_control,
    "video_control": video_control,
    "pc_control": pc_control,
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name"
                    }
                },
                "required": ["city"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "play_music",
            "description": "Play music according to artist or movie name",
            "parameters": {
                "type": "object",
                "properties": {
                    "artist_name": {
                        "type": "string",
                        "description": "the music artist name"
                    },
                    "movie_name": {
                        "type": "string",
                        "description": "the movie name"
                    }
                },
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "web_browser",
            "description": "searches web and gets results",
            "parameters": {
                "type": "object",
                "properties": {
                    "search_query": {
                        "type": "string",
                        "description": "the music artist name"
                    }
                },
                "required": ["search_query"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "control_drone",
            "description": "control and command the drone",
            "parameters": {
                "type": "object",
                "properties": {
                    "lat": {
                        "type": "string",
                        "description": "the latitude"
                    },
                    "long": {
                        "type": "string",
                        "description": "the longitude"
                    }
                },
                "required": ["lat", "long"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "mail_access",
            "description": "send mail",
            "parameters": {
                "type": "object",
                "properties": {
                    "to": {
                        "type": "string",
                        "description": "mail of the to person"
                    },
                    "content": {
                        "type": "string",
                        "description": "the content to be sent"
                    }
                },
                "required": ["to", "content"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "control_humanoid",
            "description": "send high level control commands to the humanoid robots",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "control query/command that the robot has to follow"
                    }
                },
                "required": ["query"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "pc_control",
            "description": "send high level commands to control the pc",
            "parameters": {
                "type": "object",
                "properties": {
                    "pc_query": {
                        "type": "string",
                        "description": "control query/command that will be executed by the pc"
                    }
                },
                "required": ["pc_query"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "home_control",
            "description": "send high level command to control all the appliances in the home",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "control query/command that will be used to control the house/home"
                    }
                },
                "required": ["command"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "video_control",
            "description": "send commands to control a video - play, delete, rewind, fast forward, pause",
            "parameters": {
                "type": "object",
                "properties": {
                    "video_query": {
                        "type": "string",
                        "description": "control command that will be used to control the video"
                    }
                },
                "required": ["video_query"]
            }
        }
    }
]

# messages = [
#     {
#         "role": "system",
#         "content": (
#             "You are a helpful assistant. "
#             "Use tools when needed. "
#             "For normal conversation answer directly."
#         )
#     }
# ]


messages = [
    {
        "role": "system",
        "content": SYSTEM_BIO
    }
]


def stream_response(messages):
    full_response = ""

    stream = chat(
        model=MODEL,
        messages=messages,
        stream=True
    )

    print("\nAssistant: ", end="", flush=True)

    for chunk in stream:
        text = chunk["message"]["content"]
        full_response += text
        print(text, end="", flush=True)
        time.sleep(0.01)

    print()

    messages.append({
        "role": "assistant",
        "content": full_response
    })


while True:
    user_input = input("\nYou: ")

    if user_input.lower() in {"exit", "quit"}:
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    while True:

        response = chat(
            model=MODEL,
            messages=messages,
            tools=tools
        )

        assistant_message = response["message"]
        tool_calls = assistant_message.get("tool_calls", [])

        # If no tools are needed, stream the answer
        if not tool_calls:
            stream_response(messages)
            break

        messages.append(assistant_message)

        for tool_call in tool_calls:
            function_name = tool_call["function"]["name"]
            arguments = tool_call["function"]["arguments"]

            if function_name in TOOLS:
                result = TOOLS[function_name](**arguments)

                print(
                    f"\n[Tool] {function_name}({arguments}) -> {result}"
                )

                messages.append({
                    "role": "tool",
                    "name": function_name,
                    "content": result
                })