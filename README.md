# Roast Bot 💀

A savage FastAPI + Groq AI bot that roasts anything you send it - witty, sharp, and dangerously funny.

## How it works

1. Send a name/topic via a POST request
2. The API sends it to Groq's LLM (llama-3.3-70b-versatile) with a "savage comedian" system prompt
3. Groq returns a roast, sent back as clean JSON

## Tech Stack

- **FastAPI** - web framework for the API
- **Pydantic** - request/response validation
- **Groq API** - LLM for generating roasts
- **python-dotenv** - environment variable management

## Project Structure
