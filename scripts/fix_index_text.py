import re
from pathlib import Path


INDEX_PATH = Path("index.html")
text = INDEX_PATH.read_text(encoding="utf-8", errors="ignore")


def replace_once(pattern: str, replacement: str, flags: int = 0) -> None:
    global text
    text, _ = re.subn(pattern, replacement, text, count=1, flags=flags)


def replace_sequential(pattern: str, replacements: list[str], flags: int = 0) -> None:
    global text
    it = iter(replacements)

    def _sub(_: re.Match[str]) -> str:
        return next(it)

    text = re.sub(pattern, _sub, text, count=len(replacements), flags=flags)


# Head metadata
replace_once(
    r"<title>\s*.*?\s*</title>",
    "<title>\n    零点设计作品集 | Skill、动效、UI、平面作品\n  </title>",
    flags=re.S,
)
replace_once(
    r'(<meta\s+name="description"\s+content=")[^"]*("?\s*/>)',
    r'\1零点设计作品集，涵盖 Skill、动效、UI 与平面设计能力，展示从视觉到落地的完整设计能力。\2',
)
replace_once(
    r'(<meta\s+content=")[^"]*("\s+property="og:title")',
    r'\1零点设计 | UI、平面、动效、Skill\2',
)
replace_once(
    r'(<meta\s+content=")[^"]*("\s+property="og:description")',
    r'\1这里是零点设计的作品集，涵盖 Skill、动效、UI 与平面设计能力，展示从视觉到落地的完整设计能力。\2',
)

# Skip links
replace_sequential(
    r'<div class="nav_skip_text">\s*.*?\s*</div>',
    [
        '<div class="nav_skip_text">\n          跳转到主要内容\n        </div>',
        '<div class="nav_skip_text">\n          跳转到页脚\n        </div>',
    ],
    flags=re.S,
)

# Desktop nav texts
for href, label in [
    ("skills.html", "Skill 市场"),
    ("motion-design.html", "动效设计"),
    ("ui-design.html", "UI 设计"),
    ("graphic-design.html", "平面设计"),
    ("design-direction.html", "设计方向"),
]:
    replace_once(
        rf'(<a class="nav_links_link w-inline-block is-desktop" href="{re.escape(href)}">\s*<div class="nav_links_text is-desktop">)\s*.*?\s*(</div>)',
        rf"\1{label}\2",
        flags=re.S,
    )

# Mobile nav texts (fix malformed tag first)
text = text.replace("Skill ?/div>", "Skill 市场</div>")
for href, label in [
    ("motion-design.html", "动效设计"),
    ("ui-design.html", "UI 设计"),
    ("graphic-design.html", "平面设计"),
    ("design-direction.html", "设计方向"),
]:
    replace_once(
        rf'(<a class="nav_links_link w-inline-block is-mobile" href="{re.escape(href)}">\s*<div class="nav_links_text is-mobile">)\s*.*?\s*(</div>)',
        rf"\1{label}\2",
        flags=re.S,
    )

# Hero title
replace_once(
    r'<h1 class="u-display-xl">\s*.*?\s*</h1>',
    """<h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">界面</a>
              <a class="hero-inline-link" href="#graphic-design">平面</a>
              <a class="hero-inline-link" href="motion-design.html">动效</a>
              用设计连接品牌与体验
            </h1>""",
    flags=re.S,
)

# Design direction module
replace_once(
    r'(<h3 class="design-direction-module__title">\s*).+?(\s*</h3>)',
    r"\12026 设计方向\2",
    flags=re.S,
)
replace_once(
    r'(<p class="design-direction-module__desc">\s*).+?(\s*</p>)',
    r"\1围绕「品牌一致性、交互效率、视觉叙事」三大核心，打造既有辨识度又可持续增长的产品体验。\2",
    flags=re.S,
)
replace_sequential(
    r'<span class="design-direction-module__chip">.*?</span>',
    [
        '<span class="design-direction-module__chip">设计系统</span>',
        '<span class="design-direction-module__chip">产品界面</span>',
        '<span class="design-direction-module__chip">品牌视觉</span>',
        '<span class="design-direction-module__chip">动效语言</span>',
    ],
)

