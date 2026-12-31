"""Draw the public GitHub contribution calendar in orange, for dark and light themes.

Usage: python3 scripts/contributions.py USER OUT_DIR
Reads the public calendar page, so private work is never exposed.
"""
import datetime
import os
import re
import sys
import urllib.request

THEMES = {
    "dark": dict(ink="#faf7f2", mut="#b8aca0", lv=["#2a221d", "#6b3a1c", "#b0561f", "#f07f2e", "#ffc07a"]),
    "light": dict(ink="#1d1815", mut="#665a50", lv=["#f0e6db", "#ffd3a8", "#ff9d55", "#d9570b", "#8a3a04"]),
}
FONT = '-apple-system,"Segoe UI",Ubuntu,"Noto Sans",Helvetica,Arial,sans-serif'


def fetch(user):
    req = urllib.request.Request(
        f"https://github.com/users/{user}/contributions", headers={"User-Agent": "profile-readme"}
    )
    page = urllib.request.urlopen(req, timeout=30).read().decode()
    days = {}
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", page):
        date = re.search(r'data-date="([\d-]+)"', tag)[1]
        days[date] = int(re.search(r'data-level="(\d)"', tag)[1])
    total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", page)
    if len(days) < 360 or not total:
        sys.exit("Could not read the calendar; keeping the previous image.")
    return days, total[1]


def draw(days, total, c):
    dates = sorted(datetime.date.fromisoformat(d) for d in days)
    start = dates[0] - datetime.timedelta(days=(dates[0].weekday() + 1) % 7)
    cells, months, last = [], [], None
    for d in dates:
        n = (d - start).days
        x, y = 20 + (n // 7) * 16.2, 74 + (n % 7) * 16.2
        cells.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="13" height="13" fill="{c["lv"][days[d.isoformat()]]}"'
            f' style="animation-delay:{n // 7 * 25}ms"/>'
        )
        if d.day <= 7 and d.weekday() == 6 and d.month != last:
            last = d.month
            months.append(f'<text x="{x:.1f}" y="64" class="m">{d:%b}</text>')
    key = "".join(f'<rect x="{758 + i * 17}" y="198" width="13" height="13" fill="{v}"/>' for i, v in enumerate(c["lv"]))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 222" role="img" aria-labelledby="t">
<title id="t">{total} contributions in the last year</title>
<style>text{{font-family:{FONT};fill:{c["mut"]};font-size:15px}}.h{{fill:{c["ink"]};font-size:21px;font-weight:600}}.m{{font-size:14px}}
.g rect{{animation:in .5s backwards ease-out}}@keyframes in{{from{{opacity:0;transform:translateY(-14px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<text x="20" y="32" class="h">{total} contributions in the last year</text>
{"".join(months)}<g class="g">{"".join(cells)}</g>
<text x="20" y="210">Updated {dates[-1]:%d %b %Y}</text><text x="718" y="210">Less</text>{key}<text x="848" y="210">More</text>
</svg>
"""


if __name__ == "__main__":
    user, out = sys.argv[1:3]
    days, total = fetch(user)
    os.makedirs(out, exist_ok=True)
    for name, colors in THEMES.items():
        with open(f"{out}/contributions-{name}.svg", "w") as f:
            f.write(draw(days, total, colors))
    print(f"{len(days)} days, {total} contributions")
