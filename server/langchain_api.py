#pip install langchain
#如要用openai大模型，几个国产大模型也可以直接用openai的包
#pip install langchain-openai

from langchain_openai import ChatOpenAI

import env

llm = ChatOpenAI(
    model=env.MODEL_NAME,
    api_key=env.API_KEY,
    base_url=env.API_URL,
    temperature=0.3,
)

full_response = ""
for chunk in llm.stream("介绍下你自己"):
    print(chunk.content, end="", flush=True)
    full_response += chunk.content