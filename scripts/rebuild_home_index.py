# -*- coding: utf-8 -*-
"""Rebuild ../index.html (home) from skills shell + hero/duraldar + home_middle_fragment."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills.html"
FRAG = Path(__file__).with_name("home_middle_fragment.html")
OUT = ROOT / "index.html"

HEAD = """<!DOCTYPE html>
<html
  data-wf-domain="website.anthropic.com"
  data-wf-intellimize-customer-id="117895469"
  data-wf-page="67f55a9666b2ae2332f5f893"
  data-wf-site="67ce28cfec624e2b733f8a52"
  lang="zh-CN"
>
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>灵点设计 | UI、平面、动效、Skills</title>
  <meta
    name="description"
    content="灵点设计的个人作品集，涵盖 Skills、动效、UI 与平面设计，展示从概念到落地的完整能力。"
  />
  <meta property="og:title" content="灵点设计 · D.PORT 作品集" />
  <meta
    property="og:description"
    content="涵盖 Skills、动效、UI 与平面设计，展示从策略到落地的完整设计能力。"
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
  <link href="./css/custom-overrides.css" rel="stylesheet" />
</head>
"""

HERO_DURALDAR = r"""    <header
      id="main"
      class="hero_wrap"
    >
      <div
        class="g_section_space w-variant-60a7ad7d-02b0-6682-95a5-2218e6fd1490"
        data-wf--global-section-space--section-space="main"
      >
      </div>
      <div class="u-container">
        <div class="home_hero_grid u-grid-tablet">
          <div
            id="w-node-_49163a64-f629-70a2-5aaa-bb04d3aadbd9-32f5f893"
            class="u-column-7"
          >
            <h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">UI</a>、
              <a class="hero-inline-link" href="#graphic-design">平面</a>与
              <a class="hero-inline-link" href="motion-design.html">动效</a>，
              打造面向增长的设计作品集。
            </h1>
          </div>
          <div
            id="w-node-_24156451-e1d4-06bf-0d96-30604118c363-32f5f893"
            class="u-column-5"
          >
            <div class="home_hero_bump">
              <div id="design-direction" class="design-direction-module">
                <div class="home-heading-with-rule">
                  <h3 class="design-direction-module__title">2026 设计方向</h3>
                </div>
                <p class="design-direction-module__desc">
                  聚焦可落地、可协作交付的设计系统、品牌视觉与动效语法，串联策略、交付与复盘，让口径统一、理解同样清晰。
                </p>
                <div class="design-direction-module__chips">
                  <span class="design-direction-module__chip">设计系统</span>
                  <span class="design-direction-module__chip">品牌视觉</span>
                  <span class="design-direction-module__chip">动效语法</span>
                  <span class="design-direction-module__chip">交付规范</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div
        class="g_section_space w-variant-d422cbd0-f212-c815-68df-63414354c21d"
        data-wf--global-section-space--section-space="small"
      >
      </div>
    </header>
    <!-- ===== Section 01 Start ===== -->
    <section
      id="motion-design"
      class="duraldar-cta_section"
      data-scroll="section"
    >
      <div class="u-embed-css w-embed">
      </div>
      <div
        class="duraldar-cta_scroll-bg"
        data-scroll="bg"
      >
        <div
          class="duraldar-cta_container"
          data-scroll="container"
        >
          <div class="duraldat-cta-content_wrap">
            <div class="duraldar-cta_title_wrap">
              <div class="duraldar-cta_eyebrow">
                FEATURED WORKS · 2026
              </div>
              <h2 class="duraldar-cta_title">
                精选年度作品
              </h2>
            </div>
            <div class="duraldar-cta_subtitle-wrap">
              <p class="duraldar-cta_subtitle"
                data-scroll="subtitle">
                从 Design System 到产品界面，从品牌视觉到 Motion Grammar —— 每个像素都为业务目标服务，辅以组件复用与统一的视觉语言，让跨团队协同更可交付，并可随迭代持续验证与优化。
              </p>
              <div
                class="btn_main_wrap cc-duraldar"
                data-scroll="button"
              >
                <div class="g_clickable_wrap">
                  <a
                    class="g_clickable_link w-inline-block"
                    href="#works"
                    data-cta="Home page"
                    data-cta-copy="查看作品案例"
                    data-cta-position="Featured Works CTA"
                    data-wf-ao-click-engagement-tracking="true"
                    data-wf-component-context="%5B%7B%22componentId%22%3A%220254e612-9509-0757-3332-f6be61ca6889%22%2C%22instanceId%22%3A%22e2c3034a-2e97-e93c-cd05-f1763b36f349%22%7D%5D"
                    data-wf-element-id="0254e612-9509-0757-3332-f6be61ca688a"
                    data-wf-event-ids="157045761-157045764"
                    data-wf-native-id-path="e2c3034a-2e97-e93c-cd05-f1763b36f349:0254e612-9509-0757-3332-f6be61ca688a"
                    target=""
                  >
                    <span class="g_clickable_text u-sr-only">查看作品案例</span>
                  </a>
                  <button class="g_clickable_btn" type="button">
                    <span class="g_clickable_text u-sr-only">查看作品案例</span>
                  </button>
                </div>
                <div class="u-hide-if-empty u-icon-16"></div>
                <div class="btn_main_text" aria-hidden="true">查看作品案例</div>
                <div class="u-hide-if-empty u-icon-16">
                  <svg class="g_svg" fill="none" viewBox="0 0 30 30" width="30" xmlns="http://www.w3.org/2000/svg">
                    <path
                      d="M25.9758 15.6633L17.5383 24.1008C17.3624 24.2767 17.1238 24.3755 16.875 24.3755C16.6262 24.3755 16.3876 24.2767 16.2117 24.1008C16.0358 23.9248 15.937 23.6863 15.937 23.4375C15.937 23.1887 16.0358 22.9501 16.2117 22.7742L23.0496 15.9375H4.6875C4.43886 15.9375 4.2004 15.8387 4.02459 15.6629C3.84877 15.4871 3.75 15.2486 3.75 15C3.75 14.7513 3.84877 14.5129 4.02459 14.3371C4.2004 14.1612 4.43886 14.0625 4.6875 14.0625H23.0496L16.2117 7.22575C16.0358 7.04984 15.937 6.81125 15.937 6.56247C15.937 6.31369 16.0358 6.0751 16.2117 5.89919C16.3876 5.72328 16.6262 5.62445 16.875 5.62445C17.1238 5.62445 17.3624 5.72328 17.5383 5.89919L25.9758 14.3367C26.0629 14.4238 26.1321 14.5272 26.1793 14.641C26.2265 14.7548 26.2507 14.8768 26.2507 15C26.2507 15.1232 26.2265 15.2452 26.1793 15.359C26.1321 15.4728 26.0629 15.5762 25.9758 15.6633Z"
                      fill="currentColor"
                    ></path>
                  </svg>
                </div>
              </div>
            </div>
          </div>
          <div class="duraldar-cta-asset_wrap">
            <img
              class="duraldar-cta-asset-image"
              src="./images/duraldar-featured-hero.png"
              alt="半调风格装饰图：手与叠放的信封"
              loading="lazy"
              sizes="(max-width: 1467px) 100vw, min(1200px, 100vw)"
            />
          </div>
        </div>
      </div>
      <div class="u-embed-js w-embed w-script">
      </div>
    </section>
    <!-- ===== Section 01 End ===== -->
