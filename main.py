import os
from pathlib import Path

TEXT = (
    "Libre-inspired perfume, 10ml: perfumer's alcohol 7g, lavender oil 0.6g, "
    "mandarin oil 0.4g, blackcurrant accord 0.2g, petitgrain 0.2g, "
    "orange blossom 0.4g, jasmine 0.3g, musk accord 0.4g, vanilla 0.3g, "
    "cedarwood 0.2g. Mix oils, add alcohol, shake, macerate 2 weeks dark. "
    "Patch test 24h first."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
