from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent

from langchain_openai import ChatOpenAI

from langchain_tavily import TavilySearch

from typing import List
from pydantic import BaseModel, Field

class JobPost(BaseModel):
    company: str = Field(description="Name of the company for who has the job vacancy")
    responsibilities: List[str] = Field(description="List of all the job responsibilites")
    requirements: List[str] = Field(description="List of all requirements for the candidates")
    salary: int = Field(description="Salary for the job")
    location: str = Field(description="Location of the Job")
    source_url: str = Field(description="Source URL from which this job was fetched from")

class JobResponse(BaseModel):
    jobs: List[JobPost] = Field(description="List of job posts")



def main():
    tools = [TavilySearch()]
    llm = ChatOpenAI(
        model="gpt-5",
        temperature=0
    )
    job_search_agent = create_agent(model=llm, tools=tools, response_format=JobResponse)

    query = HumanMessage(content="Search for top 5 MNCs software engineering jobs based in Pune, India for Javascript(full stack) and AI as requirement with experience of 6+ years")

    response = job_search_agent.invoke({"messages": [query]})

    structured = response.get("structured_response")
    print(structured)

    # print(f"Output:- {resposne["messages"][-1].content}")

main()
