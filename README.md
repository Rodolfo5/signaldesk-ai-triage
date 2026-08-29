# SignalDesk AI Triage

SignalDesk turns an unstructured support message into a priority, recommended route, concise summary, and human-readable decision trace. The demo favors transparent deterministic scoring so every outcome can be tested and audited; the same API boundary can later accept an LLM-backed classifier.

## Why it exists

Support teams need speed, but opaque automation can hide why a message was escalated. SignalDesk keeps a person in control by exposing the signals behind each recommendation.

## Stack

- Python and FastAPI
- Typed request validation with Pydantic
- Responsive vanilla JavaScript interface
- Pytest coverage for routing and validation

## Run locally

```bash
python -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`. API documentation is available at `/docs`.

## Verify

```bash
pytest
```

## Portfolio note

This repository was created from scratch as a public demonstration. All messages, routes, and business rules are synthetic. It contains no client source code, production data, private prompts, or proprietary process details.
