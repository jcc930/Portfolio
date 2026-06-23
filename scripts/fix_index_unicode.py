import re
from pathlib import Path


path = Path("index.html")
text = path.read_text(encoding="utf-8", errors="ignore")


def sub_once(pattern: str, repl: str, flags: int = 0) -> None:
    global text
    text, _ = re.subn(pattern, lambda _: repl, text, count=1, flags=flags)


def sub_seq(pattern: str, repls: list[str], flags: int = 0) -> None:
    global text
    it = iter(repls)
    text = re.sub(pattern, lambda _: next(it), text, count=len(repls), flags=flags)


# Head
sub_once(
    r"<title>\s*.*?\s*</title>",
    "<title>\n    \u96f6\u70b9\u8bbe\u8ba1\u4f5c\u54c1\u96c6 | Skill\u3001\u52a8\u6548\u3001UI\u3001\u5e73\u9762\u4f5c\u54c1\n  </title>",
    flags=re.S,
)
sub_once(
    r'(<meta\s+name="description"\s+content=")[^"]*("\s*/>)',
    r'\1\u96f6\u70b9\u8bbe\u8ba1\u4f5c\u54c1\u96c6\uff0c\u6db5\u76d6 Skill\u3001\u52a8\u6548\u3001UI \u4e0e\u5e73\u9762\u8bbe\u8ba1\u80fd\u529b\uff0c\u5c55\u793a\u4ece\u89c6\u89c9\u5230\u843d\u5730\u7684\u5b8c\u6574\u8bbe\u8ba1\u80fd\u529b\u3002\2',
)
sub_once(
    r'(<meta\s+content=")[^"]*("\s+property="og:title")',
    r"\1\u96f6\u70b9\u8bbe\u8ba1 | UI\u3001\u5e73\u9762\u3001\u52a8\u6548\u3001Skill\2",
)
sub_once(
    r'(<meta\s+content=")[^"]*("\s+property="og:description")',
    r'\1\u8fd9\u91cc\u662f\u96f6\u70b9\u8bbe\u8ba1\u7684\u4f5c\u54c1\u96c6\uff0c\u6db5\u76d6 Skill\u3001\u52a8\u6548\u3001UI \u4e0e\u5e73\u9762\u8bbe\u8ba1\u80fd\u529b\uff0c\u5c55\u793a\u4ece\u89c6\u89c9\u5230\u843d\u5730\u7684\u5b8c\u6574\u8bbe\u8ba1\u80fd\u529b\u3002\2',
)

# Skip
sub_seq(
    r'<div class="nav_skip_text">\s*.*?\s*</div>',
    [
        '<div class="nav_skip_text">\n          \u8df3\u8f6c\u5230\u4e3b\u8981\u5185\u5bb9\n        </div>',
        '<div class="nav_skip_text">\n          \u8df3\u8f6c\u5230\u9875\u811a\n        </div>',
    ],
    flags=re.S,
)

# Nav labels
for href, label in [
    ("skills.html", "Skill \u5e02\u573a"),
    ("motion-design.html", "\u52a8\u6548\u8bbe\u8ba1"),
    ("ui-design.html", "UI \u8bbe\u8ba1"),
    ("graphic-design.html", "\u5e73\u9762\u8bbe\u8ba1"),
    ("design-direction.html", "\u8bbe\u8ba1\u65b9\u5411"),
]:
    sub_once(
        rf'(<a class="nav_links_link w-inline-block is-desktop" href="{href}">\s*<div class="nav_links_text is-desktop">)\s*.*?\s*(</div>)',
        rf"\1{label}\2",
        flags=re.S,
    )
    sub_once(
        rf'(<a class="nav_links_link w-inline-block is-mobile" href="{href}">\s*<div class="nav_links_text is-mobile">)\s*.*?\s*(</div>)',
        rf"\1{label}\2",
        flags=re.S,
    )

# Hero
sub_once(
    r'<h1 class="u-display-xl">\s*.*?\s*</h1>',
    """<h1 class="u-display-xl">
              <a class="hero-inline-link" href="#ui-design">\u754c\u9762</a>
              <a class="hero-inline-link" href="#graphic-design">\u5e73\u9762</a>
              <a class="hero-inline-link" href="motion-design.html">\u52a8\u6548</a>
              \u7528\u8bbe\u8ba1\u8fde\u63a5\u54c1\u724c\u4e0e\u4f53\u9a8c
            </h1>""",
    flags=re.S,
)

