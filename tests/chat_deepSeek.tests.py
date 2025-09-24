from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek
import os

load_dotenv(".custom.env")
print(os.getenv("deepseek_api_key"))

llm = ChatDeepSeek(model="deepseek-chat", api_key=os.getenv("deepseek_api_key"))
print(llm)