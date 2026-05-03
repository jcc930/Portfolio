# -*- coding: utf-8 -*-
"""Patch only <head> + main nav Chinese (no middle splice). Safe UTF-8 out."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"

GOOD_HEAD = """<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>灵点设计作品集 | Skill 市场、UI 与动效</title>
  <meta
    name="description"
    content="灵点设计作品集：设计系统、UI、平面、动效与 Skill 实践，呈现可交付的数字体验。"
  />
  <meta property="og:title" content="灵点设计作品集" />
  <meta
    property="og:description"
    content="设计系统、UI、平面、动效与 Skill 实践，呈现可交付的数字体验。"
  />
  <meta property="og:type" content="website" />
  <meta
    property="og:image"
    content="https://cdn.prod.website-files.com/67ce28cfec624e2b733f8a52/68309ab48369f7ad9b4a40e1_open-graph.jpg"
  />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:site" content="@LingDianDesign" />
  <meta name="twitter:creator" content="@LingDianDesign" />
  <link
    type="text/css"
    href="./css/ant-brand.shared.ce0c0ba6b.min.css"
    rel="stylesheet"
  />
  <link href="./css/styles.css" rel="stylesheet" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;600;700&display=swap"
    rel="stylesheet"
  />
  <link
    href="https://fonts.font.im/css2?family=Noto+Serif+SC:wght@400;500;600;700&display=swap"
    rel="stylesheet"
  />
  <link
    type="image/x-icon"
    href="https://cdn.prod.website-files.com/67ce28cfec624e2b733f8a52/681d52619fec35886a7f1a70_favicon.png"
    rel="shortcut icon"
  />
  <link
    href="https://cdn.prod.website-files.com/67ce28cfec624e2b733f8a52/67d31dd7aa394792257596c5_webclip.png"
    rel="apple-touch-icon"
  />
</head>"""

DESKTOP_NAV = """                <li class="nav_links_item is-desktop">
                  <a class="nav_links_link w-inline-block is-desktop" href="skills.html">
                    <div class="nav_links_text is-desktop">Skill 市场</div>
                  </a>
                </li>
                <li class="nav_links_item is-desktop">
                  <a class="nav_links_link w-inline-block is-desktop" href="motion-design.html">
                    <div class="nav_links_text is-desktop">动效设计</div>
                  </a>
                </li>
                <li class="nav_links_item is-desktop">
                  <a class="nav_links_link w-inline-block is-desktop" href="ui-design.html">
                    <div class="nav_links_text is-desktop">UI 设计</div>
                  </a>
                </li>
                <li class="nav_links_item is-desktop">
                  <a class="nav_links_link w-inline-block is-desktop" href="graphic-design.html">
                    <div class="nav_links_text is-desktop">平面设计</div>
                  </a>
                </li>
                <li class="nav_links_item is-desktop">
                  <a class="nav_links_link w-inline-block is-desktop" href="design-direction.html">
                    <div class="nav_links_text is-desktop">设计方向</div>
                  </a>
                </li>"""

MOBILE_NAV = """                    <li class="nav_links_item is-mobile">
                      <a class="nav_links_link w-inline-block is-mobile" href="skills.html">
                        <div class="nav_links_text is-mobile">Skill 市场</div>
                      </a>
                    </li>
                    <li class="nav_links_item is-mobile">
                      <a class="nav_links_link w-inline-block is-mobile" href="motion-design.html">
                        <div class="nav_links_text is-mobile">动效设计</div>
                      </a>
                    </li>
                    <li class="nav_links_item is-mobile">
                      <a class="nav_links_link w-inline-block is-mobile" href="ui-design.html">
                        <div class="nav_links_text is-mobile">UI 设计</div>
                      </a>
                    </li>
                    <li class="nav_links_item is-mobile">
                      <a class="nav_links_link w-inline-block is-mobile" href="graphic-design.html">
                        <div class="nav_links_text is-mobile">平面设计</div>
                      </a>
                    </li>
                    <li class="nav_links_item is-mobile">
                      <a class="nav_links_link w-inline-block is-mobile" href="design-direction.html">
                        <div class="nav_links_text is-mobile">设计方向</div>
                      </a>
                    </li>"""


def main() -> None:
    raw = INDEX.read_bytes()
    t = raw.decode("utf-8", errors="replace")
    t = re.sub(r"<head>[\s\S]*?</head>", GOOD_HEAD, t, count=1)
    t = re.sub(
        r'(<div class="nav_skip_text">\s*).*?(\s*</div>\s*</a>\s*<a\s+class="nav_skip_wrap[^"]*"\s+href="#footer")',
        r"\1跳转到主要内容\2",
        t,
        count=1,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'(href="#footer"[\s\S]*?<div class="nav_skip_text">\s*).*?(\s*</div>\s*</a>\s*<div\s+class="nav_wrap w-variant[^\n]*is-desktop")',
        r"\1跳转到页脚\2",
        t,
        count=1,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'aria-label="[^"]*"\s+data-cta="Navigation"\s+data-cta-copy="[^"]*"\s+data-cta-position="Nav logo"',
        'aria-label="首页"\n            data-cta="Navigation"\n            data-cta-copy="返回首页"\n            data-cta-position="Nav logo"',
        t,
        count=1,
    )
    t = re.sub(
        r"(<ul\s+class=\"nav_links_wrap w-list-unstyled is-desktop\"[\s\S]*?role=\"list\"\s*>\s*).*?(\s*</ul>\s*</div>\s*\n\s*<ul class=\"nav_actions_wrap w-list-unstyled is-desktop\")",
        r"\1" + DESKTOP_NAV + r"\2",
        t,
        count=1,
        flags=re.DOTALL,
    )
    t = re.sub(
        r'(<ul\s+class="nav_links_wrap w-list-unstyled is-mobile"[\s\S]*?role="list"\s*>\s*).*?(\s*</ul>\s*</div>\s*\n\s*<ul class="nav_actions_wrap w-list-unstyled is-mobile")',
        r"\1" + MOBILE_NAV + r"\2",
        t,
        count=1,
        flags=re.DOTALL,
    )
    t = re.sub(
        r"(<a\s+class=\"nav_logo_wrap w-inline-block\"[^>]*href=\"index\.html\"\s+)(aria-label=\"[^\"]*\")(\s+data-wf-native-id-path=\"81ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5:e2c17c3f-8126-a340-9823-175b0c6a33f5\")",
        r'\1aria-label="首页"\3',
        t,
        count=1,
    )
    INDEX.write_text(t, encoding="utf-8", newline="\n")
    print("patch_head_nav: OK")


if __name__ == "__main__":
    main()
