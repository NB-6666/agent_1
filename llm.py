import openai
from openai import OpenAI
from config import API_KEY,BASE_URL,MAX_STEPS,MODEL_NAME



client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)





def call_llm(messages, tools):

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            tools=tools
        )

        return response.choices[0].message

    except openai.APITimeoutError:
        print("模型请求超时，请稍后重试。")
        return None


    except openai.APIConnectionError:
        print("网络连接失败，请检查网络。")
        return None

    except openai.AuthenticationError:
        print("身份验证失败，请检查API Key。")
        return None

    except openai.RateLimitError:
        print("请求频率过高，请稍后重试。")
        return None

    except openai.APIError as e:
        print("模型调用失败：", type(e).__name__)
        return None

