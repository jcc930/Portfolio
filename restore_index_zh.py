# -*- coding: utf-8 -*-
"""Restore Chinese in index.html; write UTF-8. Run: python restore_index_zh.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
p = ROOT / "index.html"
s = p.read_text(encoding="utf-8")

def rep(old: str, new: str, n: int = -1) -> None:
    global s
    if n < 0:
        s = s.replace(old, new)
    else:
        s = s.replace(old, new, n)

# Head + meta
rep(
    '<title>???? | UI???????Skills</title>',
    "<title>灵点设计 | UI、平面、动效、Skills</title>",
)
rep(
    'content="????????????? Skills????UI ????????????????????"',
    "content=\"灵点设计的个人作品集，涵盖 Skills、动效、UI 与平面设计，展示从概念到落地的完整能力。\"",
)
rep(
    '<meta property="og:title" content="???? ? D.PORT ???" />',
    '<meta property="og:title" content="灵点设计 · D.PORT 作品集" />',
)
rep(
    'content="?? Skills????UI ??????????????????????"',
    "content=\"涵盖 Skills、动效、UI 与平面设计，展示从策略到落地的完整设计能力。\"",
)

# Comments
rep("  <!-- ?????? -->", "  <!-- 页面主体开始 -->")
rep("  <!-- ????????????? -->", "  <!-- 主内容区：导航、作品模块与页脚 -->")
rep(
    "    <!-- ?????????????????????? -->",
    "    <!-- 导航区：品牌入口、主导航与移动端容器 -->",
)

# Skip links (unique context)
rep(
    """href="#main"
        data-wf-ao-click-engagement-tracking="true"
        data-wf-component-context="%5B%7B%22componentId%22%3A%22e2c17c3f-8126-a340-9823-175b0c6a3330%22%2C%22instanceId%22%3A%2281ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5%22%7D%5D"
        data-wf-element-id="e2c17c3f-8126-a340-9823-175b0c6a3332"
        data-wf-native-id-path="81ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5:e2c17c3f-8126-a340-9823-175b0c6a3332"
      >
        <div class="nav_skip_text">
          ???????
        </div>""",
    """href="#main"
        data-wf-ao-click-engagement-tracking="true"
        data-wf-component-context="%5B%7B%22componentId%22%3A%22e2c17c3f-8126-a340-9823-175b0c6a3330%22%2C%22instanceId%22%3A%2281ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5%22%7D%5D"
        data-wf-element-id="e2c17c3f-8126-a340-9823-175b0c6a3332"
        data-wf-native-id-path="81ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5:e2c17c3f-8126-a340-9823-175b0c6a3332"
      >
        <div class="nav_skip_text">
          跳转到主内容
        </div>""",
)
rep(
    """href="#footer"
        data-wf-ao-click-engagement-tracking="true"
        data-wf-component-context="%5B%7B%22componentId%22%3A%22e2c17c3f-8126-a340-9823-175b0c6a3330%22%2C%22instanceId%22%3A%2281ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5%22%7D%5D"
        data-wf-element-id="9517c92b-329f-6cdd-cd37-8a987d6c42ea"
        data-wf-native-id-path="81ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5:9517c92b-329f-6cdd-cd37-8a987d6c42ea"
      >
        <div class="nav_skip_text">
          ???????
        </div>""",
    """href="#footer"
        data-wf-ao-click-engagement-tracking="true"
        data-wf-component-context="%5B%7B%22componentId%22%3A%22e2c17c3f-8126-a340-9823-175b0c6a3330%22%2C%22instanceId%22%3A%2281ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5%22%7D%5D"
        data-wf-element-id="9517c92b-329f-6cdd-cd37-8a987d6c42ea"
        data-wf-native-id-path="81ea0af0-f2f3-38a2-0a9e-d7f1a61d3fc5:9517c92b-329f-6cdd-cd37-8a987d6c42ea"
      >
        <div class="nav_skip_text">
          跳转到页脚
        </div>""",
)

rep(
    '            href="index.html"\n            aria-label="????"\n            data-cta="Navigation"\n            data-cta-copy="??"',
    '            href="index.html"\n            aria-label="返回首页"\n            data-cta="Navigation"\n            data-cta-copy="首页"',
)
rep(
    '            href="index.html"\n            aria-label="????"\n          >\n            <div\n              class="nav_logo_wordmark"\n              aria-label="D.PORT"',
    '            href="index.html"\n            aria-label="返回首页"\n          >\n            <div\n              class="nav_logo_wordmark"\n              aria-label="D.PORT"',
)

rep('<div class="nav_links_text is-desktop">Skill ??</div>', '<div class="nav_links_text is-desktop">Skill 技能</div>')
rep(
    'href="index.html#motion-design">\n                    <div class="nav_links_text is-desktop">????</div>',
    'href="index.html#motion-design">\n                    <div class="nav_links_text is-desktop">动效设计</div>',
)
rep(
    'href="ui-design.html">\n                    <div class="nav_links_text is-desktop">UI ??</div>',
    'href="ui-design.html">\n                    <div class="nav_links_text is-desktop">UI 设计</div>',
)
rep(
    'href="graphic-design.html">\n                    <div class="nav_links_text is-desktop">????</div>',
    'href="graphic-design.html">\n                    <div class="nav_links_text is-desktop">平面设计</div>',
)
rep(
    'href="design-direction.html">\n                    <div class="nav_links_text is-desktop">????</div>',
    'href="design-direction.html">\n                    <div class="nav_links_text is-desktop">设计方向</div>',
)

rep('<div class="nav_links_text is-mobile">Skill ??</div>', '<div class="nav_links_text is-mobile">Skill 技能</div>')
rep(
    'href="index.html#motion-design">\n                        <div class="nav_links_text is-mobile">????</div>',
    'href="index.html#motion-design">\n                        <div class="nav_links_text is-mobile">动效设计</div>',
)
rep(
    'href="ui-design.html">\n                        <div class="nav_links_text is-mobile">UI ??</div>',
    'href="ui-design.html">\n                        <div class="nav_links_text is-mobile">UI 设计</div>',
)
rep(
    'href="graphic-design.html">\n                        <div class="nav_links_text is-mobile">????</div>',
    'href="graphic-design.html">\n                        <div class="nav_links_text is-mobile">平面设计</div>',
)
rep(
    'href="design-direction.html">\n                        <div class="nav_links_text is-mobile">????</div>',
    'href="design-direction.html">\n                        <div class="nav_links_text is-mobile">设计方向</div>',
)

# Hero + design direction card
rep(
    """            <h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">UI</a>?
              <a class="hero-inline-link" href="#graphic-design">??</a>?
              <a class="hero-inline-link" href="index.html#motion-design">??</a>?
              ?????????????
            </h1>""",
    """            <h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">UI</a>、
              <a class="hero-inline-link" href="#graphic-design">平面</a>与
              <a class="hero-inline-link" href="index.html#motion-design">动效</a>，
              打造面向增长的设计作品集。
            </h1>""",
)
rep(
    """                <h3 class="design-direction-module__title">2026 ????</h3>
                <p class="design-direction-module__desc">
                  ???????????????????????????????????
                </p>
                <div class="design-direction-module__chips">
                  <span class="design-direction-module__chip">????</span>
                  <span class="design-direction-module__chip">????</span>
                  <span class="design-direction-module__chip">????</span>
                  <span class="design-direction-module__chip">????</span>
                </div>""",
    """                <h3 class="design-direction-module__title">2026 设计方向</h3>
                <p class="design-direction-module__desc">
                  聚焦可落地、可协作交付的设计系统、品牌视觉与动效语法，串联策略、交付与复盘，让口径统一、理解同样清晰。
                </p>
                <div class="design-direction-module__chips">
                  <span class="design-direction-module__chip">设计系统</span>
                  <span class="design-direction-module__chip">品牌视觉</span>
                  <span class="design-direction-module__chip">动效语法</span>
                  <span class="design-direction-module__chip">交付规范</span>
                </div>""",
)

rep(
    "      <!-- Hero ??????????????????????????? -->",
    "      <!-- Hero 区：年度精选主视觉与核心价值陈述（含滚动动效触发元素） -->",
)
rep("                FEATURED WORKS ? 2026", "                FEATURED WORKS · 2026")
rep(
    """              <h2 class="duraldar-cta_title">
                ??????????
              </h2>""",
    """              <h2 class="duraldar-cta_title">
                精选年度作品
              </h2>""",
)
rep(
    """                ? Design System ????????????? Motion Grammar ?? ?????????????
              </p>""",
    """                从 Design System 到产品界面，从品牌视觉到 Motion Grammar —— 每个像素都为业务目标服务，辅以组件复用与统一的视觉语言，让跨团队协同更可交付，并可随迭代持续验证与优化。
              </p>""",
)

browse = "查看作品案例"
rep("                  ??????\n                </div>\n                <div class=\"u-hide-if-empty u-icon-16\">\n                </div>\n              </div>\n            </div>\n          </div>\n          <div class=\"duraldar-cta-asset_wrap\">", f"                  {browse}\n                </div>\n                <div class=\"u-hide-if-empty u-icon-16\">\n                </div>\n              </div>\n            </div>\n          </div>\n          <div class=\"duraldar-cta-asset_wrap\">")
rep('            data-cta-copy="??????"', f'            data-cta-copy="{browse}"', 1)
rep(f'            <span class="g_clickable_text u-sr-only">\n              ??????\n            </span>', f'            <span class="g_clickable_text u-sr-only">\n              {browse}\n            </span>', 1)
rep(
    f'            <span class="g_clickable_text u-sr-only">\n              ??????\n            </span>\n          </button>',
    f'            <span class="g_clickable_text u-sr-only">\n              {browse}\n            </span>\n          </button>',
    1,
)

rep("          <h2>??????</h2>", "          <h2>精选项目</h2>")

# UI card
rep('<h3 class="u-display-s u-mb-4">UI ??????</h3>', '<h3 class="u-display-s u-mb-4">UI 设计系统升级</h3>')
rep(
    """                  <p class="u-paragraph-s u-mb-4">
                    ??????????????????????????????????????????
                  </p>""",
    """                  <p class="u-paragraph-s u-mb-4">
                    面向多端产品重构 UI 体系，统一视觉语言、组件规范与交互反馈。
                  </p>""",
)
rep(
    """                  <ul class="package_banner_list u-mb-6 w-list-unstyled" role="list">
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>2026.06</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>??</div>
                    </li>
                  </ul>
                  <div class="btn_main_wrap" data-wf--button-main--style="primary">
                    <div class="g_clickable_wrap">
                      <a
                        class="g_clickable_link w-inline-block"
                        href="#ui-design"
                        data-cta="Home page"
                        data-cta-copy="?? UI ??\"""",
    """                  <ul class="package_banner_list u-mb-6 w-list-unstyled" role="list">
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">日期</div>
                      <div>2026.06</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">分类</div>
                      <div>设计</div>
                    </li>
                  </ul>
                  <div class="btn_main_wrap" data-wf--button-main--style="primary">
                    <div class="g_clickable_wrap">
                      <a
                        class="g_clickable_link w-inline-block"
                        href="#ui-design"
                        data-cta="Home page"
                        data-cta-copy="查看 UI 案例\"""",
)
rep('<span class="g_clickable_text u-sr-only">?? UI ??</span>', '<span class="g_clickable_text u-sr-only">查看 UI 案例</span>')
rep('<div class="btn_main_text" aria-hidden="true">?? UI ??</div>', '<div class="btn_main_text" aria-hidden="true">查看 UI 案例</div>')

