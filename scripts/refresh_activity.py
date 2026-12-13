"""Refresh chart from GitHub's public contribution calendar; fail closed."""
import calendar
import datetime as dt
import html
import math
import pathlib
import urllib.request
from html.parser import HTMLParser

class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.tooltips = {}
        self.active = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and a.get("data-date") and a.get("id"):
            self.days[a["data-date"]] = a["id"]
        if tag == "tool-tip" and a.get("for"):
            self.active = a["for"]
    def handle_data(self, data):
        if self.active:
            self.tooltips[self.active] = self.tooltips.get(self.active, "") + data
    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.active = None

def counts(source, today):
    import re
    p = CalendarParser()
    p.feed(source)
    totals = [0]*12
    day = today.replace(month=1, day=1)
    while day <= today:
        key = day.isoformat()
        tip = p.tooltips.get(p.days.get(key), "").strip()
        match = re.match(r"^(No|[\d,]+) contributions?\b", tip, re.I)
        if not match:
            raise ValueError("Missing or invalid calendar day: " + key)
        totals[day.month-1] += 0 if match[1].lower()=="no" else int(match[1].replace(",",""))
        day += dt.timedelta(days=1)
    return totals

def render(values, today):
    top = max(100, math.ceil(max(values)/100)*100)
    total = sum(values)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="222" viewBox="0 0 720 222" role="img" aria-labelledby="title description"><title id="title">{today.year} GitHub contributions</title><desc id="description">Public profile calendar through {today.isoformat()}: {total:,} contributions. Monthly counts: {html.escape(str(values))}.</desc>',
    '<rect x=".5" y=".5" width="719" height="221" rx="12" fill="#16181b" stroke="#644b39"/><path d="M22 22h3v29h-3z" fill="#dc9a67"/><g font-family="system-ui, Segoe UI, sans-serif">',
    f'<text x="36" y="43" fill="#f6efe9" font-size="25" font-weight="700">GitHub contributions</text><text x="682" y="43" text-anchor="end" fill="#f2bc8c" font-size="24" font-weight="700">{total:,}</text>']
    for v,y in [(top,76),(top/2,121),(0,166)]:
        parts.append(f'<path d="M52 {y}H686" stroke="#4a403a"/><text x="45" y="{y+4}" text-anchor="end" fill="#d5c8bf" font-size="11">{v:,.0f}</text>')
    for i,v in enumerate(values):
        x=79+i*54
        h=90*v/top
        label=calendar.month_abbr[i+1]+("*" if i+1==today.month else "")
        parts.append(f'<g text-anchor="middle" font-size="13"><title>{label}: {v} contributions</title><rect x="{x-13}" y="{166-h:.2f}" width="26" height="{h:.2f}" rx="2" fill="#c68350"/><text x="{x}" y="{161-h:.2f}" fill="#f1dfce">{v if i+1<=today.month else "—"}</text><text x="{x}" y="187" fill="#d5c8bf">{label}</text></g>')
    parts.append(f'<text x="36" y="207" fill="#d5c8bf" font-size="12">Public profile · through {today.isoformat()} UTC · *partial month</text></g></svg>')
    return "\n".join(parts)+"\n"

def main():
    # Use yesterday UTC so the current incomplete day cannot be misrepresented.
    today = dt.datetime.now(dt.timezone.utc).date()-dt.timedelta(days=1)
    url = f"https://github.com/users/scott-renny/contributions?from={today.year}-01-01&to={today.isoformat()}"
    req = urllib.request.Request(url, headers={"User-Agent":"DARKSTAR contribution chart"})
    with urllib.request.urlopen(req, timeout=30) as response:
        source = response.read().decode("utf-8")
    values = counts(source,today)
    svg = render(values,today)
    import xml.etree.ElementTree as ET
    ET.fromstring(svg)
    pathlib.Path("assets/darkstar-activity.svg").write_text(svg,encoding="utf-8")

if __name__ == "__main__":
    main()
