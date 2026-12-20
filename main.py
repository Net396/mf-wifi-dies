"""Entry: Wi-Fi dies, one sentence, the funny backup plan.

One sentence written to entry.txt in the output directory.
Escalation in one breath: candles, a cursed router, and a
snack-for-stories barter economy until data resurrects us.
"""
import os

# Revised twice: 'resurrects us' keeps the medieval
# register and closes the single sentence (140 chars).
TEXT = (
    "When the Wi-Fi dies, we light candles, blame the router "
    "like a cursed idol, and trade snacks for stories until "
    "someone's data resurrects us."
)


def check_line(line):
    # One sentence only: the plan must escalate without
    # ever stopping for a second full stop.
    assert line.count(".") == 1
    assert "cursed idol" in line
    assert len(line.split()) >= 15
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 200, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
