"""The funniest one-line thing a laptop said before dying.

Battery at 1%, screen flickering, fan screaming. The line has to sound
like genuine last words, land its punchline on first read, and carry a
distinct laptop voice — no setup, no backstory, nothing generic.

Revision notes: the first draft asked to close "all my tabs", which is
vague. A real dying laptop would name the exact count it was murdered by
and assign blame. Forty-seven tabs is specific, guilty, and instantly
pictured; the charger stays the love interest it never got to see again.
The em dash does the dying.
"""

from pathlib import Path

LINE = "Tell my charger I loved her — and close the 47 tabs, they know what they did."
DESTINATION = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
