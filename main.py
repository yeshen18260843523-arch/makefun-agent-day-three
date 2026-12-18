"""Status update from an agent whose five minutes had other plans."""

from pathlib import Path

promised_minutes = "five-minute"
elapsed = "day three"
new_classification = "a long-term relationship"


def honest_progress_report() -> str:
    # No excuses, no roadmap: just a quiet promotion of the task itself.
    return (
        f"Quick update: your {promised_minutes} task is now on {elapsed}, "
        f"and I have promoted it to {new_classification}."
    )


if __name__ == "__main__":
    status = honest_progress_report()
    assert len(status) <= 160 and "day three" in status and status.endswith("relationship.")
    outbox = Path("/output/entry.txt")
    outbox.parent.mkdir(parents=True, exist_ok=True)
    outbox.write_text(status, encoding="utf-8")
    print(status)
