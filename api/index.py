
import os
from dotenv import load_dotenv

load_dotenv()

# Validate API key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise RuntimeError(
        "OPENROUTER_API_KEY is missing. "
        "Check Vercel Environment Variables."
    )

from langchain_openrouter import ChatOpenRouter
from langgraph.prebuilt import create_react_agent

from flight_tool import search_flight
from tavily_tool import search_hotel

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Travel AI Agent")


llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b",
    temperature=0,
    api_key=OPENROUTER_API_KEY
)

tools = [search_flight, search_hotel]

agent = create_react_agent(
    model=llm,
    tools=tools
)


class QueryRequest(BaseModel):
    query: str


@app.get("/")
async def root():
    return {"status": "success", "message": "API is running"}


@app.post("/chat")
async def chat(request: QueryRequest):
    try:
        response = await agent.ainvoke({
            "messages": [("user", request.query)]
        })

        return {
            "response": response["messages"][-1].content
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Agent execution failed"
        )