# Graphic card
rep('<h3 class="u-display-s u-mb-4">??????</h3>', '<h3 class="u-display-s u-mb-4">品牌视觉与平面设计</h3>', 1)
rep(
    """                  <p class="u-paragraph-s">
                    KV???????????????????????????????????????
                  </p>""",
    """                  <p class="u-paragraph-s">
                    围绕品牌传播场景完成 KV、海报与社媒物料，并沉淀可复用的视觉规范。
                  </p>""",
)
rep(
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>2026.08</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>??</div>
                    </li>
                  </ul>
                  <div class="btn_main_wrap" data-wf--button-main--style="primary">
                    <div class="g_clickable_wrap">
                      <a
                        class="g_clickable_link w-inline-block"
                        href="#graphic-design"
                        data-cta="Home page"
                        data-cta-copy="??????\"""",
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">日期</div>
                      <div>2026.08</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">类型</div>
                      <div>品牌</div>
                    </li>
                  </ul>
                  <div class="btn_main_wrap" data-wf--button-main--style="primary">
                    <div class="g_clickable_wrap">
                      <a
                        class="g_clickable_link w-inline-block"
                        href="#graphic-design"
                        data-cta="Home page"
                        data-cta-copy="查看项目\"""",
)
rep(
    'href="#graphic-design"\n                        data-cta="Home page"\n                        data-cta-copy="??????"',
    'href="#graphic-design"\n                        data-cta="Home page"\n                        data-cta-copy="查看项目"',
)
rep('<span class="g_clickable_text u-sr-only">??????</span>', '<span class="g_clickable_text u-sr-only">查看项目</span>')
rep('<div class="btn_main_text" aria-hidden="true">??????</div>', '<div class="btn_main_text" aria-hidden="true">查看项目</div>', 1)

