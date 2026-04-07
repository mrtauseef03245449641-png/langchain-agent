"""
Unified CLI for Search Agent - supports both Local (Ollama) and OpenAI modes.

Usage:
    MODE=local python run_agent.py      # Uses LangChain + Ollama
    MODE=openai python run_agent.py    # Uses OpenAI Agents SDK

Or set MODE in .env file.
"""

import os
import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv

load_dotenv()

MODE = os.getenv("MODE", "local").lower()

if MODE == "openai":
    # OpenAI Agents SDK mode
    from openai_agents.search_agent_openai import search_agent, run_query as run_query_openai
    print("Mode: OpenAI Agents SDK")
elif MODE == "local":
    # LangChain + Ollama mode
    from langchain_ollama import ChatOllama
    from langchain_core.messages import HumanMessage, AIMessage
    from langchain.agents import create_agent
    from tools import search_web

    MODEL_NAME = os.getenv("MODEL_NAME", "minimax-m2.5")
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
    MAX_TURNS = int(os.getenv("MAX_TURNS", "5"))

    llm = ChatOllama(model=MODEL_NAME, temperature=TEMPERATURE)

    agent = create_agent(
        model=llm,
        tools=[search_web],
        system_prompt="You are a helpful search assistant. Use the search_web tool to find current information when needed.",
    )

    chat_history = []

    def run_query(question: str) -> str:
        current_turns = len(chat_history) // 2
        if current_turns >= MAX_TURNS:
            chat_history.clear()
            return "Context window full, starting fresh."

        messages = chat_history + [HumanMessage(content=question)]
        response = agent.invoke({"messages": messages})
        answer = response["messages"][-1].content

        chat_history.append(HumanMessage(content=question))
        chat_history.append(AIMessage(content=answer))
        return answer

    print("Mode: Local (Ollama + LangChain)")
else:
    print(f"Unknown MODE: {MODE}. Use 'local' or 'openai'")
    sys.exit(1)


def main():
    print(f"Search Agent ({MODE.upper()})")
    print("=" * 40)
    print("Type 'quit' to exit, 'clear' to reset chat\n")

    if MODE == "openai":
        chat_history = []

        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() == "quit":
                print("Goodbye!")
                break
            if user_input.lower() == "clear":
                chat_history.clear()
                print("Memory cleared!\n")
                continue

            try:
                response = run_query_openai(user_input)
                print(f"AI: {response}\n")
            except Exception as e:
                print(f"Error: {e}\n")
    else:
        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() == "quit":
                print("Goodbye!")
                break
            if user_input.lower() == "clear":
                chat_history.clear()
                print("Memory cleared!\n")
                continue

            try:
                response = run_query(user_input)
                print(f"AI: {response}\n")
            except Exception as e:
                print(f"Error: {e}\n")


if __name__ == "__main__":
    main()