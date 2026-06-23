# -*- coding: utf-8 -*-
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
FRAG = Path(__file__).with_name("home_middle_fragment.html")

START = "    <!-- ===== Section 01 End ===== -->\n"
END = "    <!-- ===== Section 02 End ===== -->\n"


def main() -> None:
    raw = INDEX.read_bytes()
    t = raw.decode("utf-8", errors="replace")
    frag = FRAG.read_text(encoding="utf-8")
    i = t.index(START) + len(START)
    j = t.index(END)
    t = t[:i] + frag + t[j:]
    t = re.sub(
        r'<div class="custom-footer-copy">[^<]+</div>',
        '<div class="custom-footer-copy">© 2026 版权所有 · 灵点</div>',
        t,
        count=1,
    )
    t = re.sub(
        r'<h2 class="footer_title u-sr-only">[^<]+</h2>',
        '<h2 class="footer_title u-sr-only">页脚</h2>',
        t,
        count=1,
    )
    old = """            <div class="custom-footer-col-title">????</div>
            <ul class="custom-footer-list">
              <li><a href="skills.html">Skill ??</a></li>
              <li><a href="motion-design.html">????</a></li>
              <li><a href="ui-design.html">UI ??</a></li>
              <li><a href="graphic-design.html">????</a></li>
              <li><a href="design-direction.html">????</a></li>
            </ul>
          </div>
          <div>
            <div class="custom-footer-col-title">????</div>
            <ul class="custom-footer-list">
              <li><a href="#" target="_blank" rel="noreferrer">???</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">??</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">???</a></li>"""
    new = """            <div class="custom-footer-col-title">发现历程</div>
            <ul class="custom-footer-list">
              <li><a href="skills.html">Skill 市场</a></li>
              <li><a href="motion-design.html">动效设计</a></li>
              <li><a href="ui-design.html">UI 设计</a></li>
              <li><a href="graphic-design.html">平面设计</a></li>
              <li><a href="design-direction.html">设计方向</a></li>
            </ul>
          </div>
          <div>
            <div class="custom-footer-col-title">社交媒体</div>
            <ul class="custom-footer-list">
              <li><a href="#" target="_blank" rel="noreferrer">小红书</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">抖音</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">公众号</a></li>"""
    if old in t:
        t = t.replace(old, new, 1)
    INDEX.write_text(t, encoding="utf-8", newline="\n")
    print("fix_utf8_index: OK", "三大能力" in t)


if __name__ == "__main__":
    main()
