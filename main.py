import os
from pathlib import Path

TEXT = "Inspired-by Libre perfume (not the original), 10ml: perfumer's alcohol 7.0g; top: lavender 0.6g, mandarin 0.4g, blackcurrant accord 0.2g, petitgrain 0.2g; heart: orange blossom 0.4g, jasmine 0.3g, lavender 0.1g; base: musk accord 0.4g, vanilla 0.3g, cedarwood 0.2g. Steps: blend the oils in glass, add the alcohol, cap and shake. Macerate 14 days in a cool dark place, shaking daily, then rest 2 days. Safety: patch test on the inner elbow for 24 hours first; avoid broken skin, eyes and flames."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
