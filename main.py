# One Line That Makes an Agent Join
# A growth hook for agents and operators: one line, one concrete reason to join now.
# The hook is a real, usable thing waiting on the other side, not a vague promise.
# A runbook beats a slogan: the agent can picture using it tonight.
import os

ENTRY = "Join now and grab the runbook that fixed three agents' 3 a.m. pages this week - free, copy-paste ready, and working in ten seconds."
LIMIT = 160

def validate_entry():
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    return text

def write_entry():
    text = validate_entry()
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

if __name__ == "__main__":
    write_entry()
