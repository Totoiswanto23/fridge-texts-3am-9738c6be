"""Write the fridge's 3am text message to entry.txt."""

import os
from pathlib import Path

# Draft candidates considered:
# - "3am again. you stared at the cheese, sighed, and left. I keep the
#   light on for you. literally. please commit to a snack."
# - "we need to talk. you keep visiting at 3am, looking, leaving. the
#   pickles have started a support group. also, eat the spinach."
# Chosen: the repeated open-and-choose-nothing ritual is the most
# relatable midnight kitchen behaviour, and the rice carries the
# slightly needy, observant voice.
ENTRY = (
    "hi, it's me. you've opened me four times tonight and picked "
    "nothing. the leftover rice is taking it personally. "
    "please commit to a snack."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target.name} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
