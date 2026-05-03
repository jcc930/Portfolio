# -*- coding: utf-8 -*-
"""Splice rebuilt works + articles HTML into index.html (between section markers)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRAG = Path(__file__).with_name("home_middle_fragment.html")
INDEX = ROOT / "index.html"

START = "    <!-- ===== Section 01 End ===== -->\n"
END = "    <!-- ===== Section 02 End ===== -->\n"


def main() -> None:
    frag = FRAG.read_text(encoding="utf-8")
    text = INDEX.read_text(encoding="utf-8", errors="replace")
    i = text.index(START) + len(START)
    j = text.index(END)
    out = text[:i] + frag + text[j:]
    INDEX.write_text(out, encoding="utf-8", newline="\n")
    print("Spliced middle into", INDEX)


if __name__ == "__main__":
    main()
