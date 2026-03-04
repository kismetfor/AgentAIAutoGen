import asyncio
import os
from pathlib import Path

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import MultiModalMessage
from autogen_agentchat.ui import Console
from autogen_core import Image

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
    image = Image.from_file(Path("/Users/han/Documents/files_chatbox/test_img.png"))
    multi_message = MultiModalMessage(
        content=["这张图片里面有哪些 app", image], source="user"
    )
    assistant = AssistantAgent(name="assistant", model_client=model_client)
    await Console(assistant.run_stream(task=multi_message))
    await model_client.close()

asyncio.run(func1())

