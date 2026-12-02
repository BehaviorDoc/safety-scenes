import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import person, tree, house, st, INK, FONT, alarm, mini_person

W, H = 1200, 800

def wrap(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>{body}</svg>')

# lib fronts call lib.svg; return just the inner body
lib.svg = lambda body, bg="#ffffff": f'<rect width="{W}" height="{H}" fill="{bg}"/>' + body

# palette
SK = ["#a86b45", "#f1c7a3", "#6e4428", "#e0ac7e", "#8d5a3b"]
HR = ["#2b1d16", "#6b3e1f", "#120c09", "#d9a441"]
ME = dict(skin="#a86b45", hair="#2b1d16", shirt="#2bb3a3", pants="#2f4a7a")  # the learner, always teal

def kid(x, y=770, s=0.95, **kw):
    a = dict(ME); a.update(kw)
    return person(x, y, s, **a)

def room(wall="#fdf1d8", floor="#e6cfa8", fy=620):
    return (f'<rect width="{W}" height="{fy}" fill="{wall}"/>'
            f'<rect y="{fy}" width="{W}" height="{H-fy}" fill="{floor}"/>'
            f'<line x1="0" y1="{fy}" x2="{W}" y2="{fy}" {st()}/>')

def window(x, y, w=240, h=180, sky="#cfe9f7"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}" {st()}/>'
            f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" {st()}/>'
            f'<line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" {st()}/>')

def outdoors(horizon=430, sky="#cfe9f7", grass="#9fd27b", sun=True):
    s = f'<rect width="{W}" height="{horizon}" fill="{sky}"/><rect y="{horizon}" width="{W}" height="{H-horizon}" fill="{grass}"/>'
    if sun:
        s += f'<circle cx="1090" cy="90" r="44" fill="#ffd34d" {st()}/>'
    return s

def counter(x0, x1, top=470, fy=620, wood="#b9d3e8"):
    s = f'<rect x="{x0}" y="{top+16}" width="{x1-x0}" height="{fy-top-16}" fill="{wood}" {st()}/>'
    n = max(1, int((x1 - x0) // 170))
    w = (x1 - x0) / n
    for i in range(n):
        cx = x0 + w * i
        s += f'<rect x="{cx+14:.0f}" y="{top+34}" width="{w-28:.0f}" height="{fy-top-54}" rx="6" fill="none" stroke="{INK}" stroke-width="4"/>'
        s += f'<line x1="{cx+w-40:.0f}" y1="{top+60}" x2="{cx+w-40:.0f}" y2="{top+90}" {st(6)}/>'
    s += f'<rect x="{x0-12}" y="{top}" width="{x1-x0+24}" height="22" rx="6" fill="#e9ecf1" {st()}/>'
    return s

def couch(x, y=620, w=360, col="#7c9cd6"):
    return (f'<rect x="{x}" y="{y-150}" width="{w}" height="80" rx="24" fill="{col}" {st()}/>'
            f'<rect x="{x-20}" y="{y-90}" width="{w+40}" height="70" rx="20" fill="{col}" {st()}/>'
            f'<rect x="{x-40}" y="{y-130}" width="50" height="110" rx="20" fill="{col}" {st()}/>'
            f'<rect x="{x+w-10}" y="{y-130}" width="50" height="110" rx="20" fill="{col}" {st()}/>'
            f'<rect x="{x}" y="{y-20}" width="16" height="20" fill="{INK}"/><rect x="{x+w-16}" y="{y-20}" width="16" height="20" fill="{INK}"/>')

def flame(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M -60 0 C -80 -40, -50 -70, -40 -110 C -20 -80, -10 -90, -6 -140 C 20 -110, 30 -90, 34 -120 C 60 -80, 80 -40, 60 0 Z" fill="#ff7a1a" {st()}/>'
            f'<path d="M -30 0 C -40 -30, -20 -50, -14 -70 C 0 -50, 10 -60, 14 -80 C 34 -50, 40 -26, 30 0 Z" fill="#ffd34d"/></g>')

def smoke(x, y, s=1.0, col="#9aa1ab"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{col}" {st(5)}>'
            '<circle cx="0" cy="0" r="50"/><circle cx="50" cy="-30" r="60"/><circle cx="110" cy="-10" r="48"/>'
            '<circle cx="60" cy="20" r="44"/></g>')

def table(x0, x1, top=520, fy=740, wood="#c98b52"):
    return (f'<rect x="{x0+40}" y="{top}" width="30" height="{fy-top}" fill="#a56d3c" {st()}/>'
            f'<rect x="{x1-70}" y="{top}" width="30" height="{fy-top}" fill="#a56d3c" {st()}/>'
            f'<rect x="{x0}" y="{top-20}" width="{x1-x0}" height="40" rx="10" fill="{wood}" {st()}/>')

def lying(x, y, s=0.9, **kw):
    """Figure lying on the floor, feet at x, head toward the left."""
    return f'<g transform="rotate(-90 {x} {y})">' + person(x, y, s, **kw) + '</g>'

def tears(x, y):
    return (f'<path d="M {x} {y} q -8 14 0 20 q 8 -6 0 -20 Z" fill="#5fb7ef" {st(3)}/>'
            f'<path d="M {x+46} {y+6} q -8 14 0 20 q 8 -6 0 -20 Z" fill="#5fb7ef" {st(3)}/>')

def kidtears(x, y=770, s=0.95, flip=False):
    ey = y - 260 * s
    return (f'<path d="M {x-17*s:.0f} {ey+10:.0f} q -8 14 0 20 q 8 -6 0 -20 Z" fill="#5fb7ef" {st(3)}/>'
            f'<path d="M {x+17*s:.0f} {ey+10:.0f} q -8 14 0 20 q 8 -6 0 -20 Z" fill="#5fb7ef" {st(3)}/>')

def motion(x, y, n=3, gap=26, length=50, col=INK):
    return "".join(f'<line x1="{x}" y1="{y+i*gap}" x2="{x+length}" y2="{y+i*gap}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>' for i in range(n))

def car(x, y, col="#3a86d9", flip=False):
    sx = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({sx},1)">'
            f'<path d="M 20 70 L 40 20 Q 50 0 75 0 L 190 0 Q 215 0 228 22 L 250 70 Z" fill="{col}" {st()}/>'
            f'<rect x="0" y="62" width="300" height="70" rx="22" fill="{col}" {st()}/>'
            f'<path d="M 62 60 L 76 22 L 140 22 L 140 60 Z" fill="#bfe3f5" {st()}/>'
            f'<path d="M 158 60 L 158 22 L 200 22 L 218 60 Z" fill="#bfe3f5" {st()}/>'
            f'<circle cx="70" cy="134" r="28" fill="{INK}"/><circle cx="70" cy="134" r="11" fill="#cbd2db"/>'
            f'<circle cx="232" cy="134" r="28" fill="{INK}"/><circle cx="232" cy="134" r="11" fill="#cbd2db"/>'
            f'<circle cx="290" cy="88" r="11" fill="#ffd34d" {st()}/></g>')

def teddy(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle cx="-30" cy="-110" r="16" fill="#b5793f" {st()}/><circle cx="30" cy="-110" r="16" fill="#b5793f" {st()}/>'
            f'<ellipse cx="0" cy="-34" rx="44" ry="38" fill="#b5793f" {st()}/>'
            f'<circle cx="0" cy="-90" r="34" fill="#b5793f" {st()}/>'
            f'<circle cx="-12" cy="-94" r="4.5" fill="{INK}"/><circle cx="12" cy="-94" r="4.5" fill="{INK}"/>'
            f'<ellipse cx="0" cy="-80" rx="12" ry="9" fill="#f0d2a8" {st(3)}/></g>')

def dog(x, y, s=1.0, col="#c9873f", flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})">'
            f'<path d="M -78 -78 Q -120 -110 -112 -136" fill="none" {st(10)}/><path d="M -78 -78 Q -120 -110 -112 -136" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="-70" y="-60" width="18" height="60" rx="8" fill="{col}" {st()} transform="rotate(25 -61 -60)"/>'
            f'<rect x="40" y="-60" width="18" height="60" rx="8" fill="{col}" {st()} transform="rotate(-25 49 -60)"/>'
            f'<ellipse cx="-10" cy="-80" rx="82" ry="40" fill="{col}" {st()}/>'
            f'<rect x="-50" y="-60" width="18" height="60" rx="8" fill="{col}" {st()} transform="rotate(-20 -41 -60)"/>'
            f'<rect x="20" y="-60" width="18" height="60" rx="8" fill="{col}" {st()} transform="rotate(20 29 -60)"/>'
            f'<ellipse cx="78" cy="-124" rx="44" ry="36" fill="{col}" {st()}/>'
            f'<ellipse cx="118" cy="-112" rx="22" ry="16" fill="{col}" {st()}/><circle cx="136" cy="-116" r="8" fill="{INK}"/>'
            f'<path d="M 54 -150 Q 40 -110 62 -100 Q 70 -130 54 -150 Z" fill="#8a5a2c" {st(5)}/>'
            f'<circle cx="88" cy="-132" r="6" fill="{INK}"/>'
            f'<path d="M 104 -98 q 6 16 18 6" fill="#e66b7a" {st(4)}/></g>')

