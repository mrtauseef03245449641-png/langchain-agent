# LangChain Agent

A search agent project demonstrating two approaches:
1. **Local mode**: LangChain + Ollama (uses local models)
2. **OpenAI mode**: OpenAI Agents SDK (uses GPT models)

Both modes use **DuckDuckGo** for web search.

## Project Structure

```
langchain-agent/
├── openai_agents/
│   └── search_agent_openai/   # OpenAI Agents SDK implementation
│       └── __init__.py
├── notebooks/                   # Jupyter notebooks
├── src/
│   ├── agent.py               # Local agent (single query example)
│   ├── agent_cli.py           # Local agent CLI
│   ├── run_agent.py           # Unified CLI (switchable modes)
│   ├── tools.py               # DuckDuckGo search tool
│   ├── agent_script.py        # Original script (unused)
│   └── main.py                # Original main (unused)
├── .env.example               # Environment template
├── requirements.txt
└── README.md
```

## Installation

```bash
# Install main dependencies
pip install -r requirements.txt

# Install OpenAI agent dependencies (for openai mode)
pip install openai-agents duckduckgo-search python-dotenv
```

## Configuration

Copy `.env.example` to `.env` and configure:

```bash
# Mode: local (LangChain + Ollama) or openai (OpenAI Agents SDK)
MODE=local

# Ollama settings (used when MODE=local)
MODEL_NAME=minimax-m2.5
TEMPERATURE=0.7
MAX_TURNS=5

# OpenAI settings (required when MODE=openai)
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

### Unified CLI (Recommended)

Switch between modes by changing `MODE` in `.env`:

```bash
# Local mode (Ollama)
MODE=local python src/run_agent.py

# OpenAI mode
MODE=openai python src/run_agent.py
```

### Interactive Commands

```bash
# Local mode
python src/agent_cli.py

# OpenAI mode (requires API key)
MODE=openai python src/run_agent.py
```

## How It Works

### Local Mode (LangChain + Ollama)
- Uses `langchain_ollama` with local/remote Ollama models
- Search tool: `src/tools.py` (DuckDuckGo)
- Configurable model, temperature, max turns

### OpenAI Mode (OpenAI Agents SDK)
- Uses OpenAI's Agents SDK with GPT models
- Search tool: DuckDuckGo via `openai_agents/search_agent_openai/__init__.py`
- Requires OpenAI API key

## Examples

```bash
# Run in local mode
MODE=local python src/run_agent.py

# Or run in openai mode (requires API key)
MODE=openai python src/run_agent.py
```

Then type your search queries. Type `quit` to exit, `clear` to reset chat history.

## Requirements

- Python 3.11+
- Ollama (for local mode)
- OpenAI API key (for openai mode)