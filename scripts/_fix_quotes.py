from pathlib import Path

p = Path(__file__).with_name("finalize_index_home.py")
lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
out: list[str] = []
i = 0
while i < len(lines):
    line = lines[i]
    if "data-cta-text" in line and "与中后台控制台" in line and line.rstrip().endswith('"""'):
        out.append('                    data-cta-text="UI 与中后台控制台"\n')
        out.append('"""\n')
        i += 1
        continue
    out.append(line)
    i += 1
p.write_text("".join(out), encoding="utf-8")
print("done")