# ----------------------------------------------------------- HOME
def h_juice():
    return lib.front_juice(), (720, 520, 190)

def h_shelf():
    b = room("#e8f1e4", "#d9c09a")
    b += window(90, 120, 220, 170)
    b += couch(80, 620, 300, "#e0a458")
    # high shelf with teddy and books
    b += f'<rect x="560" y="196" width="320" height="22" rx="4" fill="#a56d3c" {st()}/>'
    b += f'<path d="M 600 218 L 640 260 M 840 218 L 800 260" {st()}/>'
    b += teddy(700, 196, 0.95)
    for i, c in enumerate(("#e63946", "#3a86d9", "#f2a541", "#5fae55")):
        b += f'<rect x="{772+i*24}" y="{110+(i%2)*10}" width="22" height="{86-(i%2)*10}" fill="{c}" {st(4)}/>'
    b += kid(640, 770, 0.95, arm="up", mouth="flat")
    return b, (705, 150, 120)

def h_broken_toy():
    b = room("#eae6f7", "#d9c09a")
    b += window(820, 110, 240, 180)
    b += f'<ellipse cx="560" cy="700" rx="330" ry="60" fill="#f2a541" opacity="0.55"/>'
    # toy car missing a wheel, wheel rolled away
    b += (f'<g transform="translate(470,640)"><path d="M 10 50 L 30 10 L 140 10 L 170 50 Z" fill="#e63946" {st()}/>'
          f'<rect x="0" y="44" width="200" height="50" rx="16" fill="#e63946" {st()}/>'
          f'<path d="M 46 46 L 56 20 L 90 20 L 90 46 Z" fill="#bfe3f5" {st(4)}/>'
          f'<circle cx="46" cy="96" r="20" fill="{INK}"/></g>')
    b += f'<circle cx="760" cy="724" r="20" fill="{INK}"/><circle cx="760" cy="724" r="7" fill="#cbd2db"/>'
    b += f'<path d="M 690 700 Q 715 690 735 706" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 10"/>'
    b += f'<rect x="250" y="680" width="56" height="56" fill="#3a86d9" {st()}/><rect x="300" y="696" width="40" height="40" fill="#5fae55" {st()}/>'
    b += kid(980, 770, 0.95, flip=True, mouth="sad")
    return b, (620, 690, 170)

def h_snack():
    b = room("#fdf1d8", "#e6cfa8")
    b += counter(0, 420)
    b += window(760, 110, 240, 170)
    b += kid(540, 770, 0.95, arm="front", mouth="flat")
    # crinkly snack bag held in both hands
    b += (f'<path d="M 590 560 L 700 556 L 704 680 L 594 684 Z" fill="#f2a541" {st()}/>'
          f'<path d="M 588 560 l 12 -14 l 12 14 l 12 -14 l 12 14 l 12 -14 l 12 14 l 12 -14 l 12 14 l 12 -14 l 12 12" fill="#f2a541" {st(5)}/>'
          f'<circle cx="648" cy="622" r="24" fill="#ffd34d" {st(4)}/>')
    b += f'<path d="M 520 470 l -16 -16 M 560 462 l 0 -22 M 600 470 l 16 -16" {st(5)}/>'
    return b, (648, 610, 120)