# Motion card (second package_banner with motion h3)
rep('<h3 class="u-display-s u-mb-4">???????</h3>', '<h3 class="u-display-s u-mb-4">动效与交互设计</h3>')
rep(
    """                  <p class="u-paragraph-s">
                    ???????????????????????????????????????<br />
                  </p>""",
    """                  <p class="u-paragraph-s">
                    以任务路径与反馈节奏为核心，构建高完成度的动效与交互体验。<br />
                  </p>""",
)
rep("<div>??? / MG</div>", "<div>动效 / MG</div>")
rep(
    'href="index.html#motion-design"\n                        data-cta="Home page"\n                        data-cta-copy="??????"',
    'href="index.html#motion-design"\n                        data-cta="Home page"\n                        data-cta-copy="查看动效"',
)
rep(
    'href="index.html#motion-design"\n                        data-cta="Home page"\n                        data-cta-copy="??????"\n                        data-cta-position="Home package motion"',
    'href="index.html#motion-design"\n                        data-cta="Home page"\n                        data-cta-copy="查看动效"\n                        data-cta-position="Home package motion"',
)
# sr-only and button text for motion - still ?????? after graphic fix
rep(
    'data-cta-position="Home package motion"\n                        data-wf-ao-click-engagement-tracking="true"\n                        data-wf-component-context="%5B%7B%22componentId%22%3A%22824b76d0-0ddb-5ed5-8ae6-09771aaa568a%22%2C%22instanceId%22%3A%22b6304cfc-bb02-f2cd-ea3c-63409720210d%22%7D%2C%7B%22componentId%22%3A%220254e612-9509-0757-3332-f6be61ca6889%22%2C%22instanceId%22%3A%22e3c8b535-008d-18b4-19d8-a889182de0e1%22%7D%5D"\n                        data-wf-element-id="0254e612-9509-0757-3332-f6be61ca688a"\n                        data-wf-event-ids="157045761-157045764"\n                        data-wf-native-id-path="b6304cfc-bb02-f2cd-ea3c-63409720210d:e3c8b535-008d-18b4-19d8-a889182de0e1:0254e612-9509-0757-3332-f6be61ca688a"\n                        target=""\n                      >\n                        <span class="g_clickable_text u-sr-only">??????</span>',
    'data-cta-position="Home package motion"\n                        data-wf-ao-click-engagement-tracking="true"\n                        data-wf-component-context="%5B%7B%22componentId%22%3A%22824b76d0-0ddb-5ed5-8ae6-09771aaa568a%22%2C%22instanceId%22%3A%22b6304cfc-bb02-f2cd-ea3c-63409720210d%22%7D%2C%7B%22componentId%22%3A%220254e612-9509-0757-3332-f6be61ca6889%22%2C%22instanceId%22%3A%22e3c8b535-008d-18b4-19d8-a889182de0e1%22%7D%5D"\n                        data-wf-element-id="0254e612-9509-0757-3332-f6be61ca688a"\n                        data-wf-event-ids="157045761-157045764"\n                        data-wf-native-id-path="b6304cfc-bb02-f2cd-ea3c-63409720210d:e3c8b535-008d-18b4-19d8-a889182de0e1:0254e612-9509-0757-3332-f6be61ca688a"\n                        target=""\n                      >\n                        <span class="g_clickable_text u-sr-only">查看动效</span>',
)
rep(
    'data-cta-position="Home package motion"\n                        data-wf-ao-click-engagement-tracking="true"\n                        data-wf-component-context="%5B%7B%22componentId%22%3A%22824b76d0-0ddb-5ed5-8ae6-09771aaa568a%22%2C%22instanceId%22%3A%22b6304cfc-bb02-f2cd-ea3c-63409720210d%22%7D%2C%7B%22componentId%22%3A%220254e612-9509-0757-3332-f6be61ca6889%22%2C%22instanceId%22%3A%22e3c8b535-008d-18b4-19d8-a889182de0e1%22%7D%5D"\n                        data-wf-element-id="0254e612-9509-0757-3332-f6be61ca688a"\n                        data-wf-event-ids="157045761-157045764"\n                        data-wf-native-id-path="b6304cfc-bb02-f2cd-ea3c-63409720210d:e3c8b535-008d-18b4-19d8-a889182de0e1:0254e612-9509-0757-3332-f6be61ca688a"\n                        target=""\n                      >\n                        <span class="g_clickable_text u-sr-only">??????</span>\n                      </button>',
    'data-cta-position="Home package motion"\n                        data-wf-ao-click-engagement-tracking="true"\n                        data-wf-component-context="%5B%7B%22componentId%22%3A%22824b76d0-0ddb-5ed5-8ae6-09771aaa568a%22%2C%22instanceId%22%3A%22b6304cfc-bb02-f2cd-ea3c-63409720210d%22%7D%2C%7B%22componentId%22%3A%220254e612-9509-0757-3332-f6be61ca6889%22%2C%22instanceId%22%3A%22e3c8b535-008d-18b4-19d8-a889182de0e1%22%7D%5D"\n                        data-wf-element-id="0254e612-9509-0757-3332-f6be61ca688a"\n                        data-wf-event-ids="157045761-157045764"\n                        data-wf-native-id-path="b6304cfc-bb02-f2cd-ea3c-63409720210d:e3c8b535-008d-18b4-19d8-a889182de0e1:0254e612-9509-0757-3332-f6be61ca688a"\n                        target=""\n                      >\n                        <span class="g_clickable_text u-sr-only">查看动效</span>\n                      </button>',
)
rep('<div class="btn_main_text" aria-hidden="true">??????</div>', '<div class="btn_main_text" aria-hidden="true">查看动效</div>', 1)

