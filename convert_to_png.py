"""SVG → PNG 일괄 변환. Chrome headless로 SVG 렌더링."""
from pathlib import Path
import subprocess
import os
import tempfile

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# SVG 파일별 렌더링 크기 (width, height) — SVG viewBox 사이즈
TARGETS = [
    (ASSETS / "logo.svg",      ASSETS / "logo.png",      640, 240),
    (ASSETS / "thumbnail.svg", ASSETS / "thumbnail.png", 248, 93),
    (ASSETS / "mockups" / "01_dashboard.svg",  ASSETS / "mockups" / "01_dashboard.png",  1280, 800),
    (ASSETS / "mockups" / "02_detail.svg",     ASSETS / "mockups" / "02_detail.png",     1280, 800),
    (ASSETS / "mockups" / "03_order_plan.svg", ASSETS / "mockups" / "03_order_plan.png", 1280, 800),
    (ASSETS / "mockups" / "04_profile.svg",    ASSETS / "mockups" / "04_profile.png",    1280, 800),
    (ASSETS / "mockups" / "05_alert.svg",      ASSETS / "mockups" / "05_alert.png",      1280, 800),
]


def svg_to_png(svg: Path, png: Path, w: int, h: int):
    # Chrome 옵션: headless 모드로 SVG 파일을 직접 열고 screenshot
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={w},{h}",
        "--default-background-color=00000000",  # 투명
        "--hide-scrollbars",
        f"--screenshot={png}",
        svg.absolute().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if not png.exists() or png.stat().st_size < 100:
        print(f"  [FAIL] {svg.name}: stdout={res.stdout[:200]}, stderr={res.stderr[:200]}")
        return False
    return True


for svg, png, w, h in TARGETS:
    if svg_to_png(svg, png, w, h):
        kb = png.stat().st_size / 1024
        print(f"  {svg.name:30s} -> {png.relative_to(ROOT)}  ({w}x{h}, {kb:.0f} KB)")