def h_knife():
    b = room("#fdf1d8", "#e6cfa8")
    b += window(120, 110, 260, 180)
    b += counter(0, 820)
    b += f'<rect x="200" y="452" width="220" height="20" rx="6" fill="#c98b52" {st(5)}/>'
    b += f'<circle cx="270" cy="432" r="26" fill="#e63946" {st(5)}/><path d="M 270 406 l 6 -14" {st(5)}/>'
    # knife near the edge of the counter
    b += (f'<g transform="translate(560,462) scale(1.5) translate(-560,-462)">'
          f'<path d="M 500 440 L 620 448 Q 650 452 656 466 L 500 466 Z" fill="#dfe4ea" {st(5)}/>'
          f'<rect x="440" y="450" width="64" height="16" rx="7" fill="{INK}"/></g>')
    b += kid(930, 770, 0.95, flip=True, arm="point", mouth="o")
    return b, (560, 440, 130)

def h_meds():
    b = room("#e8f1e4", "#d9c09a")
    b += couch(80, 620, 320, "#7c9cd6")
    # low table
    b += f'<rect x="460" y="590" width="20" height="130" fill="#7a4b2c" {st()}/><rect x="760" y="590" width="20" height="130" fill="#7a4b2c" {st()}/>'
    b += f'<rect x="440" y="566" width="360" height="30" rx="8" fill="#a56d3c" {st()}/>'
    # spray cleaner
    b += (f'<path d="M 520 566 L 520 470 Q 520 456 534 456 L 576 456 Q 590 456 590 470 L 590 566 Z" fill="#5fb7ef" {st()}/>'
          f'<rect x="536" y="420" width="38" height="36" fill="#ffffff" {st(5)}/><path d="M 574 428 L 604 428 L 604 446 L 574 446" fill="#ffffff" {st(5)}/>'
          f'<rect x="530" y="490" width="50" height="40" rx="6" fill="#ffffff" {st(4)}/>')
    # pill bottle tipped with pills
    b += (f'<rect x="640" y="520" width="56" height="70" rx="8" fill="#f2a541" {st()} transform="rotate(70 668 555)"/>'
          f'<rect x="700" y="540" width="20" height="44" rx="4" fill="#ffffff" {st(5)} transform="rotate(70 710 562)"/>')
    for (px, py) in ((740, 556), (764, 560), (752, 548)):
        b += f'<ellipse cx="{px}" cy="{py}" rx="9" ry="6" fill="#ffffff" {st(3)}/>'
    b += kid(1010, 770, 0.95, flip=True, mouth="o", arm="point")
    return b, (640, 500, 160)

def h_door():
    b = room("#eef1f6", "#c9a77c")
    # front door with window, stranger silhouette
    b += f'<rect x="640" y="200" width="240" height="420" fill="#7a4b2c" {st()}/>'
    b += f'<rect x="690" y="240" width="140" height="110" rx="8" fill="#cfe9f7" {st()}/>'
    b += (f'<circle cx="760" cy="300" r="34" fill="#6b7280"/>'
          f'<path d="M 714 350 Q 760 316 806 350 Z" fill="#6b7280"/>'
          f'<path d="M 722 268 Q 760 236 798 268 L 806 276 L 714 276 Z" fill="#4b5563"/>')
    b += f'<rect x="690" y="240" width="140" height="110" rx="8" fill="none" {st()}/>'
    b += f'<circle cx="852" cy="430" r="10" fill="#ffd34d" {st(4)}/>'
    for i in range(3):
        b += f'<path d="M {900+i*22} {360+i*6} q 16 30 0 60" fill="none" {st(6)}/>'
    b += f'<rect x="700" y="650" width="120" height="40" rx="6" fill="#5fae55" {st(5)}/>'
    b += window(80, 140, 200, 170)
    b += kid(420, 770, 0.95, mouth="o", arm="down")
    return b, (760, 380, 190)

def h_chirp():
    b = room("#e8f1e4", "#d9c09a")
    b += f'<rect width="{W}" height="40" fill="#f6f7f9"/><line x1="0" y1="40" x2="{W}" y2="40" {st()}/>'
    b += f'<rect x="560" y="40" width="80" height="18" fill="#ffffff" {st(5)}/>'
    b += f'<ellipse cx="600" cy="66" rx="70" ry="22" fill="#ffffff" {st()}/>'
    b += f'<circle cx="636" cy="70" r="8" fill="#e63946"/>'
    for i, r in enumerate((90, 120)):
        b += f'<path d="M {600-r} {80+i*8} q -14 30 6 56" fill="none" {st(6)}/>'
        b += f'<path d="M {600+r} {80+i*8} q 14 30 -6 56" fill="none" {st(6)}/>'
    b += f'<path d="M 780 120 l 30 -10 l -6 26 l 30 -6" fill="none" stroke="#e63946" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    b += couch(820, 620, 280, "#e0a458")
    b += kid(520, 770, 0.95, arm="ears", mouth="flat")
    return b, (600, 80, 120)

def h_fire():
    b = room("#e8f1e4", "#d9c09a")
    b += window(820, 110, 230, 170)
    b += couch(110, 620, 320, "#7c9cd6")
    # wastebasket on fire
    b += f'<path d="M 620 520 L 760 520 L 744 660 L 636 660 Z" fill="#9aa1ab" {st()}/>'
    b += flame(690, 528, 1.05)
    b += smoke(620, 260, 0.9, "#b9bec7")
    b += kid(990, 770, 0.95, flip=True, mouth="o", arm="point")
    return b, (690, 500, 170)

def h_smoke():
    b = room("#fdf1d8", "#e6cfa8")
    b += counter(0, 700)
    # stove with pan
    b += f'<rect x="250" y="470" width="220" height="150" fill="#ffffff" {st()}/><rect x="270" y="500" width="180" height="90" rx="6" fill="#4b5563" {st(4)}/>'
    b += f'<rect x="270" y="440" width="140" height="30" rx="6" fill="{INK}"/><rect x="404" y="448" width="80" height="12" rx="5" fill="{INK}"/>'
    b += smoke(270, 360, 1.0) + smoke(340, 230, 1.2) + smoke(520, 120, 1.3) + smoke(760, 90, 1.0)
    b += kid(960, 770, 0.95, flip=True, mouth="o", arm="point")
    return b, (420, 320, 220)