sub_once(r'(<h3 class="design-direction-module__title">\s*).+?(\s*</h3>)', r"\12026 \u8bbe\u8ba1\u65b9\u5411\2", flags=re.S)
sub_once(
    r'(<p class="design-direction-module__desc">\s*).+?(\s*</p>)',
    r"\1\u56f4\u7ed5\u300c\u54c1\u724c\u4e00\u81f4\u6027\u3001\u4ea4\u4e92\u6548\u7387\u3001\u89c6\u89c9\u53d9\u4e8b\u300d\u4e09\u5927\u6838\u5fc3\uff0c\u6253\u9020\u65e2\u6709\u8fa8\u8bc6\u5ea6\u53c8\u53ef\u6301\u7eed\u589e\u957f\u7684\u4ea7\u54c1\u4f53\u9a8c\u3002\2",
    flags=re.S,
)
sub_seq(
    r'<span class="design-direction-module__chip">.*?</span>',
    [
        '<span class="design-direction-module__chip">\u8bbe\u8ba1\u7cfb\u7edf</span>',
        '<span class="design-direction-module__chip">\u4ea7\u54c1\u754c\u9762</span>',
        '<span class="design-direction-module__chip">\u54c1\u724c\u89c6\u89c9</span>',
        '<span class="design-direction-module__chip">\u52a8\u6548\u8bed\u8a00</span>',
    ],
)

sub_once(r'(<div class="duraldar-cta_eyebrow">\s*).+?(\s*</div>)', r"\1FEATURED WORKS \u00b7 2026\2", flags=re.S)
sub_once(r'(<h2 class="duraldar-cta_title">\s*).+?(\s*</h2>)', r"\1\u589e\u957f\u9a71\u52a8\u7684\u8bbe\u8ba1\u5b9e\u8df5\2", flags=re.S)
sub_once(
    r'(<p\s+class="duraldar-cta_subtitle"\s+data-scroll="subtitle"\s*>\s*).+?(\s*</p>)',
    r"\1\u4ece Design System \u5230\u4ea7\u54c1\u754c\u9762\uff0c\u4ece\u54c1\u724c\u89c6\u89c9\u5230 Motion Grammar \u2014\u2014 \u6bcf\u4e2a\u50cf\u7d20\u90fd\u4e3a\u4e1a\u52a1\u589e\u957f\u670d\u52a1\2",
    flags=re.S,
)

# Buttons
text = text.replace('data-cta-copy="??????"', 'data-cta-copy="\u6d4f\u89c8\u4f5c\u54c1\u6848\u4f8b"')
text = text.replace('data-cta-copy="????"', 'data-cta-copy="\u67e5\u770b\u6848\u4f8b"')
text = text.replace('data-cta-copy="???"', 'data-cta-copy="\u6d4f\u89c8\u9879\u76ee"')
text = text.replace('data-cta-copy="??????"', 'data-cta-copy="\u67e5\u770b\u52a8\u6548"')
text = text.replace('data-cta-copy="????"', 'data-cta-copy="\u67e5\u770b\u8be6\u60c5"')
text = text.replace('data-cta-position="??????? banner"', 'data-cta-position="\u52a8\u6548\u4e0e\u4ea4\u4e92\u4f53\u9a8c banner"')

text = text.replace("??????", "\u6d4f\u89c8\u4f5c\u54c1\u6848\u4f8b")
text = text.replace("????", "\u67e5\u770b\u8be6\u60c5")
text = text.replace("???", "\u6d4f\u89c8\u9879\u76ee")

# Cards
sub_seq(
    r'<h3 class="u-display-s u-mb-4">\s*.*?\s*</h3>',
    [
        '<h3 class="u-display-s u-mb-4">\n                    UI \u8bbe\u8ba1\u7cfb\u7edf\u5347\u7ea7\n                  </h3>',
        '<h3 class="u-display-s u-mb-4">\n                    \u54c1\u724c\u89c6\u89c9\u4e0e\u5e73\u9762\u8bbe\u8ba1\n                  </h3>',
        '<h3 class="u-display-s u-mb-4">\n                    \u52a8\u6548\u4e0e\u4ea4\u4e92\u4f53\u9a8c\n                  </h3>',
    ],
    flags=re.S,
)
sub_once(r'<h2>\s*.*?\s*</h2>', '<h2>\n            \u7cbe\u9009\u9879\u76ee\n          </h2>', flags=re.S)

text = text.replace("2026.06", "2026.06")
text = text.replace("2026.08", "2026.08")
text = text.replace("2026.10", "2026.10")

