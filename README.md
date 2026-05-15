# Research Agent

A lightweight, intelligent conversational agent that can search the web and summarize findings to answer your questions. Built using Python, OpenAI's tool-calling APIs (via OpenRouter), and DuckDuckGo search.

## Features

- **Interactive Chat Interface:** Talk to the agent directly from your terminal.
- **Web Search Integration:** Automatically searches the web for answers to complex or real-time queries.
- **LLM Agnostic:** Uses OpenRouter to easily switch between free or premium models.
- **DuckDuckGo Search:** Fully free and unauthenticated web searching.

## Prerequisites

- Python >= 3.13
- An OpenRouter API key

## Installation

1. **Clone the repository and enter the directory:**
   ```bash
   git clone <repository_url>
   cd research-agent
   ```

2. **Install dependencies:**
   This project uses `uv` for dependency management.
   ```bash
   uv sync
   ```
   *Note: Ensure you add `duckduckgo-search` to the environment if it hasn't been added yet:*
   ```bash
   uv add duckduckgo-search
   ```

3. **Set up Environment Variables:**
   Create a `.env` file in the root directory and add your OpenRouter API key:
   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

Run the agent via the main script:
```bash
python main.py
```

### Example Interaction

```text
Welcome to the Research Agent! Type 'exit' or 'quit' to stop.

You: What are the latest updates on Python 3.13?

[Agent is using tool: search_web...]

Agent: Based on recent search results, Python 3.13 introduces several new features including an improved interactive interpreter (REPL), experimental support for a free-threaded build (disabling the GIL), and a new experimental Just-in-Time (JIT) compiler...
```

## Project Structure

- `main.py`: The entry point and main interactive chat loop managing API interactions.
- `functions/search_web.py`: Contains the `search_web` function leveraging the `duckduckgo-search` library.
- `.env`: Environment variables (not tracked by git).

## License

MIT License.