# Featured CTA section
replace_once(
    r'(<div class="duraldar-cta_eyebrow">\s*).+?(\s*</div>)',
    r"\1FEATURED WORKS · 2026\2",
    flags=re.S,
)
replace_once(
    r'(<h2 class="duraldar-cta_title">\s*).+?(\s*</h2>)',
    r"\1增长驱动的设计实践\2",
    flags=re.S,
)
replace_once(
    r'(<p\s+class="duraldar-cta_subtitle"\s+data-scroll="subtitle"\s*>\s*).+?(\s*</p>)',
    r"\1从 Design System 到产品界面，从品牌视觉到 Motion Grammar —— 每个像素都为业务增长服务\2",
    flags=re.S,
)
replace_once(
    r'(<div\s+class="btn_main_text"\s+aria-hidden="true"\s*>\s*).+?(\s*</div>)',
    r"\1查看作品案例\2",
    flags=re.S,
)
replace_once(r'data-cta-copy="[^"]*"', 'data-cta-copy="查看作品案例"')
replace_sequential(
    r'<span class="g_clickable_text u-sr-only">\s*.*?\s*</span>',
    [
        '<span class="g_clickable_text u-sr-only">\n              查看作品案例\n            </span>',
        '<span class="g_clickable_text u-sr-only">\n              查看作品案例\n            </span>',
    ],
    flags=re.S,
)

# Three feature cards
replace_sequential(
    r'<h3 class="u-display-s u-mb-4">\s*.*?\s*</h3>',
    [
        '<h3 class="u-display-s u-mb-4">\n                    UI 设计系统升级\n                  </h3>',
        '<h3 class="u-display-s u-mb-4">\n                    品牌视觉与平面设计\n                  </h3>',
        '<h3 class="u-display-s u-mb-4">\n                    动效与交互体验\n                  </h3>',
    ],
    flags=re.S,
)
replace_sequential(
    r'<p class="u-paragraph-s(?: u-mb-4)?">\s*.*?\s*</p>',
    [
        '<p class="u-paragraph-s u-mb-4">\n                    面向多终端产品重构 UI 体系，统一视觉规范、组件规范与交互反馈。\n                  </p>',
        '<p class="u-paragraph-s">\n                    围绕品牌传播场景完成 KV、海报与社媒物料，并沉淀可复用的视觉规范。\n                  </p>',
        '<p class="u-paragraph-s">\n                    以任务路径与反馈节奏为核心，构建高完成度的动效与交互体验，每一次操作都更自然、更高效。\n                    <br />\n                  </p>',
    ],
    flags=re.S,
)
text = text.replace("2026??6?", "2026.06")
text = text.replace("2026???", "2026.08")
text = text.replace("2026??0?", "2026.10")
replace_sequential(
    r'<div class="u-font-mono u-text-transform-uppercase">\s*.*?\s*</div>',
    [
        '<div class="u-font-mono u-text-transform-uppercase">\n                        日期\n                      </div>',
        '<div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>',
        '<div class="u-font-mono u-text-transform-uppercase">\n                        日期\n                      </div>',
        '<div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>',
        '<div class="u-font-mono u-text-transform-uppercase">\n                        日期\n                      </div>',
        '<div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>',
    ],
    flags=re.S,
)
replace_sequential(
    r'<li class="package_banner_list_item u-paragraph-xs u-font-display-sans">\s*<div class="u-font-mono u-text-transform-uppercase">\s*分类\s*</div>\s*<div>\s*.*?\s*</div>\s*</li>',
    [
        '<li class="package_banner_list_item u-paragraph-xs u-font-display-sans">\n                      <div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>\n                      <div>\n                        设计\n                      </div>\n                    </li>',
        '<li class="package_banner_list_item u-paragraph-xs u-font-display-sans">\n                      <div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>\n                      <div>\n                        设计\n                      </div>\n                    </li>',
        '<li class="package_banner_list_item u-paragraph-xs u-font-display-sans">\n                      <div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>\n                      <div>\n                        设计\n                      </div>\n                    </li>',
    ],
    flags=re.S,
)
text = text.replace('data-cta-copy="�?��??�?�?"', 'data-cta-copy="查看案例"')
text = text.replace('data-cta-copy="�?��??详�??"', 'data-cta-copy="查看详情"')
text = text.replace('data-cta-copy="浏项�?�"', 'data-cta-copy="浏览项目"')
text = text.replace('data-cta-copy="�?��??�?��??"', 'data-cta-copy="查看动效"')
text = text.replace('data-cta-position="�?��??�?交�??banner"', 'data-cta-position="动效与交互体验 banner"')
text = text.replace("�?��??�?�?", "查看案例")
text = text.replace("�?��??详�??", "查看详情")
text = text.replace("浏项�?�", "浏览项目")
text = text.replace("�?��??�?��??", "查看动效")

