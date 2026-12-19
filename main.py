import os
from pathlib import Path

SCENT = """Vanilla Coffee Simmer Pot
Put 500 ml water, 30 g ground coffee, 10 ml vanilla extract, 1 cinnamon stick, 3 cloves and 1 wide strip of orange peel in a small saucepan.
Bring it just to a simmer, then turn the heat to its lowest setting for 20 minutes. Top up with hot water whenever the level drops, and never leave the pan unattended; keep its lid within reach.
The room fills with warm vanilla first, then dark coffee, with cinnamon and orange glowing at the edges — like standing beside a café counter on a cold morning.
Switch off the heat, let it cool, and strain it away. This is a room scent only: do not put it on skin, and keep the pan away from children and pets."""


def main() -> None:
    assert len(SCENT) <= 800, len(SCENT)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SCENT + "\n", encoding="utf-8")
    print(SCENT)


if __name__ == "__main__":
    main()
