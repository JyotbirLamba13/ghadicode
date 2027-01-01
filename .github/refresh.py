"""Refresh the counts in README.md from the live About page on ghadicode.com."""
import datetime, html, re, sys, urllib.request

URL = "https://ghadicode.com/about"
LABELS = {"brands": "Indian brands", "watches": "watches indexed", "stories": "Journal stories"}

page = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "readme-refresh"}), timeout=30).read().decode()
page = re.sub(r"(?s)<(script|style).*?</\1>", " ", page)
text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
readme = open("README.md", encoding="utf-8").read()


def put(text_, key, value):
    return re.sub(rf"<!--{key}-->.*?<!--/{key}-->", f"<!--{key}-->{value}<!--/{key}-->", text_)


for key, label in LABELS.items():
    old = re.search(rf"<!--{key}-->(\d+)<!--/{key}-->", readme)
    if not old:
        continue  # this README doesn't show that count
    new = re.search(rf"(\d+) {label}", text)
    if not new:
        sys.exit(f"'{label}' not found on {URL}; README left as it was")
    if int(new[1]) < int(old[1]) * 0.7:
        sys.exit(f"{key} fell from {old[1]} to {new[1]}; looks wrong, README left as it was")
    readme = put(readme, key, new[1])

month = datetime.date.today().strftime("%B %Y")
readme = put(readme, "checked", month)
open("README.md", "w", encoding="utf-8").write(readme)

# One small change a month stops GitHub pausing the schedule after 60 quiet days.
open(".github/last-checked.txt", "w").write(month + "\n")
