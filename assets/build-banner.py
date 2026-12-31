#!/usr/bin/env python3
"""GitHub プロフィール README のヘッダーバナー（1600x400 を2倍の画素数）を作る。

  python3 assets/build-banner.py

スライドの表紙と同じ、水色の地に角丸のガラスを3枚重ねた形を横長に組んだもの。
HTML をヘッドレスの Chrome で描画して PNG に焼く。

SVG のまま README に置くと、文字が閲覧者側のフォントで描画されて崩れる。
Mac の凸版文久見出しゴシックで描画済みの PNG にして、どの環境でも同じ見た目にする。
"""
import pathlib
import subprocess
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1600, 400
# 見た目を変えたらファイル名の番号も上げる。同じ名前だと、古い画像がキャッシュから表示され続ける。
OUT = "banner-v7.png"

WASH = ("radial-gradient(70% 55% at 0% 0%,rgba(125,190,222,.38),transparent 62%),"
        "radial-gradient(60% 60% at 100% 100%,rgba(103,214,232,.50),transparent 64%),"
        "radial-gradient(40% 35% at 70% 100%,rgba(140,190,228,.34),transparent 70%),"
        "radial-gradient(55% 45% at 100% 40%,rgba(178,243,248,.42),transparent 70%),#f3fafc")
# ガラス：中心x, 中心y, 一辺, 傾き（度）, 濃さ
PANES = [(1290, 120, 300, -18, .9), (1130, 268, 200, 12, 1), (1450, 345, 190, -8, 1)]


def panes():
    defs, rects = "", ""
    for i, (cx, cy, s, angle, o) in enumerate(PANES):
        x, y = cx - s / 2, cy - s / 2
        g = f'gradientUnits="userSpaceOnUse" x1="{x}" y1="{y}" x2="{x + s}" y2="{y + s}"'
        defs += (f'<linearGradient id="p{i}" {g}><stop offset="0" stop-color="#fff" stop-opacity="{.8 * o}"/>'
                 f'<stop offset=".5" stop-color="#c8f2f9" stop-opacity="{.42 * o}"/>'
                 f'<stop offset="1" stop-color="#22b8dc" stop-opacity="{.34 * o}"/></linearGradient>'
                 f'<linearGradient id="e{i}" {g}><stop offset="0" stop-color="#fff"/>'
                 '<stop offset=".6" stop-color="#fff" stop-opacity=".25"/>'
                 '<stop offset="1" stop-color="#fff" stop-opacity=".6"/></linearGradient>')
        rects += (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .17}" '
                  f'transform="rotate({angle} {cx} {cy})" fill="url(#p{i})" stroke="url(#e{i})" stroke-width="1.5"/>')
    return f"<defs>{defs}</defs>{rects}"


def build_html():
    return f'''<!DOCTYPE html><meta charset="utf-8"><style>
*{{margin:0}} body{{width:{W}px;height:{H}px;overflow:hidden;background:{WASH}}}
svg{{display:block}} text{{font-family:"Toppan Bunkyu Midashi Gothic","Hiragino Sans",sans-serif}}
</style><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{panes()}
<defs><linearGradient id="line"><stop offset="0" stop-color="#0ea5e9"/><stop offset="1" stop-color="#22d3ee"/></linearGradient></defs>
<text x="106" y="130" font-size="28" letter-spacing="6" fill="#0891b2">MINORU ONDA</text>
<text x="100" y="248" font-size="100" letter-spacing="2" fill="#0d1b24">みのるん</text>
<text x="545" y="244" font-size="38" fill="#3b4c57">@minorun365</text>
<rect x="106" y="282" width="120" height="8" rx="4" fill="url(#line)"/></svg>'''


def main():
    out = pathlib.Path(__file__).resolve().parent / OUT
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "banner.html"
        page.write_text(build_html(), encoding="utf-8")
        subprocess.run([CHROME, "--headless", "--hide-scrollbars", "--force-device-scale-factor=2",
                        f"--user-data-dir={tmp}/profile", f"--window-size={W},{H}",
                        f"--screenshot={out}", page.as_uri()], check=True, capture_output=True)
    print(f"生成: {out.name}（{out.stat().st_size // 1024}KB）")


if __name__ == "__main__":
    main()
