from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

llm = ChatOllama(model="llama3.2:latest")

response = llm.invoke("What is the capital of France?")
print(response.content)

# from ollama import chat

# response = chat(
#     model='llama3.2:latest',
#     messages=[{'role': 'user', 'content': 'Hello!'}],
# )
# print(response.message.content)