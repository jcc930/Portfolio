# -*- coding: utf-8 -*-
"""One-shot home page copy fixes for index.html → clean UTF-8."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"


def main() -> None:
    raw = INDEX.read_bytes()
    s = raw.decode("utf-8", errors="replace")

    s = re.sub(
        r"  <title>.*?</title>",
        "  <title>灵点设计作品集 | Skill 市场、UI 与动效</title>",
        s,
        count=1,
        flags=re.DOTALL,
    )
    s = re.sub(
        r"  <meta\s+name=\"description\"[\s\S]*?/>",
        """  <meta
    name="description"
    content="灵点设计作品集：设计系统、UI、平面、动效与 Skill 实践，呈现可交付的数字体验。"
  />""",
        s,
        count=1,
    )
    s = re.sub(
        r'  <meta property="og:title" content="[^"]*" />',
        '  <meta property="og:title" content="灵点设计作品集" />',
        s,
        count=1,
    )
    s = re.sub(
        r"  <meta\s+property=\"og:description\"[\s\S]*?/>",
        """  <meta
    property="og:description"
    content="设计系统、UI、平面、动效与 Skill 实践，呈现可交付的数字体验。"
  />""",
        s,
        count=1,
    )

    s = re.sub(
        r'(<div class="g_heading w-richtext u-display-s u-mb-6">\s*<h2>\s*).*?(\s*</h2>)',
        r"\1三大能力板块\2",
        s,
        count=1,
        flags=re.DOTALL,
    )

    col1_intro = '''                <div style="max-width: 35ch;">
                  <h3 class="u-display-s u-mb-4">
                    UI 体验系统化
                  </h3>
                  <p class="u-paragraph-s u-mb-4">
                    从组件库到关键流程，面向中后台与控制台场景，把可用性、一致性与交付口径做实。
                  </p>'''
    s = re.sub(
        r"<div style=\"max-width: 35ch;\">\s*<h3 class=\"u-display-s u-mb-4\">\s*UI .+?</h3>\s*<p class=\"u-paragraph-s u-mb-4\">\s*.+?</p>",
        col1_intro,
        s,
        count=1,
        flags=re.DOTALL,
    )

    ui_list = """                    <li class=\"package_banner_list_item u-paragraph-xs u-font-display-sans\">
                      <div class=\"u-font-mono u-text-transform-uppercase\">
                        阶段
                      </div>
                      <div>
                        2026.06                      </div>
                    </li>
                    <li class=\"package_banner_list_item u-paragraph-xs u-font-display-sans\">
                      <div class=\"u-font-mono u-text-transform-uppercase\">
                        范围
                      </div>
                      <div>
                        中后台产品
                      </div>
                    </li>"""
    s = re.sub(
        r"(<div style=\"max-width: 35ch;\">[\s\S]*?<ul\s+class=\"package_banner_list u-mb-6 w-list-unstyled\"[\s\S]*?role=\"list\"[\s\S]*?>)\s*<li class=\"package_banner_list_item[^>]+>[\s\S]*?2026\.06[\s\S]*?</li>\s*<li class=\"package_banner_list_item[^>]+>[\s\S]*?</li>(\s*</ul>\s*<div\s+class=\"btn_main_wrap\"[\s\S]*?data-wf-native-id-path=\"6a05e998)",
        r"\1" + ui_list + r"\2",
        s,
        count=1,
        flags=re.DOTALL,
    )

    def fix_opus(m: re.Match[str]) -> str:
        b = m.group(0)
        b = b.replace('data-cta-copy="????"', 'data-cta-copy="查看 UI 案例"')
        b = re.sub(
            r'<span class="g_clickable_text u-sr-only">\s*.+?\s*</span>',
            '<span class="g_clickable_text u-sr-only">\n                          查看 UI 案例\n                        </span>',
            b,
        )
        b = re.sub(
            r'(<div\s+class="btn_main_text"[^>]*>\s*).+?(\s*</div>)',
            r"\1查看 UI 案例\2",
            b,
            count=1,
        )
        return b

    s = re.sub(
        r'data-cta-position="Opus 4\.7 banner"[\s\S]*?(?=data-cta-position="No ads banner")',
        fix_opus,
        s,
        count=1,
    )

    col2_intro = """                <div style=\"max-width: 35ch\">
                  <h3 class=\"u-display-s u-mb-4\">
                    品牌与主视觉
                  </h3>
                  <p class=\"u-paragraph-s\">
                    KV、线上线下物料与模板化延展，让识别度与可读性在多渠道里保持同一套规则。
                  </p>
                </div>"""
    s = re.sub(
        r'<div style="max-width: 35ch">\s*<h3 class="u-display-s u-mb-4">\s*.+?</h3>\s*<p class="u-paragraph-s">\s*.+?</p>\s*</div>\s*<div\s+class="g_section_space w-variant-f1d60206-ffb1-00d2-d5a6-33c49b9a54ab"[\s\S]*?></div>\s*<div>\s*<ul\s+class="package_banner_list u-mb-6 w-list-unstyled"[\s\S]*?2026\.08',
        "<div style=\"max-width: 35ch\">\n                  <h3 class=\"u-display-s u-mb-4\">\n                    品牌与主视觉\n                  </h3>\n                  <p class=\"u-paragraph-s\">\n                    KV、线上线下物料与模板化延展，让识别度与可读性在多渠道里保持同一套规则。\n                  </p>\n                </div>\n                <div\n                  class=\"g_section_space w-variant-f1d60206-ffb1-00d2-d5a6-33c49b9a54ab\"\n                  data-wf--global-section-space--section-space=\"medium\"\n                >\n                </div>\n                <div>\n                  <ul\n                    class=\"package_banner_list u-mb-6 w-list-unstyled\"\n                    role=\"list\"\n                  >\n                    <li class=\"package_banner_list_item u-paragraph-xs u-font-display-sans\">\n                      <div class=\"u-font-mono u-text-transform-uppercase\">\n                        阶段\n                      </div>\n                      <div>\n                        2026.08",
        s,
        count=1,
        flags=re.DOTALL,
    )

    # Second row labels for graphic column (after 2026.08 first li)
    s = re.sub(
        r"(<div>\s*2026\.08\s*</div>\s*</li>\s*<li class=\"package_banner_list_item[^>]+>\s*<div class=\"u-font-mono[^>]+>\s*).+?(\s*</div>\s*<div>\s*).+?(\s*</div>\s*</li>\s*</ul>\s*<div\s+class=\"btn_main_wrap\"[\s\S]*?data-cta-position=\"No ads banner\")",
        r"\1上线窗口\2品牌传播\3",
        s,
        count=1,
        flags=re.DOTALL,
    )

    def fix_graphic(m: re.Match[str]) -> str:
        b = m.group(0)
        b = b.replace('data-cta-copy="????"', 'data-cta-copy="查看平面案例"')
        b = re.sub(
            r'<span class="g_clickable_text u-sr-only">\s*.+?\s*</span>',
            '<span class="g_clickable_text u-sr-only">\n                          查看平面案例\n                        </span>',
            b,
        )
        b = re.sub(
            r'(<div\s+class="btn_main_text"[^>]*>\s*).+?(\s*</div>)',
            r"\1查看平面案例\2",
            b,
            count=1,
        )
        return b

    s = re.sub(
        r'data-cta-position="No ads banner"[\s\S]*?(?=href="motion-design\.html")',
        fix_graphic,
        s,
        count=1,
    )

    col3_intro = """                <div style=\"max-width: 35ch\">
                  <h3 class=\"u-display-s u-mb-4\">
                    动效与叙事
                  </h3>
                  <p class=\"u-paragraph-s\">
                    用节奏、转场与图形运动讲清楚信息层次，把品牌气质钉在关键帧与微交互上。
                    <br />
                  </p>
                </div>"""
    s = re.sub(
        r'<div style="max-width: 35ch">\s*<h3 class="u-display-s u-mb-4">\s*.+?</h3>\s*<p class="u-paragraph-s">\s*.+?<br />\s*</p>\s*</div>',
        col3_intro,
        s,
        count=1,
        flags=re.DOTALL,
    )

    motion_list = """                    <li class=\"package_banner_list_item u-paragraph-xs u-font-display-sans\">
                      <div class=\"u-font-mono u-text-transform-uppercase\">
                        阶段
                      </div>
                      <div>
                        2026.10                      </div>
                    </li>
                    <li class=\"package_banner_list_item u-paragraph-xs u-font-display-sans\">
                      <div class=\"u-font-mono u-text-transform-uppercase\">
                        交付
                      </div>
                      <div>
                        宣传片 / MG
                      </div>
                    </li>"""
    s = re.sub(
        r"(data-wf-native-id-path=\"b6304cfc[\s\S]*?<ul\s+class=\"package_banner_list u-mb-6 w-list-unstyled\"[\s\S]*?role=\"list\"[\s\S]*?>)\s*<li class=\"package_banner_list_item[^>]+>[\s\S]*?2026\.10[\s\S]*?</li>\s*<li class=\"package_banner_list_item[^>]+>[\s\S]*?</li>(\s*</ul>)",
        r"\1" + motion_list + r"\2",
        s,
        count=1,
        flags=re.DOTALL,
    )

    def fix_motion(m: re.Match[str]) -> str:
        b = m.group(0)
        b = b.replace('data-cta-copy="????"', 'data-cta-copy="查看动效案例"')
        b = re.sub(r'data-cta-position="[^"]*banner"', 'data-cta-position="Motion banner"', b, count=1)
        b = re.sub(
            r'<span class="g_clickable_text u-sr-only">\s*.+?\s*</span>',
            '<span class="g_clickable_text u-sr-only">\n                          查看动效案例\n                        </span>',
            b,
        )
        b = re.sub(
            r'(<div\s+class="btn_main_text"[^>]*>\s*).+?(\s*</div>)',
            r"\1查看动效案例\2",
            b,
            count=1,
        )
        return b

    s = re.sub(
        r'(<div\s+class="btn_main_wrap"[\s\S]*?href="motion-design\.html"[\s\S]*?data-wf-native-id-path="b6304cfc[\s\S]*?</div>\s*</div>\s*</div>\s*</div>)',
        fix_motion,
        s,
        count=1,
    )

    s = re.sub(
        r"<h2>.+?</h2>\s*</div></div>\s*<div class=\"u-column-8\">",
        "<h2>设计与 AI 协同：组件、动效与工作流</h2></div></div>\n          <div class=\"u-column-8\">",
        s,
        count=1,
        flags=re.DOTALL,
    )

    art_ui = """                    <h3 class=\"u-weight-medium\">
                      UI 与中后台控制台
                    </h3>
                  </div>
                  <div
                    class=\"u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\"
                  >
                    <div class=\"article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\">
                      <div class=\"u-color-faded\">
                        案例
                      </div>
                    </div>
                  </div>
                  <a
                    class=\"g_clickable_link w-inline-block\"
                    href=\"#ui-design\"
                    data-cta=\"Home page\"
                    data-cta-position=\"Featured section\"
                    data-cta-text="UI 与中后台控制台"
