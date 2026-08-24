import asyncio
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage
import os
import model

load_dotenv()

async def chat(human_message:str,system_message:str=os.getenv("SYSTEM_MESSAGE")):
    messages=[
        {"role":"system","content":system_message},
        {"role":"user","content":human_message}
    ]
    response=await model_online.llm2.ainvoke(messages)
    messages.append({"role":"assistant","content":response.content})
    return messages
a=asyncio.run(chat("hello world"))
print(a)

