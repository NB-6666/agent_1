import json
from llm import call_llm
from tools import execute_tool

class Agent:

    def __init__(self, name, system_prompt, tools, max_steps=5):

        self.name = name

        self.system_prompt = system_prompt

        self.tools = tools

        self.max_steps = max_steps

        self.messages = []

        self.add_message("system", self.system_prompt)

    def add_message(self, role, content):

        self.messages.append({
            "role": role,
            "content": content
        })
    def clear_memory(self):
        self.messages.clear()
        self.add_message("system", self.system_prompt)

    def run(self, user_input):

        self.add_message("user", user_input)

        step = 0

        while True:

            if step >= self.max_steps:
                return "已达到最大执行次数，任务未完成。"

            step += 1

            print(f"第 {step} 轮决策")

            message = call_llm(self.messages, self.tools)

            if message is None:
                return "模型调用失败，请稍后重试。"

            self.messages.append(message)

            if message.tool_calls:

                for tool_call in message.tool_calls:

                    tool_id = tool_call.id

                    tool_name = tool_call.function.name

                    tool_arguments = tool_call.function.arguments

                    result=execute_tool(tool_name,tool_arguments)

                    result_str = json.dumps(result, ensure_ascii=False)

                    self.messages.append({
                        "role": "tool",
                        "tool_call_id": tool_id,
                        "content": result_str
                    })

            else:

                return message.content