"""

FOOTER = """    <footer id="footer" class="footer_wrap u-theme-dark">
      <h2 class="footer_title u-sr-only">页脚</h2>
      <div class="footer_contain u-container">
        <div class="custom-footer">
          <div class="custom-footer-left">
            <div class="custom-footer-logo">D.PORT</div>
            <div class="custom-footer-copy">© 2026 灵点设计 · 保留所有权利</div>
          </div>
          <div>
            <div class="custom-footer-col-title">发现历程</div>
            <ul class="custom-footer-list">
              <li><a href="skills.html">Skill 技能</a></li>
              <li><a href="motion-design.html">动效设计</a></li>
              <li><a href="ui-design.html">UI 设计</a></li>
              <li><a href="graphic-design.html">平面设计</a></li>
              <li><a href="design-direction.html">设计方向</a></li>
            </ul>
          </div>
          <div>
            <div class="custom-footer-col-title">联系方式</div>
            <ul class="custom-footer-list">
              <li><a href="#" target="_blank" rel="noreferrer">邮箱</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">微信</a></li>
              <li><a href="#" target="_blank" rel="noreferrer">简历</a></li>
            </ul>
          </div>
        </div>
      </div>
      <div class="u-display-none w-embed w-script">
      </div>
    </footer>
"""

SCRIPTS_TAIL = r"""  <script
    crossorigin="anonymous"
    integrity="sha256-9/aliU8dGd2tb6OSsuzixeV4y/faTqgFtohetphbbj0="
    src="https://d3e54v103j8qbb.cloudfront.net/js/jquery-3.5.1.min.dc5e7f18c8.js?site=67ce28cfec624e2b733f8a52"
    type="text/javascript"
  >
  </script>
  <script
    crossorigin="anonymous"
    integrity="sha384-VK02VJvMib7ytrF5M2joPWNtDQs366FZgEQ5B+Iwnjx0WBnwQXfootyziSYxdrmS"
    src="https://cdn.prod.website-files.com/67ce28cfec624e2b733f8a52/js/ant-brand.schunk.f2efb3c5440a81cf.js"
    type="text/javascript"
  >
  </script>
  <script
    crossorigin="anonymous"
    integrity="sha384-D7y447Hcq4VBfjXj8TUgrrLp2jH8L+phCYbPdK0UI4JnpGRF44COXGT9Z5w0S4Sp"
    src="https://cdn.prod.website-files.com/67ce28cfec624e2b733f8a52/js/ant-brand.schunk.25836d0e83bb8777.js"
    type="text/javascript"
  >
  </script>
  <script
    crossorigin="anonymous"
    integrity="sha384-xlHAhOcl6MftJxQKbnh8GBJP/zxR2QFXKw0D5xl99ZYcSgPFZp/3gS3KF6ZtESkm"
    src="https://cdn.prod.website-files.com/67ce28cfec624e2b733f8a52/js/ant-brand.a2ef681e.469cb5551b8867a1.js"
    type="text/javascript"
  >
  </script>
  <script src="https://cdn.prod.website-files.com/gsap/3.14.2/gsap.min.js" type="text/javascript"></script>
  <script src="https://cdn.prod.website-files.com/gsap/3.14.2/TextPlugin.min.js" type="text/javascript"></script>
  <script src="https://cdn.prod.website-files.com/gsap/3.14.2/SplitText.min.js" type="text/javascript"></script>
  <script src="https://cdn.prod.website-files.com/gsap/3.14.2/ScrollTrigger.min.js" type="text/javascript"></script>
  <script
    crossorigin="anonymous"
    integrity="sha384-bjyNIOqAKScdeQ3THsDZLGagNN56B4X2Auu9YZIGu+tA/PlggMk4jbWruG/P6zYj"
    src="https://hubspotonwebflow.com/assets/js/form-124.js"
    type="text/javascript"
  >
  </script>
  <script src="./js/scripts.js"></script>
