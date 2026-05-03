import re
from pathlib import Path

p = Path("index.html")
t = p.read_text(encoding="utf-8", errors="ignore")

pat = r'<div class="u-font-mono u-text-transform-uppercase">\s*\?\?\s*</div>'
repls = [
    '<div class="u-font-mono u-text-transform-uppercase">\n                        日期\n                      </div>',
    '<div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>',
    '<div class="u-font-mono u-text-transform-uppercase">\n                        日期\n                      </div>',
    '<div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>',
    '<div class="u-font-mono u-text-transform-uppercase">\n                        日期\n                      </div>',
    '<div class="u-font-mono u-text-transform-uppercase">\n                        分类\n                      </div>',
]

it = iter(repls)
t = re.sub(pat, lambda _: next(it), t, count=6)
t = t.replace('>\n                        ??\n                      </div>', '>\n                        设计\n                      </div>', 3)
t = t.replace('aria-label="??"', 'aria-label="首页"')
t = t.replace('aria-label="D.Port ?DESIGN PORTFOLIO"', 'aria-label="D.PORT DESIGN PORTFOLIO"')
t = t.replace('精项?', '精选项目')
t = t.replace('UI 设计计系统升级', 'UI 设计系统升级')
t = t.replace('P26 设计方向', '2026 设计方向')

p.write_text(t, encoding="utf-8")
print("index labels finalized")