"""

    s = re.sub(
        r"<h3 class=\"u-weight-medium\">\s*.+?</h3>[\s\S]*?href=\"#ui-design\"[\s\S]*?data-cta-text=\"[^\"]*\"",
        art_ui,
        s,
        count=1,
        flags=re.DOTALL,
    )

    art_graphic = """                    <h3 class=\"u-weight-medium\">
                      把品牌视觉做成系统
                    </h3>
                  </div>
                  <div
                    class=\"u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\"
                  >
                    <div class=\"article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\">
                      <div class=\"u-color-faded\">
                        方法论
                      </div>
                    </div>
                  </div>
                  <a
                    class=\"g_clickable_link w-inline-block\"
                    href=\"#graphic-design\"
                    data-cta=\"Home page\"
                    data-cta-position=\"Featured section\"
                    data-cta-text="把品牌视觉做成系统"
"""

    s = re.sub(
        r"<h3 class=\"u-weight-medium\">\s*.+?</h3>[\s\S]*?href=\"#graphic-design\"[\s\S]*?data-cta-text=\"[^\"]*\"",
        art_graphic,
        s,
        count=1,
        flags=re.DOTALL,
    )

    art_skill = """                    <h3 class=\"u-weight-medium\">
                      用 Skill 串起设计与交付
                    </h3>
                  </div>
                  <div
                    class=\"u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\"
                  >
                    <div class=\"article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\">
                      <div class=\"u-color-faded\">
                        Skill
                      </div>
                    </div>
                  </div>
                  <a
                    class=\"g_clickable_link w-inline-block\"
                    href=\"skills.html\"
                    data-cta=\"Home page\"
                    data-cta-position=\"Featured section\"
                    data-cta-text="用 Skill 串起设计与交付"