# Articles
rep("<h2>??? AI ?????????????</h2>", "<h2>精选洞察与延伸阅读</h2>")
rep('aria-label="???????"', 'aria-label="精选文章与动态列表"')

rep('<h3 class="u-weight-medium">UI ???????</h3>', '<h3 class="u-weight-medium">UI 设计：B2B 后台重构</h3>')
rep('data-cta-text="UI ???????"', 'data-cta-text="UI 设计：B2B 后台重构"')
rep(
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI ???????"',
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI 设计：B2B 后台重构"',
)
rep(
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI ???????"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%2218faf53c-8f04-a65c-ada5-4323be5ddbe0%22%7D%5D"',
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI 设计：B2B 后台重构"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%2218faf53c-8f04-a65c-ada5-4323be5ddbe0%22%7D%5D"',
)
rep(
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI 设计：B2B 后台重构"\n                    data-wf-ao-click-engagement-tracking="true"',
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI 设计：B2B 后台重构"\n                    data-wf-ao-click-engagement-tracking="true"',
)  # no-op if already ok

rep(
    'href="#graphic-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="??????????"',
    'href="#graphic-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="品牌视觉与海报体系"',
)
rep('<h3 class="u-weight-medium">??????????</h3>', '<h3 class="u-weight-medium">品牌视觉与海报体系</h3>', 1)