def h_stove():
    b = room("#fdf1d8", "#e6cfa8")
    b += counter(0, 340) + counter(700, 1200)
    b += window(820, 110, 240, 170)
    b += f'<rect x="380" y="440" width="300" height="180" fill="#ffffff" {st()}/>'
    b += f'<rect x="400" y="500" width="260" height="100" rx="8" fill="#4b5563" {st(4)}/>'
    for kx in (420, 470, 590, 640):
        b += f'<circle cx="{kx}" cy="470" r="11" fill="#cbd2db" {st(4)}/>'
    # pot with flames under it
    for fx in (408, 424, 516, 532):
        b += f'<path d="M {fx} 440 q -12 -20 0 -40 q 12 18 0 40 Z" fill="#3a86d9" {st(3)}/>'
    b += f'<path d="M 410 350 L 530 350 L 522 438 L 418 438 Z" fill="#9aa1ab" {st()}/><rect x="398" y="340" width="144" height="16" rx="6" fill="#6b7280" {st(5)}/>'
    # glowing burner
    b += f'<ellipse cx="610" cy="436" rx="56" ry="10" fill="#ff7a1a" {st(5)}/>'
    for i in range(3):
        b += f'<path d="M {584+i*26} 410 q -10 -16 0 -32 q 10 -16 0 -32" fill="none" stroke="#ff7a1a" stroke-width="6" stroke-linecap="round"/>'
    b += kid(960, 770, 0.95, flip=True, mouth="o", arm="down")
    return b, (530, 400, 160)

def h_fell():
    b = room("#e8f1e4", "#d9c09a")
    b += window(120, 110, 230, 170)
    b += f'<rect x="200" y="520" width="90" height="100" fill="#a56d3c" {st()}/><rect x="190" y="510" width="110" height="20" rx="6" fill="#c98b52" {st()}/>'
    b += lying(860, 704, 0.95, skin=SK[1], hair=HR[1], shirt="#8a5cc7", pants="#3b3f58", adult=True, eyes="closed", mouth="flat", hairstyle="bun")
    b += f'<rect x="900" y="660" width="90" height="56" rx="6" fill="#e63946" {st(5)}/>'
    b += kid(1080, 770, 0.92, flip=True, mouth="o", arm="down")
    return b, (700, 700, 200)

# ----------------------------------------------------------- SCHOOL
def classroom(board=True):
    b = room("#e6edfb", "#d7c3a0")
    if board:
        b += (f'<rect x="60" y="90" width="360" height="210" rx="8" fill="#ffffff" {st()}/>'
              f'<path d="M 100 160 L 200 160 M 100 205 L 260 205 M 100 250 L 180 250" stroke="#9aa6bd" stroke-width="10" stroke-linecap="round"/>')
    return b

def s_pencil():
    b = classroom()
    b += window(820, 100, 240, 170)
    b += table(260, 760, 520, 740)
    b += f'<rect x="320" y="486" width="200" height="16" fill="#ffffff" {st(4)}/>'
    b += (f'<g transform="rotate(-8 470 488)"><rect x="400" y="478" width="100" height="18" fill="#ffd34d" {st(5)}/>'
          f'<path d="M 400 478 L 372 487 L 400 496 Z" fill="#f0d2a8" {st(4)}/></g>'
          f'<g transform="rotate(14 580 488)"><rect x="548" y="478" width="90" height="18" fill="#ffd34d" {st(5)}/>'
          f'<rect x="636" y="478" width="22" height="18" fill="#e66b7a" {st(5)}/></g>')
    b += f'<path d="M 516 470 l -8 -14 M 530 466 l 0 -16 M 544 470 l 8 -14" {st(4)}/>'
    b += kid(920, 770, 0.95, flip=True, mouth="flat")
    return b, (520, 490, 120)

