"""Local agent using LangChain + Ollama with DuckDuckGo search."""

import os
from dotenv import load_dotenv

from langchain_ollama import ChatOllama
from langchain.agents import create_agent

from tools import search_web

# Load variables from the .env file into the environment
load_dotenv()

# Read configuration with sensible defaults
MODEL_NAME = os.getenv("MODEL_NAME", "minimax-m2.5")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

# LLM
llm = ChatOllama(
    model=MODEL_NAME,
    temperature=TEMPERATURE
)

# Agent with search tool
agent = create_agent(
    model=llm,
    tools=[search_web],
    system_prompt="You are a helpful search assistant. Use the search_web tool to find current information when needed.",
)

# Run the agent
response = agent.invoke(
    {"messages": [{"role": "user", "content": "What is the capital of France?"}]}
)

# Extract and display the final response
print(response["messages"][-1].content)