rep('<h3 class="u-weight-medium">? Skill ???????</h3>', '<h3 class="u-weight-medium">Skills 自动化与工具链</h3>')
rep('data-cta-text="? Skill ???????"', 'data-cta-text="Skills 自动化与工具链"')

rep(
    'href="skills.html"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="???????????"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%223bea4e24-0305-71fc-aa82-810e5c4df7d5%22%7D%5D"',
    'href="skills.html"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="动效设计：官网叙事节奏"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%223bea4e24-0305-71fc-aa82-810e5c4df7d5%22%7D%5D"',
)
rep('<h3 class="u-weight-medium">???????????</h3>', '<h3 class="u-weight-medium">动效设计：官网叙事节奏</h3>', 1)
rep(
    'href="#cross-platform"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="???????????"',
    'href="#cross-platform"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="设计方向与实践手记"',
)
rep('<h3 class="u-weight-medium">???????????</h3>', '<h3 class="u-weight-medium">设计方向与实践手记</h3>', 2)

# Article tags: first list item 案例
rep(
    'data-cta-text="UI 设计：B2B 后台重构"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%2218faf53c-8f04-a65c-ada5-4323be5ddbe0%22%7D%5D"',
    'data-cta-text="UI 设计：B2B 后台重构"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%2218faf53c-8f04-a65c-ada5-4323be5ddbe0%22%7D%5D"',
)  # no-op

