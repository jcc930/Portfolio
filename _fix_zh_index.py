# -*- coding: utf-8 -*-
"""Restore corrupted Chinese in index.html (UTF-8)."""
from pathlib import Path

p = Path(__file__).parent / "index.html"
s = p.read_text(encoding="utf-8")

replacements = [
    (
        '<title>D.PORT ??? | ?? ? ?? ? ??</title>',
        '<title>灵点设计 | UI、平面、动效、Skills</title>',
    ),
    (
        'content="??????Skill ????????UI ????????????"',
        'content="灵点设计的个人作品集，涵盖 Skills、动效、UI 与平面设计，展示从概念到落地的完整能力。"',
    ),
    ('content="D.PORT ???"', 'content="灵点设计 | D.PORT 作品集"'),
    (
        'content="??????Skill????UI ????????"',
        'content="涵盖 Skills、动效、UI 与平面设计，展示从策略到落地的完整设计能力。"',
    ),
    ("<!-- ???? -->", "<!-- 页面主体开始 -->"),
    ("<!-- ???????????? -->", "<!-- 主内容区：导航、作品模块与页脚 -->"),
    (
        "<!-- ???????????????????? -->",
        "<!-- 导航区：包含品牌入口、主导航菜单、下拉导航与移动端导航容器 -->",
    ),
    ("???????", "跳转到主内容"),
    ("?????", "跳转到页脚"),
    ('aria-label="??"', 'aria-label="返回首页"'),
    ('data-cta-copy="??"', 'data-cta-copy="首页"'),
    ("Skill ??", "Skill 技能"),
    (">????</div>", ">动效设计</div>"),
    (">UI ??</div>", ">UI 设计</div>"),
    (">????</div>", ">平面设计</div>"),
    # second occurrence for mobile - already covered by replace_all if unique
]

# Multi-line hero h1 block
old_hero = """            <h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">
                ??
              </a>
              ?
              <a class="hero-inline-link" href="#graphic-design">
                ??
              </a>
              ?
              <a class="hero-inline-link" href="index.html#motion-design">
                ??
              </a>
              ???????????
            </h1>"""

new_hero = """            <h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">UI</a>、
              <a class="hero-inline-link" href="#graphic-design">平面</a>与
              <a class="hero-inline-link" href="index.html#motion-design">动效</a>，
              打造面向增长的设计作品集。
            </h1>"""

old_chips = """                  <span class="design-direction-module__chip">????</span>
                  <span class="design-direction-module__chip">????</span>
                  <span class="design-direction-module__chip">????</span>
                  <span class="design-direction-module__chip">????</span>"""

new_chips = """                  <span class="design-direction-module__chip">设计系统</span>
                  <span class="design-direction-module__chip">品牌视觉</span>
                  <span class="design-direction-module__chip">动效语法</span>
                  <span class="design-direction-module__chip">交付规范</span>"""