# Section 2
sub_once(
    r'<div class="g_heading w-richtext u-display-s u-max-width-20ch u-column-4"><h2>.*?</h2></div></div>',
    '<div class="g_heading w-richtext u-display-s u-max-width-20ch u-column-4"><h2>\u957f\u671f\u4e3b\u4e49\u9a71\u52a8\u6211\u4eec\u7684\u8bbe\u8ba1\u5b9e\u8df5\uff0c\u7528 AI \u6301\u7eed\u521b\u9020\u9762\u5411\u4eba\u7c7b\u798f\u7949\u7684\u771f\u5b9e\u4ef7\u503c\u3002</h2></div></div>',
)

sub_seq(
    r'<h3 class="u-weight-medium">\s*.*?\s*</h3>',
    [
        '<h3 class="u-weight-medium">\n                      UI\u8bbe\u8ba1\uff1aB2B \u540e\u53f0\u91cd\u6784\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      \u54c1\u724c\u89c6\u89c9\uff1a\u957f\u5468\u671f\u54c1\u724c\u89c4\u8303\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      \u52a8\u6548\u8bbe\u8ba1\uff1a\u5b98\u7f51\u53d9\u4e8b\u52a8\u6548\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      \u6570\u636e\u5316\uff1a\u4e1a\u52a1\u589e\u957f\u770b\u677f\n                    </h3>',
        '<h3 class="u-weight-medium">\n                      \u4ea4\u4e92\u7b56\u7565\uff1a\u4f53\u9a8c\u6821\u9a8c\n                    </h3>',
    ],
    flags=re.S,
)
sub_seq(
    r'data-cta-text="[^\n]*',
    [
        'data-cta-text="UI\u8bbe\u8ba1\uff1aB2B \u540e\u53f0\u91cd\u6784"',
        'data-cta-text="\u54c1\u724c\u89c6\u89c9\uff1a\u957f\u5468\u671f\u54c1\u724c\u89c4\u8303"',
        'data-cta-text="\u52a8\u6548\u8bbe\u8ba1\uff1a\u5b98\u7f51\u53d9\u4e8b\u52a8\u6548"',
        'data-cta-text="\u6570\u636e\u5316\uff1a\u4e1a\u52a1\u589e\u957f\u770b\u677f"',
        'data-cta-text="\u4ea4\u4e92\u7b56\u7565\uff1a\u4f53\u9a8c\u6821\u9a8c"',
    ],
)

sub_seq(
    r'<div class="u-color-faded">\s*.*?\s*</div>',
    [
        '<div class="u-color-faded">\n                        \u5bf9\u9f50\u7b56\u7565\n                      </div>',
        '<div class="u-color-faded">\n                        \u6559\u80b2\n                      </div>',
        '<div class="u-color-faded">\n                        \u7ecf\u6d4e\u7814\u7a76\n                      </div>',
        '<div class="u-color-faded">\n                        \u8fd0\u8425\n                      </div>',
        '<div class="u-color-faded">\n                        \u8fd0\u8425\n                      </div>',
    ],
    flags=re.S,
)

# Footer
sub_once(r'(<h2 class="footer_title u-sr-only">\s*).+?(\s*</h2>)', r"\1\u9875\u811a\2", flags=re.S)
sub_once(
    r'(<div class="custom-footer-copy">).+?(</div>)',
    r"\1\u00a9 2026 \u7248\u6743\u6240\u6709 \u00b7 \u7075\u70b9\2",
    flags=re.S,
)
text = text.replace("Skill ??", "Skill \u5e02\u573a")
text = text.replace("UI ??", "UI \u8bbe\u8ba1")
text = text.replace("????", "\u52a8\u6548\u8bbe\u8ba1")
text = text.replace("?????", "\u5e73\u9762\u8bbe\u8ba1")
text = text.replace("????", "\u8bbe\u8ba1\u65b9\u5411")
text = text.replace("<div class=\"custom-footer-col-title\">????</div>", "<div class=\"custom-footer-col-title\">\u53d1\u73b0\u5386\u7a0b</div>", 1)
text = text.replace("<div class=\"custom-footer-col-title\">????</div>", "<div class=\"custom-footer-col-title\">\u793e\u4ea4\u5a92\u4f53</div>", 1)
text = text.replace('>???</a>', '>\u5c0f\u7ea2\u4e66</a>', 1)
text = text.replace('>???</a>', '>\u6296\u97f3</a>', 1)
text = text.replace('>???</a>', '>\u516c\u4f17\u53f7</a>', 1)

path.write_text(text, encoding="utf-8")
print("index fixed with unicode")
