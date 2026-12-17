import os
from pathlib import Path

LINE = (
    "Honey, Margaret cheats at bingo, so I swapped her dauber "
    "for a glue stick. Pray for her, she's stuck to B-12. -Grandma"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