blocks = [
    (
        "                <h3 class=\"design-direction-module__title\">2026 ????</h3>\n                <p class=\"design-direction-module__desc\">\n                  ???????????????????????????????????????????\n                </p>",
        "                <h3 class=\"design-direction-module__title\">2026 设计方向</h3>\n                <p class=\"design-direction-module__desc\">\n                  聚焦可落地、可协作交付的设计系统、品牌视觉与动效语法，串联策略、交付与复盘，让口径统一、理解同样清晰。\n                </p>",
    ),
    (old_hero, new_hero),
    (old_chips, new_chips),
    (
        "<!-- Hero ????????????????????????? -->",
        "<!-- Hero 区：年度精选主视觉与核心价值陈述（含滚动动效触发元素） -->",
    ),
    ("FEATURED WORKS ? 2026", "FEATURED WORKS · 2026"),
    ("????????", "增长驱动的设计实践"),
    (
        "? Design System ???????????? Motion Grammar ?? ????????????",
        "从 Design System 到产品界面，从品牌视觉到 Motion Grammar —— 每个像素都为业务目标服务，辅以组件复用与统一的视觉语言，让跨团队协同更可交付，并可随迭代持续验证与优化",
    ),
    ("??????", "查看作品案例"),
    ('data-cta-copy="??????"', 'data-cta-copy="查看作品案例"'),
    ("<h2>??????</h2>", "<h2>精选项目</h2>"),
    ("UI ?????", "UI 设计系统升级"),
    (
        "??????????????????????????????????????",
        "面向多端产品重构 UI 体系，统一视觉语言、组件规范与交互反馈。",
    ),
    ('<div class="u-font-mono u-text-transform-uppercase">??</div>', '<div class="u-font-mono u-text-transform-uppercase">日期</div>', 1),
    ('<div class="u-font-mono u-text-transform-uppercase">??</div>', '<div class="u-font-mono u-text-transform-uppercase">分类</div>', 1),
    ("<div>?????</div>", "<div>设计</div>"),
    ('data-cta-copy="?? UI ??"', 'data-cta-copy="查看 UI 案例"'),
    ('<span class="g_clickable_text u-sr-only">?? UI ??</span>', '<span class="g_clickable_text u-sr-only">查看 UI 案例</span>'),
    ('<div class="btn_main_text" aria-hidden="true">?? UI ??</div>', '<div class="btn_main_text" aria-hidden="true">查看 UI 案例</div>'),
    ("??????", "品牌视觉与平面设计"),
    (
        "KV???????????????????????????????????",
        "围绕品牌传播场景完成 KV、海报与社媒物料，并沉淀可复用的视觉规范。",
    ),
    ('<div class="u-font-mono u-text-transform-uppercase">????</div>', '<div class="u-font-mono u-text-transform-uppercase">类型</div>'),
    ("<div>????</div>", "<div>品牌</div>"),
    ('data-cta-copy="??????"', 'data-cta-copy="查看项目"', 1),
    ('<span class="g_clickable_text u-sr-only">??????</span>', '<span class="g_clickable_text u-sr-only">查看项目</span>', 2),
    ('<div class="btn_main_text" aria-hidden="true">??????</div>', '<div class="btn_main_text" aria-hidden="true">查看项目</div>', 1),
    ("?????", "动效与交互设计"),
    (
        "???????????????????????????????????<br />",
        "以任务路径与反馈节奏为核心，构建高完成度的动效与交互体验。<br />",
    ),
    ('data-cta-copy="??????"', 'data-cta-copy="查看动效"', 1),
    ('<span class="g_clickable_text u-sr-only">??????</span>', '<span class="g_clickable_text u-sr-only">查看动效</span>', 2),
    ('<div class="btn_main_text" aria-hidden="true">??????</div>', '<div class="btn_main_text" aria-hidden="true">查看动效</div>', 1),
    ("??? AI ????????????", "精选洞察与延伸阅读"),
    ('aria-label="???????"', 'aria-label="精选文章与动态列表"'),
    ("UI ???????", "UI 设计：B2B 后台重构"),
    ('<div class="u-color-faded">??</div>', '<div class="u-color-faded">案例</div>', 1),
    ('data-cta-text="UI ???????"', 'data-cta-text="UI 设计：B2B 后台重构"'),
    ("?????????", "品牌视觉与海报体系"),
    ('<div class="u-color-faded">???</div>', '<div class="u-color-faded">品牌</div>'),
    ('data-cta-text="?????????"', 'data-cta-text="品牌视觉与海报体系"'),
    ("? Skill ???????", "Skills 自动化与工具链"),
    ('data-cta-text="? Skill ???????"', 'data-cta-text="Skills 自动化与工具链"'),
    ("??????????", "动效设计：官网叙事节奏"),
    ('data-cta-text="??????????"', 'data-cta-text="动效设计：官网叙事节奏"', 1),
    ("??????????", "设计方向与实践手记", 1),
    ('data-cta-text="??????????"', 'data-cta-text="设计方向与实践手记"', 1),
    (
        "<!-- ?????????????????? -->",
        "<!-- 页脚区：站点链接、版权与社交占位 -->",
    ),
    ('<h2 class="footer_title u-sr-only">??</h2>', '<h2 class="footer_title u-sr-only">页脚</h2>'),
    ("? 2026 ???? ? ??", "© 2026 灵点设计 · 保留所有权利"),
    ("????", "作品导航", 1),
    ("????", "联系方式", 1),
    ("???", "邮箱", 1),
    ("??", "微信", 1),
    ("???", "简历", 1),
    ("<!-- ????????HubSpot? -->", "<!-- 第三方表单（HubSpot） -->"),
    ("<!-- ?????? -->", "<!-- 站点本地覆盖样式 -->"),
    (
        "<!-- ?????????????????? -->",
        "<!-- 合并后的主脚本（含动画、懒加载、组件逻辑） -->",
    ),
    ("<!-- ???????????????? -->", "<!-- 站点本地覆盖脚本 -->"),
]

