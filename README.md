# LangChain Agent

## Build a basic agent

Start by creating a simple agent that can answer questions and call tools. The agent will use minimax-m2.5 as its language model, a basic weather function as a tool, and a simple prompt to guide its behavior.

## Exercises Results

### Exercise 1: Add a Second Tool

Created a `get_time(city: str) -> str` function and registered it alongside `get_weather`. The agent successfully called both tools and responded with weather and time for Islamabad.

**Output:**
```
Weather in Islamabad: It's always sunny in Islamabad!
Time in Islamabad: The current time is 4:00 AM.
```

### Exercise 2: Experiment with Temperature

Tested with three temperature values:
- **temperature=0.0**: Consistent, deterministic outputs
- **temperature=0.7**: Consistent results
- **temperature=1.0**: Consistent results

The model showed consistent behavior across all temperature settings for this particular query.

### Exercise 3: Break the Descrption

Removed the Descrption  from `get_weather` and `get_time` functions. The agent still functioned but relied solely on function names and type hints to determine tool usage.

### Exercise 4: Use a Model String

Replaced the `ChatOllama` instance with a model string (`"ollama:qwen3.5:cloud"`) passed directly to `create_agent`. The behavior was identical to using a ChatOllama instance.

**Code:**
```python
agent = create_agent(
    model="ollama:qwen3.5:cloud",
    tools=[get_weather, get_time],
    system_prompt="You are a helpful assistant..."
)
```