def s_lunchbox():
    b = classroom(board=False)
    # cubbies 3x2
    b += f'<rect x="300" y="200" width="480" height="320" fill="#c98b52" {st()}/>'
    cols = ["#e63946", "#3a86d9", None, "#5fae55", "#f2a541", "#8a5cc7"]
    for i, c in enumerate(cols):
        cx = 316 + (i % 3) * 156; cy = 216 + (i // 3) * 152
        b += f'<rect x="{cx}" y="{cy}" width="140" height="136" fill="#7a4b2c" {st(4)}/>'
        if c:
            b += f'<rect x="{cx+30}" y="{cy+56}" width="80" height="64" rx="10" fill="{c}" {st(4)}/><path d="M {cx+52} {cy+56} q 18 -24 36 0" fill="none" {st(4)}/>'
    # thought bubble with lunchbox
    b += (f'<circle cx="930" cy="320" r="10" fill="#ffffff" {st(4)}/><circle cx="960" cy="280" r="16" fill="#ffffff" {st(4)}/>'
          f'<ellipse cx="1030" cy="200" rx="110" ry="80" fill="#ffffff" {st()}/>'
          f'<rect x="990" y="190" width="80" height="60" rx="10" fill="#3a86d9" {st(4)}/><path d="M 1012 190 q 18 -24 36 0" fill="none" {st(4)}/>')
    b += kid(900, 770, 0.95, flip=True, mouth="sad")
    return b, (698, 284, 95)

def s_container():
    b = room("#f3efe3", "#cdbb9a")
    b += table(60, 1140, 600, 760, "#9fb6cf")
    b += f'<rect x="760" y="560" width="200" height="30" rx="6" fill="#f2a541" {st(5)}/>'
    b += kid(470, 770, 0.95, arm="front", mouth="flat")
    b += (f'<path d="M 534 548 L 612 548 L 602 640 L 544 640 Z" fill="#ffffff" {st()}/>'
          f'<ellipse cx="573" cy="548" rx="44" ry="12" fill="#e66b7a" {st(5)}/>'
          f'<rect x="604" y="536" width="20" height="12" rx="4" fill="#e66b7a" {st(4)}/>'
          f'<path d="M 550 600 L 596 600" stroke="#5fae55" stroke-width="12" stroke-linecap="round"/>')
    b += f'<path d="M 450 470 l -16 -16 M 490 462 l 0 -22 M 530 470 l 16 -16" {st(5)}/>'
    return b, (574, 590, 110)

def s_sleeve():
    b = room("#e2f1f2", "#c7d0d9")
    b += f'<rect x="300" y="470" width="340" height="150" fill="#ffffff" {st()}/>'
    b += f'<path d="M 340 470 Q 470 560 600 470 Z" fill="#cfe9f7" {st()}/>'
    b += f'<path d="M 460 380 L 460 340 L 520 340 L 520 360" fill="none" stroke="#9aa1ab" stroke-width="16" stroke-linecap="round"/>'
    b += f'<path d="M 520 366 L 520 470" stroke="#5fb7ef" stroke-width="10" stroke-linecap="round"/>'
    b += f'<rect x="340" y="200" width="260" height="140" rx="10" fill="#cfe9f7" {st()}/>'
    # learner with wet sleeve (sleeve drawn darker in the figure's own coords)
    x, y, s = 760, 770, 0.95
    b += kid(x, y, s, flip=True, arm="front", mouth="flat")
    top = -105 - 105
    b += (f'<g transform="translate({x},{y}) scale({-s},{s})">'
          f'<rect x="20" y="{top+40}" width="62" height="24" rx="12" fill="#14706a" {st()}/>'
          f'<rect x="20" y="{top+60}" width="70" height="24" rx="12" fill="#14706a" {st()}/></g>')
    for (dx, dy) in ((660, 610), (674, 646), (650, 680)):
        b += f'<path d="M {dx} {dy} q -8 14 0 20 q 8 -6 0 -20 Z" fill="#5fb7ef" {st(3)}/>'
    return b, (680, 600, 120)

def s_door_open():
    b = classroom()
    # open exterior door showing parking lot
    b += f'<rect x="740" y="210" width="240" height="410" fill="#cfe9f7" {st()}/>'
    b += f'<rect x="742" y="440" width="236" height="178" fill="#6b7280"/>'
    b += f'<path d="M 760 480 l 40 0 M 860 480 l 40 0" stroke="#ffffff" stroke-width="8"/>'
    b += f'<g transform="translate(790,446) scale(0.55)">' + car(0, 0, "#e63946").replace('<g transform="translate(0,0) scale(1,1)">', '<g>') + '</g>'
    b += f'<path d="M 980 210 L 1100 160 L 1100 680 L 980 620 Z" fill="#9b6a43" {st()}/>'
    b += f'<circle cx="1000" cy="420" r="10" fill="#ffd34d" {st(4)}/>'
    b += kid(420, 770, 0.95, arm="point", mouth="o")
    return b, (880, 420, 200)

def s_climbing():
    b = classroom()
    b += window(860, 100, 240, 170)
    b += table(300, 700, 560, 740)
    b += person(500, 540, 0.85, skin=SK[3], hair=HR[3], shirt="#f2a541", pants="#3a4f7a", arm="wave", hairstyle="puffs")
    b += kid(960, 770, 0.95, flip=True, arm="point", mouth="o")
    return b, (500, 380, 190)

def s_spill():
    b = room("#e6edfb", "#c7d0d9")
    for i in range(6):
        b += f'<rect x="{40+i*120}" y="160" width="110" height="460" fill="#5fb7ef" {st()}/><path d="M {60+i*120} 200 l 60 0 M {60+i*120} 216 l 60 0" {st(4)}/>'
    b += f'<ellipse cx="560" cy="700" rx="170" ry="40" fill="#bfe3f5" {st()}/>'
    b += f'<path d="M 470 690 q 30 -10 60 0 M 590 708 q 30 -10 50 0" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += f'<rect x="640" y="660" width="90" height="38" rx="14" fill="#3a86d9" {st(5)}/><rect x="726" y="668" width="22" height="22" rx="4" fill="#ffffff" {st(4)}/>'
    b += kid(980, 770, 0.95, flip=True, mouth="o")
    return b, (580, 690, 180)

def s_scissors():
    b = classroom()
    b += table(560, 1040, 520, 740)
    b += f'<rect x="640" y="488" width="150" height="14" fill="#ffffff" {st(4)}/>'
    b += f'<ellipse cx="380" cy="720" rx="250" ry="40" fill="#8ac6a6" opacity="0.6"/>'
    # open scissors on the floor
    b += (f'<g transform="translate(360,700) rotate(-12) scale(1.6)">'
          f'<path d="M 0 0 L 120 -36 L 124 -26 L 8 8 Z" fill="#cbd2db" {st(5)}/>'
          f'<path d="M 0 0 L 120 30 L 118 40 L -4 10 Z" fill="#cbd2db" {st(5)}/>'
          f'<circle cx="-30" cy="-16" r="20" fill="none" stroke="#e63946" stroke-width="12"/>'
          f'<circle cx="-30" cy="22" r="20" fill="none" stroke="#e63946" stroke-width="12"/></g>')
    for (px, py, rot) in ((300, 730, 20), (640, 760, -30), (560, 690, 10)):
        b += f'<rect x="{px}" y="{py}" width="28" height="20" fill="#ffffff" {st(3)} transform="rotate({rot} {px} {py})"/>'
    b += kid(980, 770, 0.95, flip=True, mouth="o", arm="down")
    return b, (400, 700, 150)

def s_drill():
    return lib.front_drill(), (560, 190, 150)

def s_real_alarm():
    b = room("#e6edfb", "#c7d0d9")
    for i in range(4):
        b += f'<rect x="{40+i*120}" y="200" width="110" height="420" fill="#f2a541" {st()}/><path d="M {60+i*120} 240 l 60 0 M {60+i*120} 256 l 60 0" {st(4)}/>'
    b += alarm(620, 200)
    # smoke from a doorway on the right
    b += f'<rect x="900" y="260" width="200" height="360" fill="#4b5563" {st()}/>'
    b += smoke(900, 260, 1.0) + smoke(800, 130, 0.9) + smoke(980, 110, 0.8)
    b += person(720, 775, 1.1, skin=SK[2], hair=HR[2], shirt="#e76f8b", pants="#3b3f58", arm="point", adult=True, flip=True, mouth="flat")
    b += kid(330, 780, 0.82, mouth="o", arm="down")
    return b, (720, 220, 210)

def s_hurt():
    b = outdoors()
    # slide
    b += (f'<rect x="170" y="230" width="20" height="300" fill="#6b7280" {st(5)}/><rect x="270" y="230" width="20" height="300" fill="#6b7280" {st(5)}/>'
          f'<path d="M 170 260 L 290 260 M 170 320 L 290 320 M 170 380 L 290 380 M 170 440 L 290 440" {st(6)}/>'
          f'<path d="M 290 230 L 330 230 C 460 300, 520 470, 600 520 L 600 548 C 500 500, 440 330, 290 262 Z" fill="#e63946" {st()}/>')
    b += lying(760, 650, 0.85, skin=SK[2], hair=HR[2], shirt="#f2a541", pants="#3a4f7a", mouth="sad")
    b += kid(1000, 770, 0.95, flip=True, mouth="o", arm="point")
    return b, (620, 640, 190)

def s_lockdown():
    b = room("#8f9ab0", "#8a7a63")
    b += f'<rect x="760" y="210" width="190" height="410" fill="#5b4632" {st()}/><rect x="800" y="250" width="110" height="100" fill="#f6f7f9" {st(5)}/>'
    b += f'<ellipse cx="420" cy="40" rx="120" ry="18" fill="#4b5563" {st(5)}/>'
    x, y, s = 600, 775, 1.1
    b += person(x, y, s, skin=SK[1], hair=HR[1], shirt="#8a5cc7", pants="#3b3f58", adult=True, hairstyle="bun", mouth="flat")
    hy = -120 - 105 - 52
    b += (f'<g transform="translate({x},{y}) scale({s})"><rect x="-6" y="{hy-6}" width="12" height="44" rx="6" fill="{SK[1]}" {st(4)}/>'
          f'<circle cx="0" cy="{hy+46}" r="15" fill="{SK[1]}" {st(4)}/></g>')
    for i, (sk, sh) in enumerate(((SK[0], "#2bb3a3"), (SK[3], "#f2a541"), (SK[2], "#e76f8b"))):
        b += person(90 + i * 120, 780, 0.62, skin=sk, hair=HR[i % 3], shirt=sh, mouth="flat")
    return b, (600, 470, 190)

# ----------------------------------------------------------- COMMUNITY
def sidewalk_park():
    b = outdoors(400)
    b += tree(140, 420, 0.9) + tree(1060, 420, 0.8)
    b += f'<rect y="600" width="{W}" height="200" fill="#eceff3"/><line x1="0" y1="600" x2="{W}" y2="600" {st()}/>'
    for i in range(120, 1200, 240):
        b += f'<line x1="{i}" y1="600" x2="{i-40}" y2="800" stroke="#c9ced6" stroke-width="5"/>'
    return b

def c_icecream():
    b = sidewalk_park()
    b += f'<path d="M 500 730 q -40 -10 -30 -30 q 10 -30 50 -26 q 40 -20 70 6 q 40 0 30 30 q 0 26 -50 24 q -30 10 -70 -4 Z" fill="#f7a8c2" {st()}/>'
    b += f'<circle cx="530" cy="696" r="6" fill="#e63946"/><circle cx="574" cy="706" r="5" fill="#3a86d9"/>'
    b += kid(820, 770, 0.95, flip=True, arm="front", mouth="sad")
    b += f'<path d="M 724 580 L 758 580 L 741 640 Z" fill="#e0ac7e" {st(5)}/>'
    b += kidtears(820, 770, 0.95)
    return b, (545, 705, 120)

def c_shoe():
    b = sidewalk_park()
    x, y, s = 600, 770, 1.15
    b += kid(x, y, s, mouth="flat", arm="down")
    b += (f'<g transform="translate({x},{y}) scale({s})">'
          f'<path d="M 30 -10 C 70 -30, 110 0, 86 24 M 28 -8 C 50 20, 10 40, -6 30" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
          f'<path d="M 30 -10 C 70 -30, 110 0, 86 24 M 28 -8 C 50 20, 10 40, -6 30" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/></g>')
    return b, (650, 760, 110)

def c_fountain():
    b = sidewalk_park()
    b += f'<rect x="560" y="390" width="60" height="230" fill="#9aa1ab" {st()}/>'
    b += f'<path d="M 500 360 L 680 360 Q 680 400 640 400 L 540 400 Q 500 400 500 360 Z" fill="#cbd2db" {st()}/>'
    b += f'<path d="M 600 360 q 10 -40 40 -36" fill="none" stroke="#5fb7ef" stroke-width="8" stroke-linecap="round"/>'
    b += f'<rect x="540" y="610" width="100" height="16" rx="6" fill="#6b7280" {st(4)}/>'
    b += kid(470, 770, 0.8, arm="up", mouth="flat")
    return b, (590, 370, 120)

def c_kite():
    b = outdoors(460)
    b += (f'<rect x="560" y="280" width="60" height="320" fill="#8a5a36" {st()}/>'
          f'<circle cx="500" cy="240" r="120" fill="#5fae55" {st()}/><circle cx="680" cy="220" r="130" fill="#5fae55" {st()}/>'
          f'<circle cx="590" cy="150" r="120" fill="#5fae55" {st()}/>')
    b += f'<path d="M 680 120 L 740 190 L 680 280 L 620 190 Z" fill="#e63946" {st()}/><path d="M 680 120 L 680 280 M 620 190 L 740 190" {st(4)}/>'
    b += f'<path d="M 680 280 C 700 360, 650 420, 700 520 C 720 560, 760 580, 780 590" fill="none" stroke="{INK}" stroke-width="4"/>'
    for i in range(3):
        b += f'<path d="M {690+i*14} {320+i*60} l 16 8 l -16 8" fill="#f2a541" {st(3)}/>'
    b += kid(870, 770, 0.95, flip=True, arm="up", mouth="sad")
    return b, (680, 200, 110)

def c_dog():
    b = outdoors(420)
    b += tree(1000, 440, 0.8)
    b += f'<path d="M 0 640 Q 600 560 1200 640 L 1200 700 Q 600 620 0 700 Z" fill="#e8d6b0" {st(4)}/>'
    b += dog(560, 640, 1.0)
    b += motion(330, 520, 3)
    b += person(170, 610, 0.55, skin=SK[4], hair=HR[0], shirt="#e76f8b", pants="#3b3f58", adult=True, arm="point", mouth="o")
    b += f'<path d="M 246 452 q 20 30 0 60" fill="none" stroke="#e63946" stroke-width="5"/>'
    b += kid(960, 770, 0.95, flip=True, mouth="o")
    return b, (570, 560, 170)

def c_glass():
    b = sidewalk_park()
    b += (f'<g transform="translate(560,700) scale(1.4)">'
          f'<path d="M -60 -6 L -10 -40 L 0 -20 L -40 4 Z" fill="#9fdcc6" {st(4)}/>'
          f'<rect x="-8" y="-60" width="26" height="46" rx="6" fill="#9fdcc6" {st(4)} transform="rotate(30 5 -37)"/>'
          f'<path d="M 30 0 L 60 -20 L 70 6 Z" fill="#9fdcc6" {st(4)}/>'
          f'<path d="M 90 10 L 110 -4 L 116 16 Z" fill="#9fdcc6" {st(4)}/>'
          f'<path d="M -100 14 L -80 4 L -78 22 Z" fill="#9fdcc6" {st(4)}/>'
          f'<path d="M -20 20 L 0 10 L 4 30 Z" fill="#9fdcc6" {st(4)}/></g>')
    for (sx, sy) in ((500, 650), (640, 660), (600, 740)):
        b += f'<path d="M {sx} {sy-14} l 4 10 l 10 4 l -10 4 l -4 10 l -4 -10 l -10 -4 l 10 -4 Z" fill="#ffffff" {st(3)}/>'
    b += kid(920, 770, 0.95, flip=True, mouth="o", arm="point")
    return b, (560, 700, 140)

def c_hot_slide():
    b = outdoors(440, sky="#ffe8b0")
    b = b.replace('cx="1090" cy="90" r="44"', 'cx="1060" cy="110" r="70"')
    for a in range(0, 360, 45):
        r1, r2 = 88, 118
        b += f'<line x1="{1060+r1*math.cos(math.radians(a)):.0f}" y1="{110+r1*math.sin(math.radians(a)):.0f}" x2="{1060+r2*math.cos(math.radians(a)):.0f}" y2="{110+r2*math.sin(math.radians(a)):.0f}" stroke="#f2a541" stroke-width="8" stroke-linecap="round"/>'
    b += (f'<rect x="170" y="230" width="20" height="360" fill="#6b7280" {st(5)}/><rect x="270" y="230" width="20" height="360" fill="#6b7280" {st(5)}/>'
          f'<path d="M 170 290 L 290 290 M 170 360 L 290 360 M 170 430 L 290 430 M 170 500 L 290 500" {st(6)}/>'
          f'<path d="M 290 230 L 330 230 C 460 300, 520 520, 620 580 L 620 606 C 500 560, 440 330, 290 262 Z" fill="#cbd2db" {st()}/>')
    for i in range(3):
        b += f'<path d="M {400+i*70} {300+i*60} q -12 -20 0 -40 q 12 -20 0 -40" fill="none" stroke="#ff7a1a" stroke-width="7" stroke-linecap="round"/>'
    b += kid(860, 770, 0.95, flip=True, mouth="o", arm="point")
    return b, (450, 400, 200)

def c_candy():
    b = outdoors(420)
    b += tree(1040, 440, 0.85)
    b += f'<rect x="100" y="540" width="320" height="26" rx="8" fill="#a56d3c" {st()}/><rect x="120" y="566" width="20" height="80" fill="#7a4b2c" {st(5)}/><rect x="380" y="566" width="20" height="80" fill="#7a4b2c" {st(5)}/>'
    b += person(420, 775, 1.1, skin=SK[4], hair=HR[3], shirt="#6b7280", pants="#2b3140", adult=True, arm="point", mouth="smile")
    b += f'<g transform="translate(420,775) scale(1.1)"><path d="M -42 -318 L -38 -362 L 38 -362 L 42 -318 Z" fill="#3b3f58" {st(4)}/><rect x="-74" y="-324" width="148" height="14" rx="6" fill="#3b3f58" {st(4)}/></g>'
    hx, hy = 420 + 138 * 1.1, 775 + (-120 - 105 + 26) * 1.1
    b += (f'<g transform="translate({hx+22:.0f},{hy:.0f})"><path d="M -18 0 l -16 -12 l 0 24 Z M 18 0 l 16 -12 l 0 24 Z" fill="#e63946" {st(4)}/>'
          f'<ellipse cx="0" cy="0" rx="20" ry="14" fill="#e63946" {st(4)}/></g>')
    b += kid(860, 770, 0.92, flip=True, mouth="flat")
    return b, (580, 500, 170)

def c_ball():
    return lib.front_ball(), (720, 500, 150)

def store_shelves():
    b = room("#f3efe3", "#d9dde3")
    for side in (0, 1):
        x0 = 40 if side == 0 else 840
        b += f'<rect x="{x0}" y="160" width="320" height="460" fill="#c98b52" {st()}/>'
        for r in range(4):
            yy = 200 + r * 105
            b += f'<rect x="{x0}" y="{yy+70}" width="320" height="14" fill="#7a4b2c" {st(4)}/>'
            for c in range(5):
                col = ["#e63946", "#3a86d9", "#f2a541", "#5fae55", "#8a5cc7"][(c + r) % 5]
                b += f'<rect x="{x0+12+c*62}" y="{yy+10}" width="48" height="60" rx="4" fill="{col}" {st(4)}/>'
    return b

def c_lost():
    b = store_shelves()
    b += f'<rect x="360" y="160" width="480" height="460" fill="#ebe5d4"/>'
    b += f'<path d="M 480 160 L 720 160 L 690 520 L 510 520 Z" fill="#e2dccb"/>'
    b += f'<rect x="530" y="420" width="140" height="80" rx="6" fill="#9aa1ab" {st(4)}/><circle cx="560" cy="510" r="10" fill="{INK}"/><circle cx="640" cy="510" r="10" fill="{INK}"/>'
    b += kid(600, 780, 1.0, mouth="sad", arm="down")
    b += kidtears(600, 780, 1.0)
    for dx in (-1, 1):
        b += f'<path d="M {600+dx*120} 380 q {dx*20} -30 {dx*4} -56 M {600+dx*120} 380 q {dx*12} 6 {dx*24} 0" fill="none" {st(6)}/>'
    return b, (600, 640, 170)

def c_backing():
    b = outdoors(380, sun=False)
    b += f'<rect y="440" width="{W}" height="360" fill="#6b7280"/><line x1="0" y1="440" x2="{W}" y2="440" {st()}/>'
    for x in (100, 420, 740, 1060):
        b += f'<line x1="{x}" y1="460" x2="{x-40}" y2="620" stroke="#ffffff" stroke-width="8"/>'
    b += car(560, 470, "#f2a541")
    b += f'<circle cx="566" cy="560" r="12" fill="#ffffff" {st(4)}/>'
    for i in range(3):
        b += f'<path d="M {520-i*30} {520} l -16 20 l 16 20" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    b += kid(260, 790, 0.95, mouth="o", arm="down")
    return b, (690, 540, 190)

def c_stranger_car():
    b = sidewalk_park()
    b += f'<rect y="440" width="{W}" height="160" fill="#6b7280"/>'
    b += car(340, 430, "#3b3f58", flip=True).replace(f'translate(340,430) scale(-1,1)', 'translate(640,430) scale(-1,1)')
    # open front door
    b += f'<path d="M 470 460 L 380 430 L 380 540 L 470 560 Z" fill="#3b3f58" {st()}/><path d="M 466 470 L 390 446 L 390 488 L 466 506 Z" fill="#bfe3f5" {st(4)}/>'
    # driver leaning, beckoning
    b += f'<circle cx="540" cy="480" r="30" fill="{SK[1]}" {st(5)}/><path d="M 512 470 Q 540 436 568 470 Z" fill="{HR[0]}" {st(4)}/>'
    b += f'<path d="M 494 520 Q 440 520 420 492" fill="none" stroke="#6b7280" stroke-width="20" stroke-linecap="round"/><circle cx="416" cy="488" r="12" fill="{SK[1]}" {st(4)}/>'
    b += kid(860, 770, 0.95, flip=True, mouth="o")
    return b, (500, 500, 170)

HOME = [
    ("h01", "Spilled juice", "little", h_juice),
    ("h02", "Toy on a high shelf", "little", h_shelf),
    ("h03", "Broken toy", "little", h_broken_toy),
    ("h04", "Can't open my snack", "little", h_snack),
    ("h05", "Knife on the counter", "uhoh", h_knife),
    ("h06", "Medicine or cleaner left out", "uhoh", h_meds),
    ("h07", "Someone knocks at the door", "uhoh", h_door),
    ("h08", "Smoke alarm chirping", "uhoh", h_chirp),
    ("h09", "Fire in the house", "big", h_fire),
    ("h10", "Smoke from the kitchen", "big", h_smoke),
    ("h11", "Stove on, no grown-up", "big", h_stove),
    ("h12", "Grown-up fell and won't get up", "big", h_fell),
]
SCHOOL = [
    ("s01", "Broken pencil", "little", s_pencil),
    ("s02", "Can't find my lunchbox", "little", s_lunchbox),
    ("s03", "Can't open my container", "little", s_container),
    ("s04", "Wet sleeve at the sink", "little", s_sleeve),
    ("s05", "Door open to the parking lot", "uhoh", s_door_open),
    ("s06", "Friend climbing on the table", "uhoh", s_climbing),
    ("s07", "Spill on the floor", "uhoh", s_spill),
    ("s08", "Scissors on the floor", "uhoh", s_scissors),
    ("s09", "Fire drill", "big", s_drill),
    ("s10", "Fire alarm and smoke", "big", s_real_alarm),
    ("s11", "Friend hurt on the playground", "big", s_hurt),
    ("s12", "Lockdown drill", "big", s_lockdown),
]
COMMUNITY = [
    ("c01", "Dropped ice cream", "little", c_icecream),
    ("c02", "Shoe untied", "little", c_shoe),
    ("c03", "Can't reach the water fountain", "little", c_fountain),
    ("c04", "Kite stuck in a tree", "little", c_kite),
    ("c05", "Dog off its leash", "uhoh", c_dog),
    ("c06", "Broken glass", "uhoh", c_glass),
    ("c07", "Slide is too hot", "uhoh", c_hot_slide),
    ("c08", "Stranger offers candy", "uhoh", c_candy),
    ("c09", "Ball in the road", "big", c_ball),
    ("c10", "Lost in the store", "big", c_lost),
    ("c11", "Car backing up", "big", c_backing),
    ("c12", "Stranger wants me in a car", "big", c_stranger_car),
]
ALL = [("home", HOME), ("school", SCHOOL), ("community", COMMUNITY)]

if __name__ == "__main__":
    import cairosvg
    from PIL import Image, ImageDraw
    out = sys.argv[1]; which = sys.argv[2] if len(sys.argv) > 2 else "all"
    os.makedirs(out, exist_ok=True)
    for setting, lst in ALL:
        if which not in ("all", setting):
            continue
        thumbs = []
        for sid, title, size, fn in lst:
            body, hz = fn()
            svg = wrap(body)
            png = os.path.join(out, f"{sid}.png")
            cairosvg.svg2png(bytestring=svg.encode(), write_to=png, output_width=600)
            im = Image.open(png).convert("RGB")
            d = ImageDraw.Draw(im)
            cx, cy, r = [v / 2 for v in hz]
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 0, 255), width=3)
            d.text((8, 8), f"{sid} {title}", fill=(0, 0, 0))
            thumbs.append(im)
        sheet = Image.new("RGB", (1200, 400 * ((len(thumbs) + 1) // 2)), "white")
        for i, im in enumerate(thumbs):
            sheet.paste(im, ((i % 2) * 600, (i // 2) * 400))
        sheet.save(os.path.join(out, f"sheet-{setting}.png"))
    print("ok")
