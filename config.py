import os

def get_api_key():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError('OPENAI_API_KEY 为 None，请检查环境变量配置')
    return api_key


# print(get_api_key())