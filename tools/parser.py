from tools.tool_functions import Tools
import json



class Parser:

    def __init__(self):

        self.tools = Tools()
        self.tools_mapping = {}
        

    def load_tools(self, available_tools_path):
        with open(available_tools_path) as file:
            available_tools = json.load(file)['all_tools']

        tools_name = []
        for tool in available_tools:
            tool_name = tool["function"]["name"]
            callable_function = getattr(self.tools, tool_name)
            self.tools_mapping[tool_name] = callable_function
            tools_name.append(tool_name)

        return available_tools, tools_name


    def parse(self, function_name, arguments):
        # print("inside this function")
        tool_call_result = self.tools_mapping[function_name](**arguments)
        return tool_call_result