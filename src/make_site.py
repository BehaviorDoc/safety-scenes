"""Build the standalone web version (index.html) from the Claude page (page.html).

page.html is the page exactly as published to Claude: a body fragment with no
<!doctype> or <head>, because Claude wraps it. A plain web host serves files
as-is, so index.html gets a real document head: charset, viewport, the
home-screen app tags and the web app manifest.

Usage:  python3 src/make_site.py            (run from the repository root)
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
page = open(os.path.join(ROOT, "page.html"), encoding="utf-8").read()

# Lines before the first <style> are head material (title, font links, Claude-only tags).
cut = page.index("<style>")
head_bits, body = page[:cut], page[cut:]
keep = []
for line in head_bits.splitlines():
    line = line.strip()
    if not line or "artifact-thumbnail" in line or "claude:" in line:
        continue
    keep.append(line)

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Teach learners to spot a hazard, size it (little deal, uh-oh, big deal) and know what to do. 36 scenes at home, school and in the community.">
<meta name="theme-color" content="#2bb3a3">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Safety Scenes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta property="og:title" content="Safety Scenes">
<meta property="og:image" content="thumb.png">
"""

out = HEAD + "\n".join(keep) + "\n</head>\n<body>\n" + body.rstrip() + "\n</body>\n</html>\n"
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
print("index.html", len(out), "bytes")
