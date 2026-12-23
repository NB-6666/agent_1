from agent import Agent
from config import MAX_STEPS
from prompt import system_prompt
from tools import tools

def main():

    agent = Agent(
        name="订单助手",
        system_prompt=system_prompt,
        tools=tools,
        max_steps=MAX_STEPS
    )

    print(f"{agent.name} 已启动")

    while True:

        user_input = input("你：").strip()

        if user_input == "exit":
            break

        if user_input == "clear":
            agent.clear_memory()
            print("记忆已清空")
            continue

        if not user_input:
            continue

        answer = agent.run(user_input)

        print("AI：", answer)


if __name__ == "__main__":
    main()