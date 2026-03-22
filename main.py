from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
from typing import List
from pydantic import BaseModel, Field

from dotenv import load_dotenv
load_dotenv()


class Source(BaseModel):
    """schema for a source used by the agent """
    url: str = Field(description="the url of the source")


class AgentResponse(BaseModel):
    """schema for the agent response"""
    answer: str = Field(description="the agent answer to the user query")
    sources: List[Source] = Field(
        default_factory=list, description="the list of sources used to generate the response")


llm = ChatOpenAI(base_url="http://127.0.0.1:1234/v1", api_key="not-needed")

tools = [TavilySearch()]

agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from react-search-agent!")
    result = agent.invoke(
        {"messages":
            HumanMessage(
                content="Search for 3 job posting for an ai engineer using langchain in the bay area on linkedin and list their details")
         }
    )
    print(result)


if __name__ == "__main__":
    main()
