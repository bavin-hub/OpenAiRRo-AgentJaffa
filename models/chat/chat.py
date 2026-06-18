from tools.parser import Parser
import json
from ollama import chat
import time

with open('/home/bavin/ws/OpenAiRRo-AgentJaffa/models/chat/model_config.json') as file:
    model_props_obj = json.load(file)




class Chat:
    def __init__(self):

        self.tool_parser = Parser()

        self.MODEL = model_props_obj['name']
        self.SYSTEM_PROMPT = self.load_system_prompt(model_props_obj['system_bio_path'],
                                        model_props_obj['system_prompt_path'])
        self.AVAILABLE_TOOLS, self.TOOLS = self.tool_parser.load_tools(model_props_obj['available_tools'])

        self.messages = [
            {
                "role": "system",
                "content": self.SYSTEM_PROMPT
            }
        ]


    def load_system_prompt(self, system_bio_path, system_prompt_path):
        system_prompt = ''''''

        with open(system_bio_path, 'r', encoding='utf-8') as file:
            content = file.read()
            system_prompt += content
            system_prompt += '\n\n'

        with open(system_prompt_path, 'r', encoding='utf-8') as file:
            content = file.read()
            system_prompt += content

        return system_prompt

    
    def stream_response(self, messages):
        full_response = ""

        stream = chat(
            model=self.MODEL,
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


    def __call__(self, user_input):


        if user_input.lower() in {"exit", "quit"}:
            return "quit"

        self.messages.append({
            "role": "user",
            "content": user_input
        })

        while True:

            response = chat(
                model=self.MODEL,
                messages=self.messages,
                tools=self.AVAILABLE_TOOLS
            )

            assistant_message = response["message"]
            tool_calls = assistant_message.get("tool_calls", [])

            # If no tools are needed, stream the answer
            if not tool_calls:
                self.stream_response(self.messages)
                break

            self.messages.append(assistant_message)

            for tool_call in tool_calls:
                function_name = tool_call["function"]["name"]
                arguments = tool_call["function"]["arguments"]

                if function_name in self.TOOLS:
                    result = self.tool_parser.parse(function_name, arguments)

                    print(
                        f"\n[Tool] {function_name}({arguments}) -> {result}"
                    )

                    self.messages.append({
                        "role": "tool",
                        "name": function_name,
                        "content": result
                    })


    

    # def __call__(self):

    #     while True:
    #         user_input = input("\nYou: ")

    #         if user_input.lower() in {"exit", "quit"}:
    #             break

    #         self.messages.append({
    #             "role": "user",
    #             "content": user_input
    #         })

    #         while True:

    #             response = chat(
    #                 model=self.MODEL,
    #                 messages=self.messages,
    #                 tools=self.AVAILABLE_TOOLS
    #             )

    #             assistant_message = response["message"]
    #             tool_calls = assistant_message.get("tool_calls", [])

    #             # If no tools are needed, stream the answer
    #             if not tool_calls:
    #                 self.stream_response(self.messages)
    #                 break

    #             self.messages.append(assistant_message)

    #             for tool_call in tool_calls:
    #                 function_name = tool_call["function"]["name"]
    #                 arguments = tool_call["function"]["arguments"]

    #                 if function_name in TOOLS:
    #                     result = TOOLS[function_name](**arguments)

    #                     print(
    #                         f"\n[Tool] {function_name}({arguments}) -> {result}"
    #                     )

    #                     messages.append({
    #                         "role": "tool",
    #                         "name": function_name,
    #                         "content": result
    #                     })

































