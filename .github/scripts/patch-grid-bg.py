from pathlib import Path
import re

dark = Path("assets/contrib/grid-dark.svg")
t = dark.read_text(encoding="utf-8")
t = re.sub(
    r'(<rect width="1200" height="352" fill=")#[0-9A-Fa-f]{6}("/>)',
    r"\1#0D1117\2",
    t,
    count=1,
)
t = re.sub(
    r'(<rect x="\.5" y="\.5" width="1199" height="351" rx="20" fill="none" stroke=")#[0-9A-Fa-f]{6}(")([^>]*>)',
    r'\1#0D1117\2 stroke-opacity="0"\3',
    t,
    count=1,
)
dark.write_text(t, encoding="utf-8")

light = Path("assets/contrib/grid-light.svg")
t = light.read_text(encoding="utf-8")
t = t.replace('stroke-opacity="0" stroke-opacity=".7"', 'stroke-opacity=".7"')
t = re.sub(
    r'(<rect width="1200" height="352" fill=")#[0-9A-Fa-f]{6}("/>)',
    r"\1#FFFFFF\2",
    t,
    count=1,
)
t = re.sub(
    r'(<rect x="\.5" y="\.5" width="1199" height="351" rx="20" fill="none" stroke=")#[0-9A-Fa-f]{6}(")([^>]*>)',
    r'\1#FFFFFF\2 stroke-opacity="0"\3',
    t,
    count=1,
)
light.write_text(t, encoding="utf-8")

for p in (dark, light):
    tt = p.read_text(encoding="utf-8")
    print("====", p.name)
    for m in re.finditer(r"<rect[^>]*>", tt):
        s = m.group(0)
        if 'width="1200"' in s or 'x=".5"' in s:
            print(s)
