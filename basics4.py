import asyncio
import os
from pathlib import Path

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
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
    assistant1 = AssistantAgent(name="MathTutor", model_client=model_client,
                                system_message="你是一名数学导师，你很有帮助，帮助用户解决数学问题吧,"
                                               "当用户说感谢语后，确认并且回复‘结束课程’")
    user_proxy = UserProxyAgent(name="Student")

    team = RoundRobinGroupChat(participants=[assistant1, user_proxy],
                               termination_condition=TextMentionTermination("结束课程"))
    await Console(team.run_stream(task="我对算数有疑问，讲解一下 2*4+5"))
    await model_client.close()

asyncio.run(func1())

