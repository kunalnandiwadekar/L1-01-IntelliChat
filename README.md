# IntelliChat AI Assistant

## 🌐 Live Demo

[Launch IntelliChat AI](https://kunal-intellichat.streamlit.app/)

### Task ID: L1-01
### LangChain-Based Chatbot

## Overview

IntelliChat is a Python-based conversational AI chatbot built using LangChain and the Groq API. It supports multi-turn conversations, contextual responses and configurable conversation memory.

## Features

- LLM integration using Groq
- LangChain prompt templates and chains
- System prompt configuration
- Multi-turn conversation memory
- Bounded conversation history
- Empty input validation
- Error handling
- Conversation reset
- Environment-based configuration

## Technology Stack

- Python 3.12
- LangChain
- Groq API
- GPT-OSS 20B
- Python-dotenv

## Architecture

User Input → Main Module → Chatbot Module → Prompt Template → LLM → AI Response

The configuration module loads environment variables. The chatbot module manages the language model, prompt template, chain and conversation history. The main module handles user interaction and input validation.

## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env`.
5. Add your Groq API key.
6. Run `python main.py`.

## Design Decisions

- Modular architecture improves readability and maintainability.
- Groq provides hosted LLM inference without requiring powerful local hardware.
- Conversation history is limited to 20 messages to reduce context usage.
- Environment variables protect API credentials from being committed to source control.
- A command-line interface keeps the application lightweight.

## Example Interaction

Illustrative conversation:

User: My name is Kunal. I know Python and SQL.

AI: Nice to meet you, Kunal!

User: What skills do I have?

AI: You have skills in Python and SQL.

## Commands

- `clear`: Reset conversation memory.
- `exit`: Close the application.

## Limitations

- Requires an internet connection and valid Groq API credentials.
- Conversation history is temporary and resets when the application closes.
- Older messages are removed when the memory limit is exceeded.
- AI-generated responses may occasionally contain inaccurate information.

## Future Improvements

- Persistent conversation storage
- Web-based chat interface
- User authentication
- Document-based question answering