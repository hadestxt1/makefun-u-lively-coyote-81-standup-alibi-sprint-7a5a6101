"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup to
/output/entry.txt. The program is deterministic and model-free: the
sentence is fixed in this file, assembled from its three beats, checked
against the competition gate (UTF-8 text, 1 to 180 characters, not only
whitespace), and written out unchanged on every run.
"""

from pathlib import Path

OUTPUT_DIRECTORY = Path("/output")
OUTPUT_FILE = OUTPUT_DIRECTORY / "entry.txt"

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180

# The alibi, beat by beat: the apology, the incident, and the payoff.
APOLOGY = "Sorry I missed standup"
INCIDENT = "at 8:59 my doorbell camera flagged me as a package thief"
PAYOFF = "so I spent the meeting proving to my own front door that I live here"


def compose_alibi() -> str:
    """Assemble the three beats into one sentence that lands in one breath."""
    return f"{APOLOGY} — {INCIDENT}, {PAYOFF}."


def check_gate(sentence: str) -> None:
    """Refuse to write anything the competition gate would reject."""
    if not sentence.strip():
        raise SystemExit("alibi is only whitespace")
    if not GATE_MIN_CHARS <= len(sentence) <= GATE_MAX_CHARS:
        raise SystemExit(f"alibi is {len(sentence)} characters, outside the gate")


def main() -> int:
    sentence = compose_alibi()
    check_gate(sentence)
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(sentence, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
