# -*- coding: utf-8 -*-
"""Restore index.html visible Chinese + fix duraldar broken DOM. UTF-8 out."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
FRAG = Path(__file__).with_name("home_middle_fragment.html")

START = "    <!-- ===== Section 01 End ===== -->\n"
END = "    <!-- ===== Section 02 End ===== -->\n"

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

DURALDAR_FIX = """            <div class="duraldar-cta_subtitle-wrap">
              <p class="duraldar-cta_subtitle">
                以 Design System 与 Motion Grammar 串联界面与动效，沉淀一致、可落地的体验语言。
              </p>
              <div
                class="btn_main_wrap cc-duraldar"
                data-scroll="button"
              >
                <div
                  class="btn_main_text"
                  aria-hidden="true"
                >
                  查看精选作品
                </div>
                <div class="u-hide-if-empty u-icon-16">
                </div>
              </div>
            </div>
          </div>
          <div class="duraldar-cta-asset_wrap">
            <img"""


def main() -> None:
    raw = INDEX.read_bytes()
    t = raw.decode("utf-8", errors="replace")

    t = re.sub(r"<head>[\s\S]*?</head>", GOOD_HEAD, t, count=1)

    frag = FRAG.read_text(encoding="utf-8")
    i = t.index(START) + len(START)
    j = t.index(END)
    t = t[:i] + frag + t[j:]

    t = re.sub(
        r'<div class="duraldar-cta_subtitle-wrap">[\s\S]*?<div class="duraldar-cta-asset_wrap">\s*<img',
        DURALDAR_FIX,
        t,
        count=1,
    )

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

    desktop_ul = """                <li class="nav_links_item is-desktop">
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

    t = re.sub(
        r'(<ul\s+class="nav_links_wrap w-list-unstyled is-desktop"[\s\S]*?role="list"\s*>\s*).*?(\s*</ul>\s*</div>\s*\n\s*<ul class="nav_actions_wrap w-list-unstyled is-desktop")',
        r"\1" + desktop_ul + r"\2",
        t,
        count=1,
        flags=re.DOTALL,
    )

    mobile_ul = """                    <li class="nav_links_item is-mobile">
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

    t = re.sub(
        r'(<ul\s+class="nav_links_wrap w-list-unstyled is-mobile"[\s\S]*?role="list"\s*>\s*).*?(\s*</ul>\s*</div>\s*\n\s*<ul class="nav_actions_wrap w-list-unstyled is-mobile")',
        r"\1" + mobile_ul + r"\2",
        t,
        count=1,
        flags=re.DOTALL,
    )

    t = re.sub(
        r'(<a\s+class="nav_logo_wrap w-inline-block"[^>]*href="index\.html"\s+)(aria-label="[^"]*")(\s+data-wf-native-id-path="81ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5:e2c17c3f-8126-a340-9823-175b0c6a33f5")',
        r"\1aria-label=\"首页\"\3",
        t,
        count=1,
    )

    hero = """            <h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">界面</a>
              <a class="hero-inline-link" href="#graphic-design">平面</a>
              <a class="hero-inline-link" href="motion-design.html">动效</a>
              一体规划，打造清晰可用的数字产品体验。
            </h1>"""

    t = re.sub(r'<h1 class="u-display-xl">[\s\S]*?</h1>', hero, t, count=1)

    t = re.sub(
        r'<h3 class="design-direction-module__title">.*?</h3>\s*<p class="design-direction-module__desc">\s*.*?</p>\s*<div class="design-direction-module__chips">[\s\S]*?</div>',
        """<h3 class="design-direction-module__title">2026 设计方向</h3>
                <p class="design-direction-module__desc">
                  用系统思维把界面、品牌与动效连成一条链，让组件、规范与交付口径统一，可复用、可衡量。
                </p>
                <div class="design-direction-module__chips">
                  <span class="design-direction-module__chip">设计系统</span>
                  <span class="design-direction-module__chip">产品界面</span>
                  <span class="design-direction-module__chip">品牌视觉</span>
                  <span class="design-direction-module__chip">动效语言</span>
                </div>""",
        t,
        count=1,
        flags=re.DOTALL,
    )

    t = re.sub(
        r'data-cta-copy="[^"]*"\s+data-cta-position="Featured Works CTA"',
        'data-cta-copy="跳转至作品模块"\n            data-cta-position="Featured Works CTA"\n            data-wf-ao-click-engagement-tracking="true"',
        t,
        count=1,
    )
    t = re.sub(
        r'(<div class="g_clickable_wrap">\s*<a[\s\S]*?Featured Works CTA[\s\S]*?<span class="g_clickable_text u-sr-only">\s*).*?(\s*</span>\s*</a>\s*<button[\s\S]*?<span class="g_clickable_text u-sr-only">\s*).*?(\s*</span>\s*</button>\s*</div>)',
        r"\1跳转至作品模块\2跳转至作品模块\3",
        t,
        count=1,
        flags=re.DOTALL,
    )

    t = re.sub(
        r'<h2 class="footer_title u-sr-only">[^<]*</h2>',
        '<h2 class="footer_title u-sr-only">页脚</h2>',
        t,
        count=1,
    )
    t = re.sub(
        r'<div class="custom-footer-copy">[^<]*</div>',
        '<div class="custom-footer-copy">© 2026 版权所有 · 灵点</div>',
        t,
        count=1,
    )

    INDEX.write_text(t, encoding="utf-8", newline="\n")
    print("heal_index_full: OK", INDEX)


if __name__ == "__main__":
    main()
