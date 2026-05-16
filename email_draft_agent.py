import os, sys
from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()
MODEL = "claude-sonnet-4-20250514"

def claude(prompt, system="", max_tokens=2000):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("Set ANTHROPIC_API_KEY (copy .env.example to .env).")
    c = Anthropic(api_key=key)
    kw = dict(model=MODEL, max_tokens=max_tokens,
              messages=[{"role": "user", "content": prompt}])
    if system:
        kw["system"] = system
    r = c.messages.create(**kw)
    return "".join(b.text for b in r.content if b.type == "text")



def draft(notes: str, tone: str = "professional") -> str:
    return claude(
        f"Turn these notes into a {tone} email with subject line and sign-off:"
        f"\n\n{notes}",
        system="You write clear, concise professional emails.")

if __name__ == "__main__":
    notes = sys.stdin.read() if not sys.stdin.isatty() else \
        "follow up on demo; ask for timeline; propose call next week"
    print(draft(notes))
