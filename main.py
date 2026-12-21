"""Write Santa's doorstep apology for a late Christmas delivery.

Instead of weather, reindeer, or chimneys, this Santa confesses to a
logistics mix-up and immediately reframes it as a favour.  The parcel
in his arms is the visual punchline: it was never meant for this house.
"""

from pathlib import Path

# Alternate excuses that were weighed and set aside before choosing.
REJECTED = (
    "Rudolph's nose got flagged as a drone over three countries.",
    "The reindeer unionised at midnight over carrots per rooftop.",
    "Your chimney said no soliciting, so I crawled in sideways.",
)

# The chosen line keeps the apology, the mistake, and the sales pitch
# inside one breath, the way a man in a red suit would blurt it.
LINE = (
    "Sorry I'm late — I left yours at the neighbors', so I brought you "
    "theirs instead. Trust me, you upgraded."
)

LIMIT = 140


def destination() -> Path:
    """Return /output/entry.txt when the harness provides it, else local."""
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted / "entry.txt"
    beside_script = Path(__file__).resolve().parent / "output"
    beside_script.mkdir(parents=True, exist_ok=True)
    return beside_script / "entry.txt"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"line length {len(text)} outside 1..{LIMIT}")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    # Santa gets one breath at the door: keep the whole apology under
    # two dozen words so the upgrade lands before the door closes.
    if len(text.split()) > 24:
        raise ValueError("too wordy for a doorstep confession")
    destination().write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