rep(
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI 设计：B2B 后台重构"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%2218faf53c-8f04-a65c-ada5-4323be5ddbe0%22%7D%5D"\n                    data-wf-element-id="9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                    data-wf-native-id-path="18faf53c-8f04-a65c-ada5-4323be5ddbe0:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">品牌视觉与海报体系</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">??</div>',
    'href="#ui-design"\n                    data-cta="Home page"\n                    data-cta-position="Featured section"\n                    data-cta-text="UI 设计：B2B 后台重构"\n                    data-wf-ao-click-engagement-tracking="true"\n                    data-wf-component-context="%5B%7B%22componentId%22%3A%229b3c2f9c-41f5-1f54-6516-3ef74f5557a4%22%2C%22instanceId%22%3A%2218faf53c-8f04-a65c-ada5-4323be5ddbe0%22%7D%5D"\n                    data-wf-element-id="9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                    data-wf-native-id-path="18faf53c-8f04-a65c-ada5-4323be5ddbe0:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">品牌视觉与海报体系</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">品牌</div>',
)

rep(
    'data-wf-native-id-path="a6ec0b37-d66b-772d-332c-72e6c5576086:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>',
    'data-wf-native-id-path="a6ec0b37-d66b-772d-332c-72e6c5576086:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>',
)  # no-op - graphic article tag already 品牌 from file? File shows ?? for second article - fix to 品牌

rep(
    'data-wf-native-id-path="18faf53c-8f04-a65c-ada5-4323be5ddbe0:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">品牌视觉与海报体系</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">??</div>',
    'data-wf-native-id-path="18faf53c-8f04-a65c-ada5-4323be5ddbe0:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">品牌视觉与海报体系</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">品牌</div>',
)

rep(
    'data-wf-native-id-path="afbc8e87-6581-2e31-a5b9-b3f83a0c9206:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">动效设计：官网叙事节奏</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">??</div>',
    'data-wf-native-id-path="afbc8e87-6581-2e31-a5b9-b3f83a0c9206:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">动效设计：官网叙事节奏</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">动效</div>',
)

