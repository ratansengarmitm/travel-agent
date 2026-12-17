from tavily import TavilyClient
import requests
import os
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


@tool
def search_hotel(query: str) -> str:
    """
    hotel tool to search hotels 
    """
    print("using hotel tool ")
    tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
    response = tavily_client.search(query=query, max_results=2)
    hotel = []
    for res in response.get("results", []):
        name = res.get("title")
        content = res.get("content")
        url = res.get("url")
        hotel.append(
            f"""
    "title": {name}.
    "content": {content},
    "url": {url}
    """
        )

    return "\n".join(hotel)