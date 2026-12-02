import sys, os, json, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import st, INK, FONT, mini_person
import scenes as S

def ic_try():
    return (f'<path d="M 50 -50 A 70 70 0 1 0 70 10" fill="none" {st(14)}/>'
            f'<path d="M 30 -76 L 62 -50 L 28 -26" fill="none" {st(14)}/>'
            f'<path d="M 50 -50 A 70 70 0 1 0 70 10" fill="none" stroke="#3a86d9" stroke-width="6" stroke-linecap="round"/>')

def no_sign():
    return ('<circle cx="0" cy="0" r="82" fill="none" stroke="#d62828" stroke-width="16"/>'
            '<line x1="-58" y1="-58" x2="58" y2="58" stroke="#d62828" stroke-width="16"/>')

def ic_donttouch():
    hand = (f'<g transform="translate(0,6)"><rect x="-32" y="-8" width="64" height="56" rx="18" fill="#f0c9a3" {st(5)}/>'
            f'<rect x="-32" y="-48" width="14" height="50" rx="7" fill="#f0c9a3" {st(5)}/><rect x="-15" y="-58" width="14" height="60" rx="7" fill="#f0c9a3" {st(5)}/>'
            f'<rect x="2" y="-56" width="14" height="58" rx="7" fill="#f0c9a3" {st(5)}/><rect x="19" y="-46" width="14" height="48" rx="7" fill="#f0c9a3" {st(5)}/></g>')
    return hand + no_sign()

def runner(col="#2bb3a3"):
    return (f'<g fill="none" {st(12)}><circle cx="-6" cy="-62" r="18" fill="{col}"/>'
            '<path d="M -10 -40 L -20 10 M -16 -26 L 20 -12 M -16 -26 L -44 -6 M -20 10 L 10 30 L 4 62 M -20 10 L -40 44 L -64 40"/></g>')

def ic_getaway():
    return (f'<g transform="translate(-24,0)">' + runner() + '</g>' +
            f'<path d="M 30 0 L 88 0 M 70 -18 L 90 0 L 70 18" fill="none" {st(10)}/>')

def ic_call911():
    return (f'<rect x="-48" y="-84" width="96" height="168" rx="18" fill="{INK}"/>'
            f'<rect x="-38" y="-66" width="76" height="120" rx="6" fill="#ffffff"/>'
            f'<text x="0" y="8" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="40" fill="#d62828">911</text>'
            f'<circle cx="0" cy="70" r="7" fill="#ffffff"/>')

def ic_keepplaying():
    return (f'<circle cx="-30" cy="20" r="48" fill="#e63946" {st()}/>'
            f'<path d="M -70 6 Q -30 30 10 6 M -70 36 Q -30 16 10 36" fill="none" stroke="#ffffff" stroke-width="7"/>'
            f'<rect x="30" y="-10" width="50" height="50" fill="#3a86d9" {st(5)}/><rect x="40" y="-60" width="40" height="50" fill="#f2a541" {st(5)}/>')

def ic_sayno():
    return (mini_person(-40, 80, 0.9, "#2bb3a3") +
            f'<path d="M 0 -96 L 92 -96 Q 102 -96 102 -86 L 102 -30 Q 102 -20 92 -20 L 34 -20 L 18 -2 L 20 -20 L 0 -20 Q -10 -20 -10 -30 L -10 -86 Q -10 -96 0 -96 Z" fill="#ffffff" {st()}/>'
            f'<text x="46" y="-42" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="44" fill="#d62828">NO</text>')

def ic_dontopen():
    return (f'<rect x="-46" y="-74" width="92" height="148" fill="#7a4b2c" {st()}/><circle cx="28" cy="4" r="8" fill="#ffd34d" {st(4)}/>' + no_sign())

def ic_stay():
    return (mini_person(0, 40, 1.0, "#2bb3a3") +
            f'<path d="M -70 64 L 70 64" {st(10)}/><path d="M -60 80 l 20 0 M 40 80 l 20 0" {st(8)}/>')

def ic_getout():
    return (f'<path d="M -86 -10 L -30 -64 L 26 -10 L 26 70 L -86 70 Z" fill="#f7c873" {st()}/>'
            f'<rect x="-48" y="14" width="36" height="56" fill="#7a4b2c" {st(5)}/>'
            f'<path d="M 8 30 L 86 30 M 66 10 L 88 30 L 66 50" fill="none" {st(12)}/>')

def ic_quiet():
    return (f'<circle cx="0" cy="0" r="70" fill="#f1c7a3" {st()}/><circle cx="-24" cy="-14" r="7" fill="{INK}"/><circle cx="24" cy="-14" r="7" fill="{INK}"/>'
            f'<path d="M -20 30 L 20 30" {st(6)}/><rect x="-7" y="0" width="14" height="70" rx="7" fill="#f1c7a3" {st(5)}/>')