"""

    s = re.sub(
        r"<h3 class=\"u-weight-medium\">\s*.+?</h3>[\s\S]*?href=\"skills.html\"[\s\S]*?data-cta-text=\"[^\"]*\"[\s\S]*?data-wf-native-id-path=\"afbc8e87",
        art_skill,
        s,
        count=1,
        flags=re.DOTALL,
    )

    art_mo = """                    <h3 class=\"u-weight-medium\">
                      动效语言的节奏与层级
                    </h3>
                  </div>
                  <div
                    class=\"u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\"
                  >
                    <div class=\"article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\">
                      <div class=\"u-color-faded\">
                        动效
                      </div>
                    </div>
                  </div>
                  <a
                    class=\"g_clickable_link w-inline-block\"
                    href=\"skills.html\"
                    data-cta=\"Home page\"
                    data-cta-position=\"Featured section\"
                    data-cta-text="动效语言的节奏与层级"
"""

    s = re.sub(
        r"<h3 class=\"u-weight-medium\">\s*.+?</h3>[\s\S]*?href=\"skills.html\"[\s\S]*?data-cta-text=\"[^\"]*\"[\s\S]*?data-wf-native-id-path=\"3bea4e24",
        art_mo,
        s,
        count=1,
        flags=re.DOTALL,
    )

    art_cross = """                    <h3 class=\"u-weight-medium\">
                      跨平台一致性怎么取舍
                    </h3>
                  </div>
                  <div
                    class=\"u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\"
                  >
                    <div class=\"article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd\">
                      <div class=\"u-color-faded\">
                        产品
                      </div>
                    </div>
                  </div>
                  <a
                    class=\"g_clickable_link w-inline-block\"
                    href=\"#cross-platform\"
                    data-cta=\"Home page\"
                    data-cta-position=\"Featured section\"
                    data-cta-text="跨平台一致性怎么取舍"
