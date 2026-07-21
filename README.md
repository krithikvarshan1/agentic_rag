# Agentic RAG

An Agentic RAG (Retrieval-Augmented Generation) system built with [Haystack](https://haystack.deepset.ai/) — designed for learning AI agents from scratch.

## Setup

```bash
# 1. Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate       # Windows
# source .venv/bin/activate  # macOS/Linux

# 2. Install the package in editable mode (with dev dependencies)
pip install -e ".[dev]"

# 3. Configure environment variables
copy .env.example .env
# Edit .env with your actual API keys

# 4. Run tests to verify setup
pytest
```

## Project Structure

```
src/agentic_rag/
├── config.py           # Centralized settings (reads from .env)
├── document_store/     # Document storage abstraction
├── pipelines/          # Haystack indexing & query pipelines
├── agent/              # Agentic layer (tools + orchestration)
└── prompts/            # Jinja2 prompt templates
```

## Architecture

```
User Query → Agent → Tool Selection → Pipeline Execution → Response
                ↕                           ↕
           LLM Reasoning            Document Store
```
