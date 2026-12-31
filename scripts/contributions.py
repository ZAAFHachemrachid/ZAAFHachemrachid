"""Draw the public contribution calendar in orange, taking turns with the initials ZHR.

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

INITIALS = [
    "######### ######### .....###. ...###... .###..... ######### #########",
    "###...### ###...### ###...### ######### ###...### ###...### ###...###",
    "########. ###...### ###...### ########. ###.##... ###..###. ###...###",
]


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


def delay(col, row):
    """Grains land column by column, bottom row first. Both pictures share this timing."""
    return col * 22 + (6 - row) * 70 + (col * 37 + row * 91) % 120


def draw(days, total, c):
    lv = c["lv"]
    dates = sorted(datetime.date.fromisoformat(d) for d in days)
    start = dates[0] - datetime.timedelta(days=(dates[0].weekday() + 1) % 7)

    def cell(col, row, fill="", timed=True):
        style = f' style="animation-delay:{delay(col, row)}ms"' if timed else ""
        color = f' fill="{fill}"' if fill else ""
        return f'<rect x="{20 + col * 16.2:.1f}" y="{74 + row * 16.2:.1f}" width="13" height="13"{color}{style}/>'

    empty, real, months, last = [], [], [], None
    for d in dates:
        col, row = divmod((d - start).days, 7)
        level = days[d.isoformat()]
        empty.append(cell(col, row, timed=False))
        if level:
            real.append(cell(col, row, lv[level]))
        if d.day <= 7 and row == 0 and d.month != last:
            last = d.month
            months.append(f'<text x="{20 + col * 16.2:.1f}" y="64" class="m">{d:%b}</text>')
    initials = [
        cell(10 + n * 12 + i, row, lv[2 + (i * 5 + row * 3 + n) % 7 % 3])
        for n, letter in enumerate(INITIALS)
        for row, line in enumerate(letter.split())
        for i, dot in enumerate(line)
        if dot == "#"
    ]
    key = "".join(f'<rect x="{758 + i * 17}" y="198" width="13" height="13" fill="{v}"/>' for i, v in enumerate(lv))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 222" role="img" aria-labelledby="t">
<title id="t">{total} contributions in the last year, taking turns with the initials ZHR</title>
<style>text{{font-family:{FONT};fill:{c["mut"]};font-size:15px}}.h{{fill:{c["ink"]};font-size:21px;font-weight:600}}.m{{font-size:14px}}
.real rect{{animation:real 16s infinite backwards}}.zhr rect{{opacity:0;animation:zhr 16s infinite backwards}}
.rt{{animation:rt 16s .6s infinite backwards}}.zt{{opacity:0;animation:zt 16s .6s infinite backwards}}
rect{{animation-timing-function:cubic-bezier(.5,0,.8,.6)!important}}
@keyframes real{{0%{{transform:translateY(-130px);opacity:0}}4%,52%{{transform:none;opacity:1}}57%,100%{{transform:translateY(130px);opacity:0}}}}
@keyframes zhr{{0%,59%{{transform:translateY(-130px);opacity:0}}63%,93%{{transform:none;opacity:1}}98%,100%{{transform:translateY(130px);opacity:0}}}}
@keyframes rt{{0%{{opacity:0}}3%,55%{{opacity:1}}58%,100%{{opacity:0}}}}
@keyframes zt{{0%,59%{{opacity:0}}62%,95%{{opacity:1}}98%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<g class="rt"><text x="20" y="32" class="h">{total} contributions in the last year</text>{"".join(months)}
<text x="20" y="210">Updated {dates[-1]:%d %b %Y}</text><text x="718" y="210">Less</text>{key}<text x="848" y="210">More</text></g>
<g class="zt"><text x="20" y="32" class="h">ZHR</text><text x="20" y="210">My initials, drawn in sand</text></g>
<g fill="{lv[0]}">{"".join(empty)}</g><g class="real">{"".join(real)}</g><g class="zhr">{"".join(initials)}</g>
</svg>
"""


if __name__ == "__main__":
    user, out = sys.argv[1:3]
    days, total = fetch(user)
    os.makedirs(out, exist_ok=True)
    for name, colors in THEMES.items():
        with open(f"{out}/activity-{name}.svg", "w") as f:
            f.write(draw(days, total, colors))
    print(f"{len(days)} days, {total} contributions")
