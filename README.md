# Local LLM Deployment with Ollama

A lightweight backend service that runs a locally hosted LLM through Ollama and exposes simple inference APIs for testing and backend integration.

## What it does

- Runs an open model locally using Ollama
- Exposes `/generate` and `/chat` endpoints via FastAPI
- Supports local inference without relying on external LLM APIs
- Useful for prototyping private AI workflows and backend pipelines

## Stack

- Ollama
- FastAPI
- Python
- Uvicorn

## Run locally

1. Install Ollama
2. Pull a model:

```bash
ollama pull gemma3
