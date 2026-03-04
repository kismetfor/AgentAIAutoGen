import asyncio
import json
import os
from email.policy import default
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
    assistant1 = AssistantAgent(name="Helper", model_client=model_client,
                                )
    assistant2 = AssistantAgent(name="BackupHelper", model_client=model_client,
                                )

    await Console(assistant1.run_stream(task="我最喜欢的颜色是粉色"))

    state = await assistant1.save_state()
    with open("memory.json", "w") as f:
        json.dump(state, f, default=str)

    with open(f"memory.json", "r") as f:
        saved_state = json.load(f)
    await assistant2.load_state(saved_state)

    await Console(assistant2.run_stream(task="我最喜欢的颜色是什么？"))

    await model_client.close()

asyncio.run(func1())

