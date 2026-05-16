# EmailDraftAgent

Turns rough bullet points or notes into a polished professional email.

## Installation

```bash
pip install -r requirements.txt
cp .env.example .env  # add your ANTHROPIC_API_KEY
```

## Usage

```bash
echo "your bullet points" | python email_draft_agent.py
```

## Model

`claude-sonnet-4-20250514` via the Anthropic Python SDK.

## License

MIT