</body>
</html>
"""


def nav_from_skills() -> str:
    raw = SKILLS.read_text(encoding="utf-8")
    i = raw.index("<body>")
    j = raw.index('<section id="main"', i)
    block = raw[i:j]
    block = block.replace("设计风向</div>", "设计方向</div>")
    return block


def main() -> None:
    mid = FRAG.read_text(encoding="utf-8")
    # home_middle_fragment ends at </section> for cross-platform; Section 02 comment follows in old index
    parts = [
        HEAD.rstrip() + "\n",
        nav_from_skills(),
        HERO_DURALDAR,
        "    <!-- ===== Section 02 Start ===== -->\n",
        mid.rstrip("\n") + "\n",
        "    <!-- ===== Section 02 End ===== -->\n",
        FOOTER,
        "  </main>\n",
        '  <div class="u-display-none">\n    <div class="lottie_wrap">\n      <div class="u-embed-js w-embed w-script">\n      </div>\n      <div\n        class="lottie_component"\n        data-frames-in="0,48"\n        data-frames-loop="49,120"\n        data-lottie=""\n        data-lottie-debug=""\n        data-lottie-speed="1"\n        data-lottie-src="https://cdn.prod.website-files.com/67ce28cfec624e2b733f8a52/67d47b4c03b69d41f28cc15c_logo-lottie.json"\n      >\n      </div>\n    </div>\n  </div>\n',
        SCRIPTS_TAIL,
    ]
    text = "".join(parts)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print("rebuild_home_index: wrote", OUT, "bytes", len(text.encode("utf-8")))


if __name__ == "__main__":
    main()
