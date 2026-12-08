from pathlib import Path
import re


def patch(path: Path, panel: str, border: str) -> None:
    if not path.exists():
        return
    t = path.read_text(encoding="utf-8")
    t = re.sub(
        r'(<rect width="1200" height="352" fill=")#[0-9A-Fa-f]{6}("/>)',
        rf"\1{panel}\2",
        t,
        count=1,
    )
    t = re.sub(
        r'(<rect x="\.5" y="\.5" width="1199" height="351" rx="20" fill="none" stroke=")#[0-9A-Fa-f]{6}"[^>]*>',
        rf'<rect x=".5" y=".5" width="1199" height="351" rx="20" fill="none" stroke="{border}" stroke-opacity="0"/>',
        t,
        count=1,
    )
    path.write_text(t, encoding="utf-8")
    print(f"patched {path} -> panel {panel}")


patch(Path("assets/contrib/grid-dark.svg"), "#0D1117", "#0D1117")
patch(Path("assets/contrib/grid-light.svg"), "#FFFFFF", "#FFFFFF")
