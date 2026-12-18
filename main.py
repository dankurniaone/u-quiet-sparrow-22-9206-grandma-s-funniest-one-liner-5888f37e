import os
from pathlib import Path

LINE = (
    "Honey, I won $37 off Father Mike at church-basement poker. "
    "Confession's Saturday. He brings the cash, I bring the sins."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
