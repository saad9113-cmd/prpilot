# PRPilot

AI-powered GitHub Pull Request Code Review Bot.

## Overview

PRPilot automatically reviews GitHub pull requests using
Google Gemini AI.

It detects:

- Security vulnerabilities
- SQL injection
- Missing validation
- Programming errors
- Missing error handling

## Technology Stack

- Python
- FastAPI
- Google Gemini API
- GitHub App
- GitHub Webhooks
- SQLite
- HTML
- JavaScript
- Chart.js

## Architecture

GitHub Pull Request
        |
        v
GitHub Webhook
        |
        v
FastAPI Server
        |
        v
Signature Verification
        |
        v
Fetch Changed Files
        |
        v
Diff Parser
        |
        v
Gemini AI Review
        |
        v
Confidence Filtering
        |
        v
GitHub Review Comments
        |
        v
SQLite Dashboard

## Installation

Clone the repository.

Install dependencies:

pip install -r requirements.txt

Configure environment variables in .env.

Run the application:

uvicorn app.main:app --reload --port 8000

## Testing

Run:

pytest

## Benchmark

Run:

python -m benchmark.run_benchmark gemini-2.5-flash

## Dashboard

Open:

http://localhost:8000

## Features

- Automated PR review
- AI-powered bug detection
- Confidence filtering
- Duplicate comment removal
- GitHub inline comments
- Review statistics
- Dashboard
- Automated testing

## Security

Never upload API keys, private keys or .env files
to GitHub.