rep(
    'data-wf-native-id-path="3bea4e24-0305-71fc-aa82-810e5c4df7d5:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">设计方向与实践手记</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">??</div>',
    'data-wf-native-id-path="3bea4e24-0305-71fc-aa82-810e5c4df7d5:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">设计方向与实践手记</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">洞察</div>',
)

# First article tag 案例
rep(
    'data-wf-native-id-path="18faf53c-8f04-a65c-ada5-4323be5ddbe0:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">UI 设计：B2B 后台重构</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">??</div>',
    'data-wf-native-id-path="18faf53c-8f04-a65c-ada5-4323be5ddbe0:9b3c2f9c-41f5-1f54-6516-3ef74f5557ac"\n                  ></a>\n                </div>\n              </li>\n              <li>\n                <div\n                  class="article-list-item w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd u-detail-m"\n                  data-wf--global-article-list-item--variant="featured"\n                >\n                  <div class="u-width-full">\n                    <h3 class="u-weight-medium">UI 设计：B2B 后台重构</h3>\n                  </div>\n                  <div\n                    class="u-hflex-between-center u-width-full u-max-width-30ch w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd"\n                  >\n                    <div class="article-list-tag-right w-variant-09ef868d-ec23-1553-cf01-d5a31bc64ebd">\n                      <div class="u-color-faded">案例</div>',
)

# Footer
rep("    <!-- ???????????????????? -->", "    <!-- 页脚前分隔 -->")
rep('      <h2 class="footer_title u-sr-only">??</h2>', '      <h2 class="footer_title u-sr-only">页脚</h2>')
rep(
    '<div class="custom-footer-copy">? 2026 ???? ? ??????</div>',
    '<div class="custom-footer-copy">© 2026 灵点设计 · 保留所有权利</div>',
)
rep(
    """          <div>
            <div class="custom-footer-col-title">????</div>
            <ul class="custom-footer-list">
              <li><a href="skills.html">Skill ??</a></li>
              <li><a href="index.html#motion-design">????</a></li>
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
              <li><a href="#" target="_blank" rel="noreferrer">???</a></li>
            </ul>
          </div>""",
    """          <div class="custom-footer-col custom-footer-col--nav">
            <div class="custom-footer-col-title">发现历程</div>
            <ul class="custom-footer-list">
              <li><a href="skills.html">Skill 技能</a></li>
              <li><a href="index.html#motion-design">动效设计</a></li>
              <li><a href="ui-design.html">UI 设计</a></li>
              <li><a href="graphic-design.html">平面设计</a></li>
              <li><a href="design-direction.html">设计方向</a></li>
            </ul>
          </div>
          <div class="custom-footer-col custom-footer-col--social">
            <div class="custom-footer-col-title">联系方式</div>
            <ul class="custom-footer-list">
              <li><a href="#" target="_blank" rel="noreferrer">邮箱</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">微信</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">简历</a></li>
            </ul>
          </div>""",
)

rep("  <!-- ?????????HubSpot? -->", "  <!-- 第三方表单（HubSpot） -->")
rep("  <!-- ?????? -->", "  <!-- 自定义样式表（本地） -->", 1)
rep("  <!-- ???????????????????? -->", "  <!-- 主脚本（本地） -->", 1)
rep("  <!-- ?????????????????? -->", "  <!-- 脚本区结束 -->", 1)

# Motion column list: fix remaining ?? mono rows if script missed
rep(
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>2026.10</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">??</div>
                      <div>动效 / MG</div>""",
    """                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">日期</div>
                      <div>2026.10</div>
                    </li>
                    <li class="package_banner_list_item u-paragraph-xs u-font-display-sans">
                      <div class="u-font-mono u-text-transform-uppercase">分类</div>
                      <div>动效 / MG</div>""",
)

p.write_text(s, encoding="utf-8")
print("OK:", p)
