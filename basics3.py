import asyncio
import os
from pathlib import Path

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.messages import MultiModalMessage
from autogen_agentchat.teams import RoundRobinGroupChat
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
            "family": "unknown",
            "vision": False,
            "function_calling": False,
            "json_output": False,
            "structured_output": False
        }
    )
    assistant1 = AssistantAgent(name="MathTeacher", model_client=model_client,
                                system_message="你是一名数学老师，清楚的解释概念和步骤")
    assistant2 = AssistantAgent(name="Student", model_client=model_client,
                                system_message="你是一名好学的学生，提问问题并且展现出你的思考")
    team = RoundRobinGroupChat(participants=[assistant1, assistant2],
                               termination_condition=MaxMessageTermination(6))
    await Console(team.run_stream(task="讨论下立方，并且讲一下是如何作用的"))
    await model_client.close()

asyncio.run(func1())

