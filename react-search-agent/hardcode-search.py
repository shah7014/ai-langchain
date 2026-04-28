from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

@tool
def search(place: str) -> str:
    """
    Tool that searches over the internet to get weather for a place
    Args:
        query: The place to search weather for
    Returns:
        The current weather for the place
    """
    print(f"Searching for {place}")
    return f"Weather for the {place} is rainy"

def main():
    print("Hello from react-search-agent!")
    
    llm = ChatOpenAI(model="gpt-5")
    
    tools = [search]
    
    agent = create_agent(model=llm, tools=tools)
    
    response = agent.invoke({"messages": HumanMessage(content="What is the weather in Frankfurt?")})

    for (index, res) in enumerate(response.messages):
        print(f"{index}:- {res.content}")


if __name__ == "__main__":
    main()