# Section 02 heading and list
replace_once(
    r'<div class="g_heading w-richtext u-display-s u-max-width-20ch u-column-4">.*?</div>\s*</div>',
    '<div class="g_heading w-richtext u-display-s u-max-width-20ch u-column-4"><h2>长期主义驱动我们的设计实践，用 AI 持续创造面向人类福祉的真实价值。</h2></div></div>',
    flags=re.S,
)
replace_sequential(
    r'<h3 class="u-weight-medium">\s*.*?\s*</h3>',
    [
        '<h3 class="u-weight-medium">\n                      UI设计：B2B 后台重构\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      品牌视觉：长周期品牌规范\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      动效设计：官网叙事动效\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      数据化：业务增长看板\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      交互策略：体验校验\n                    </h3>',
    ],
    flags=re.S,
)
replace_sequential(
    r'<div class="u-color-faded">\s*.*?\s*</div>',
    [
        '<div class="u-color-faded">\n                        对齐策略\n                      </div>',
        '<div class="u-color-faded">\n                        教育\n                      </div>',
        '<div class="u-color-faded">\n                        经济研究\n                      </div>',
        '<div class="u-color-faded">\n                        运营\n                      </div>',
        '<div class="u-color-faded">\n                        运营\n                      </div>',
    ],
    flags=re.S,
)
replace_sequential(
    r'data-cta-text="[^\n]*',
    [
        'data-cta-text="UI设计：B2B 后台重构"',
        'data-cta-text="品牌视觉：长周期品牌规范"',
        'data-cta-text="动效设计：官网叙事动效"',
        'data-cta-text="数据化：业务增长看板"',
        'data-cta-text="交互策略：体验校验"',
    ],
)

# Footer
replace_once(
    r'(<h2 class="footer_title u-sr-only">\s*).+?(\s*</h2>)',
    r"\1页脚\2",
    flags=re.S,
)
replace_once(
    r'(<div class="custom-footer-copy">).+?(</div>)',
    r"\1© 2026 版权所有 · 灵点\2",
    flags=re.S,
)
text = text.replace("为�??/div>", "作品导航</div>")
text = text.replace("Skill ?/a>", "Skill 市场</a>")
text = text.replace("�?��??设", "动效设计")
text = text.replace("UI 设", "UI 设计")
text = text.replace("平面设", "平面设计")
text = text.replace("设�?�?", "设计方向")
text = text.replace("社交�?�?", "社交媒体")
text = text.replace("小红?/a>", "小红书</a>")
text = text.replace("�??�?�", "抖音")
text = text.replace("�?�?/a>", "公众号</a>")

INDEX_PATH.write_text(text, encoding="utf-8")
print("index.html fixed")
