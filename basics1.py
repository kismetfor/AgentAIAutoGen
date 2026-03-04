import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console

from config import get_api_key

from autogen_ext.models.openai import OpenAIChatCompletionClient
os.environ["OPENAI_API_KEY"] = get_api_key()

async def func1():
    model_client = OpenAIChatCompletionClient(
        model="deepseek-chat",
        base_url="https://api.silra.cn/v1",
        api_key=get_api_key(),
        model_info={
            "family": "unknown",  # ⭐ 必须加
            "vision": False,
            "function_calling": False,
            "json_output": False,
            "structured_output": False
        }
    )
    assistant = AssistantAgent(name="assistant", model_client=model_client)
    await Console(assistant.run_stream(task="你好，你是什么模型"))
    await model_client.close()

asyncio.run(func1())