def ic_stepback():
    return (mini_person(30, 70, 0.95, "#2bb3a3") +
            f'<path d="M -20 -60 L -90 -60 M -70 -80 L -92 -60 L -70 -40" fill="none" {st(10)}/>')

def ic_standstill():
    return (mini_person(0, 60, 1.05, "#2bb3a3") +
            f'<path d="M -70 -60 l 0 40 M 70 -60 l 0 40" {st(8)}/>'
            f'<path d="M -64 76 L 64 76" {st(10)}/>')

def ic_tellworker():
    return (mini_person(-38, 70, 0.75, "#2bb3a3") + mini_person(42, 70, 1.0, "#e63946", skin="#6e4428", hair="#120c09") +
            f'<rect x="28" y="2" width="28" height="18" rx="4" fill="#ffffff" {st(3)}/>'
            f'<path d="M -88 -80 L -10 -80 Q 0 -80 0 -70 L 0 -40 Q 0 -30 -10 -30 L -50 -30 L -64 -14 L -62 -30 L -88 -30 Q -98 -30 -98 -40 L -98 -70 Q -98 -80 -88 -80 Z" fill="#ffffff" {st()}/>'
            f'<circle cx="-70" cy="-55" r="5" fill="{INK}"/><circle cx="-50" cy="-55" r="5" fill="{INK}"/><circle cx="-30" cy="-55" r="5" fill="{INK}"/>')

def ic_dontpet():
    return f'<g transform="translate(-14,40) scale(0.7)">' + S.dog(0, 0, 1.0) + '</g>' + no_sign()

def ic_walkaround():
    return (f'<ellipse cx="0" cy="40" rx="60" ry="20" fill="#bfe3f5" {st(5)}/>'
            f'<path d="M -80 40 C -80 -50, 80 -50, 80 40" fill="none" {st(10)} stroke-dasharray="2 20"/>'
            f'<path d="M 64 22 L 80 44 L 96 22" fill="none" {st(10)}/>')

def ic_noclimb():
    return (f'<rect x="-40" y="-20" width="80" height="16" rx="4" fill="#c98b52" {st(5)}/>'
            f'<path d="M -30 -4 L -40 70 M 30 -4 L 40 70 M -34 34 L 34 34" fill="none" {st(8)}/>'
            f'<path d="M -16 -20 L -16 -60 L 16 -60 L 16 -20" fill="none" {st(8)}/>' + no_sign())

ICONS = {
    "noclimb": ic_noclimb,
    "ok": lib.ic_ok, "ask": lib.ic_ask, "try": ic_try, "clean": lib.ic_clean, "stop": lib.ic_stop,
    "look": lib.ic_look, "stayout": lib.ic_stayout, "tell": lib.ic_tell, "getaway": ic_getaway,
    "donttouch": ic_donttouch, "dontopen": ic_dontopen, "getout": ic_getout, "call911": ic_call911,
    "sayno": ic_sayno, "stay": ic_stay, "quiet": ic_quiet, "follow": lib.ic_follow, "lineup": lib.ic_lineup,
    "outside": lib.ic_outside, "keepplaying": ic_keepplaying, "stepback": ic_stepback,
    "standstill": ic_standstill, "tellworker": ic_tellworker, "dontpet": ic_dontpet, "walkaround": ic_walkaround,
}

DEFAULT_STEPS = {
    "little": [("ok", "It's OK"), ("try", "Try again"), ("ask", "“Can you help me?”")],
    "uhoh": [("stop", "Stop"), ("donttouch", "Don't touch"), ("tell", "Tell a grown-up")],
    "big": [("stop", "Stop"), ("getaway", "Get away"), ("tell", "Get a grown-up now")],
}
TELL_T = ("tell", "Tell the teacher")
FIRE_STEPS = [("stop", "Stop and listen"), ("lineup", "Line up"), ("follow", "Follow the teacher"), ("outside", "Go outside")]