for item in blocks:
    if len(item) == 3:
        old, new, count = item
        s = s.replace(old, new, count)
    else:
        old, new = item
        s = s.replace(old, new)

# Remaining nav mobile duplicates: replace remaining Skill ?? and motion/UI/graphic text if any
s = s.replace(">动效设计</div>", ">动效设计</div>")  # no-op safety

# Fix duplicate 日期/分类 in second and third cards - use targeted replaces for second card block
s = s.replace(
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>2026.08</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">????</div>""",
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">日期</div>
                      <div>2026.08</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">类型</div>""",
    1,
)

s = s.replace(
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>2026.10</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>""",
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">日期</div>
                      <div>2026.10</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">分类</div>""",
    1,
)

# Featured list tags for items 3-5
s = s.replace(
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">??</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="#ui-design"
""",
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">案例</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="#ui-design"
""",
    1,
)

# Second article tag 品牌 already done; third Skill ok; fourth fifth need 动效/洞察
s = s.replace(
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">??</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="skills.html"
                    data-cta="Home page"
                    data-cta-position="Featured section"
                    data-cta-text="Skills 自动化与工具链"
""",
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">Skill</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="skills.html"
                    data-cta="Home page"
                    data-cta-position="Featured section"
                    data-cta-text="Skills 自动化与工具链"
""",
    1,
)

s = s.replace(
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">??</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="skills.html"
                    data-cta="Home page"
                    data-cta-position="Featured section"
                    data-cta-text="??????????
""",
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">动效</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="skills.html"
                    data-cta="Home page"
                    data-cta-position="Featured section"
                    data-cta-text="动效设计：官网叙事节奏
""",
    1,
)

# Fix fifth item tag
s = s.replace(
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">??</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="#cross-platform"
""",
    """                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">
                      <div class="u-color-faded">洞察</div>
                    </div>
                  </div>
                  <a
                    class="g_clickable_link w-inline-block"
                    href="#cross-platform"
""",
    1,
)

# Footer links second column - replace 邮箱微信简历 if still wrong
# Ensure footer nav links text
s = s.replace('<li><a href="skills.html">Skill ??</a></li>', '<li><a href="skills.html">Skill 技能</a></li>')
s = s.replace(
    '<li><a href="index.html#motion-design">????</a></li>',
    '<li><a href="index.html#motion-design">动效设计</a></li>',
)
s = s.replace('<li><a href="ui-design.html">UI ??</a></li>', '<li><a href="ui-design.html">UI 设计</a></li>')
s = s.replace(
    '<li><a href="graphic-design.html">????</a></li>',
    '<li><a href="graphic-design.html">平面设计</a></li>',
)
s = s.replace(
    '<li><a href="design-direction.html">????</a></li>',
    '<li><a href="design-direction.html">设计方向</a></li>',
)

if "?" in s and "??" in s:
    # report leftover question marks in text nodes (not URLs)
    bad = [line for line in s.splitlines() if "?" in line and ("<!--" in line or "</" in line or ">" in line)][:20]
    print("Sample lines still containing ?:", len(bad))

p.write_text(s, encoding="utf-8")
print("Wrote index.html with restored Chinese (UTF-8).")