"""

    s = re.sub(
        r"<h3 class=\"u-weight-medium\">\s*.+?</h3>[\s\S]*?href=\"#cross-platform\"[\s\S]*?data-cta-text=\"[^\"]*\"",
        art_cross,
        s,
        count=1,
        flags=re.DOTALL,
    )

    s = s.replace(
        '<h2 class="footer_title u-sr-only">??</h2>',
        '<h2 class="footer_title u-sr-only">页脚</h2>',
        1,
    )
    s = re.sub(
        r'<div class="custom-footer-copy">[^<]*</div>',
        '<div class="custom-footer-copy">© 2026 版权所有 · 灵点</div>',
        s,
        count=1,
    )
    s = s.replace(
        '<div class="custom-footer-col-title">????</div>',
        '<div class="custom-footer-col-title">发现历程</div>',
        1,
    )
    s = s.replace(
        '<div class="custom-footer-col-title">????</div>',
        '<div class="custom-footer-col-title">社交媒体</div>',
        1,
    )
    foot_links = [
        ('<li><a href="skills.html">Skill ??</a></li>', '<li><a href="skills.html">Skill 市场</a></li>'),
        ('<li><a href="motion-design.html">????</a></li>', '<li><a href="motion-design.html">动效设计</a></li>'),
        ('<li><a href="ui-design.html">UI ??</a></li>', '<li><a href="ui-design.html">UI 设计</a></li>'),
        ('<li><a href="graphic-design.html">????</a></li>', '<li><a href="graphic-design.html">平面设计</a></li>'),
        ('<li><a href="#design-direction">????</a></li>', '<li><a href="design-direction.html">设计方向</a></li>'),
        (
            '<li><a href="#" target="_blank" rel="noreferrer">???</a></li>',
            '<li><a href="#" target="_blank" rel="noreferrer">小红书</a></li>',
        ),
        ('<li><a href="#" target="_blank" rel="noreferrer">??</a></li>', '<li><a href="#" target="_blank" rel="noreferrer">抖音</a></li>'),
        (
            '<li><a href="#" target="_blank" rel="noreferrer">???</a></li>',
            '<li><a href="#" target="_blank" rel="noreferrer">公众号</a></li>',
        ),
    ]
    for a, b in foot_links:
        s = s.replace(a, b, 1)

    INDEX.write_text(s, encoding="utf-8", newline="\n")
    print("Wrote", INDEX)


if __name__ == "__main__":
    main()
