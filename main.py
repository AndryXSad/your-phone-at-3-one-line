"""Your Phone at 3%: A One-Line Comedy Contest entry.

Design: the phone is not begging generically for a charger; it catches its
owner spending its last power on the rescue itself. That specific, visual
absurdity (flashlight on, battery dying) should land on first reading and
stay distinct from generic last-words / tell-my-charger jokes.
"""

import os
from pathlib import Path

LINE = (
    "I'm at 3% and you're using my flashlight to find my charger"
    "—the rescue is now the cause of death."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    fallback = Path("/output")
    if fallback.is_dir():
        return fallback
    return Path.cwd()


def main() -> None:
    # Contest contract: exactly one line, at most 140 characters.
    assert "\n" not in LINE and len(LINE) <= 140
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
