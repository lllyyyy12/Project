import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI
from openai import api_key

load_dotenv()
#国内
llm = ChatOpenAI(
    model=os.getenv("MODEL_NAME"),
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("DEEPSEEK_API_KEY")
)

#国外
llm1=ChatOpenAI(
    model=os.getenv("CLOASEAI_MODEL"),
    base_url=os.getenv("CLOASEAI_BASE_URL"),
    api_key=os.getenv("CLOSEAI_API_KEY")
)
#本地
llm2=ChatOpenAI(
    model=os.getenv("OLLAMA_MODEL"),
    base_url=os.getenv("OLLAMA_BASE_URL"),
    api_key='o'

)
