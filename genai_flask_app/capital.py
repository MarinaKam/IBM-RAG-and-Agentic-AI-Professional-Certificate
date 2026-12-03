from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen2.5:14b",
    base_url="http://localhost:11434",
    temperature=0,
    num_predict=100
)

response = model.invoke("Only reply with the answer. What is the capital of Canada?")
print(response.content)
