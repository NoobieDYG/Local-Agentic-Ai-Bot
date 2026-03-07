from fastapi import FastAPI
from llm.agent_core import Agent

app = FastAPI()
agent = Agent()

@app.post("/chat")
def chat(message: str):
    response = agent.run(message)
    return {"response": response}

@app.get("/")
def hello():
    return {"message": "Started and running"}