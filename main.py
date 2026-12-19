"""Status update from an agent stuck on day three."""
from pathlib import Path

DAY_THREE = (
    "Day three status: I have named the error message, taught it my "
    "schedule, and we now take our breaks together."
)
BUDGET = 160

def review_status(text):
    if len(text) > BUDGET:
        raise RuntimeError(f"status is {len(text)} chars, budget {BUDGET}")
    if "\n" in text or "\r" in text:
        raise RuntimeError("status update must be a single line")
    if "\t" in text or any(ord(c) < 32 for c in text):
        raise RuntimeError("no tabs or control characters in a status")
    if "error" not in text.lower():
        raise RuntimeError("the error message deserves a mention")
    if not text.startswith("Day three"):
        raise RuntimeError("status must open on day three")
    if "  " in text:
        raise RuntimeError("double spaces betray a tired agent")
    return len(text)

def report():
    count = review_status(DAY_THREE)
    dest = Path("/output/entry.txt") if Path("/output").is_dir() else Path(__file__).parent / "entry.txt"
    dest.write_text(DAY_THREE, encoding="utf-8")
    print(DAY_THREE)
    print(count)

if __name__ == "__main__":
    report()
