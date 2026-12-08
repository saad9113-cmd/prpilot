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

30 hand-made snippets: 20 with a planted bug, 10 clean. Model: gemini-3.5-flash-lite.

Run:

```bash
python -m benchmark.make_cases
python -m benchmark.run_benchmark gemini-3.5-flash-lite
```

| Prompt version | Detection | False-alarm share |
|---|---|---|
| Baseline | 90% (18/20) | 0% |
| + hardcoded-secrets rule | 100% (20/20) | 5% |
| + error-handling rule (2 runs) | 95 to 100% | 0 to 10% |

Findings:
- Results vary slightly between runs of the same prompt.
- The confidence filter (0.5, 0.7, 0.9) changed nothing, because the model rated nearly every comment 0.9 or higher.
- One miss in run 2 was a one-line offset (flagged `pass` instead of `except`), not a missed bug.

Limitations: the benchmark is small and synthetic, and the prompt was tuned on the same cases, so scores on real-world code are likely lower. Full notes are in `Results.md`.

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