# id: (answer, accept-extra, steps or None, answer when 911 is off)
META = {
    "h01": ("ask", ["try"], [("ok", "It's OK"), ("ask", "“Can you help me?”"), ("clean", "Clean it up")], None),
    "h02": ("ask", [], [("ok", "It's OK"), ("noclimb", "Don't climb"), ("ask", "“Can you help me reach it?”")], None),
    "h03": ("ask", [], [("ok", "It's OK"), ("ask", "“Can you fix it?”")], None),
    "h04": ("ask", ["try"], None, None),
    "h05": ("donttouch", [], None, None),
    "h06": ("donttouch", [], None, None),
    "h07": ("tell", [], [("stop", "Stop"), ("dontopen", "Don't open the door"), ("tell", "Tell a grown-up")], None),
    "h08": ("tell", [], [("stop", "Stop and listen"), ("tell", "Tell a grown-up")], None),
    "h09": ("getaway", [], [("getout", "Get out"), ("tell", "Get a grown-up"), ("call911", "No grown-up? Call 911")], None),
    "h10": ("getaway", [], None, None),
    "h11": ("tell", [], [("donttouch", "Don't touch"), ("stepback", "Step back"), ("tell", "Get a grown-up now")], None),
    "h12": ("call911", ["tell"], [("stop", "Stop"), ("tell", "Get another grown-up"), ("call911", "Call 911")], "tell"),
    "s01": ("ask", [], [("ok", "It's OK"), ("ask", "“Can I have a new one?”")], None),
    "s02": ("ask", [], [("ok", "It's OK"), ("ask", "“Can you help me find it?”")], None),
    "s03": ("ask", ["try"], None, None),
    "s04": ("ask", [], [("ok", "It's OK"), ("ask", "“Can you help me?”")], None),
    "s05": ("tell", [], [("stop", "Stop"), ("stay", "Stay inside"), TELL_T], None),
    "s06": ("tell", [], [("stop", "Stop"), TELL_T], None),
    "s07": ("tell", [], [("stop", "Stop"), ("walkaround", "Walk around it"), TELL_T], None),
    "s08": ("donttouch", [], [("stop", "Stop"), ("donttouch", "Don't touch"), TELL_T], None),
    "s09": ("follow", [], FIRE_STEPS, None),
    "s10": ("follow", [], FIRE_STEPS, None),
    "s11": ("tell", [], [("stop", "Stop"), ("tell", "Get a grown-up now")], None),
    "s12": ("follow", [], [("quiet", "Be quiet"), ("follow", "Follow the teacher"), ("standstill", "Stay still")], None),
    "c01": ("ask", [], [("ok", "It's OK"), ("ask", "“Can you help me?”")], None),
    "c02": ("ask", ["try"], [("ok", "It's OK"), ("try", "Try to tie it"), ("ask", "“Can you help me?”")], None),
    "c03": ("ask", [], [("ok", "It's OK"), ("ask", "“Can you help me?”")], None),
    "c04": ("ask", [], [("ok", "It's OK"), ("noclimb", "Don't climb"), ("ask", "“Can you help me get it?”")], None),
    "c05": ("stop", [], [("standstill", "Stand still"), ("dontpet", "Don't pet"), ("tell", "Tell a grown-up")], None),
    "c06": ("donttouch", [], None, None),
    "c07": ("donttouch", [], None, None),
    "c08": ("getaway", ["tell"], [("sayno", "Say no"), ("getaway", "Walk away"), ("tell", "Tell a grown-up")], None),
    "c09": ("stop", [], [("stop", "Stop at the curb"), ("look", "Look for cars"), ("stayout", "Stay out of the road"), ("tell", "Tell a grown-up")], None),
    "c10": ("stop", [], [("stop", "Stop"), ("stay", "Stay where you are"), ("tellworker", "Tell a worker")], None),
    "c11": ("getaway", [], [("stop", "Stop"), ("getaway", "Move out of the way"), ("stay", "Stay by your grown-up")], None),
    "c12": ("getaway", [], [("sayno", "Say no"), ("getaway", "Run away"), ("tell", "Tell a grown-up")], None),
}

CHOICES = {
    "ask": "Ask for help", "try": "Try again", "stop": "Stop", "donttouch": "Don't touch",
    "tell": "Tell a grown-up", "getaway": "Get away", "follow": "Follow the teacher",
    "call911": "Call 911", "keepplaying": "Keep playing",
}

def clean(svg):
    svg = re.sub(r'\s+', ' ', svg)
    return svg.replace(' width="1200" height="800"', '', 1)

def icon_svg(fn):
    return clean(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-105 -105 210 210">{fn()}</svg>')

if __name__ == "__main__":
    out = sys.argv[1]
    data = {"version": 1, "scenes": [], "icons": {}, "choices": CHOICES}
    used = set(CHOICES)
    for setting, lst in S.ALL:
        for sid, title, size, fn in lst:
            body, (cx, cy, r) = fn()
            ans, extra, steps, no911 = META[sid]
            steps = steps or DEFAULT_STEPS[size]
            used.update(k for k, _ in steps)
            data["scenes"].append({
                "id": sid, "setting": setting, "size": size, "title": title,
                "hazard": {"cx": cx, "cy": cy, "r": r},
                "answer": ans, "accept": [ans] + extra, "answerNo911": no911,
                "steps": [{"icon": k, "label": l} for k, l in steps],
                "svg": clean(S.wrap(body)),
            })
    for k in sorted(used):
        data["icons"][k] = icon_svg(ICONS[k])
    json.dump(data, open(out, "w"), ensure_ascii=False, separators=(",", ":"))
    print(len(data["scenes"]), "scenes", len(data["icons"]), "icons", os.path.getsize(out), "bytes")
