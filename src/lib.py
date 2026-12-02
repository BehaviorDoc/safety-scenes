import os, sys, cairosvg
W, H = 1200, 800
INK = "#1f2430"
SW = 6
FONT = "Inter, DejaVu Sans, sans-serif"

def svg(body, bg="#ffffff"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="{bg}"/>{body}'
            f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="36" fill="none" stroke="{INK}" stroke-width="6"/></svg>')

def st(w=SW):
    return f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'

def person(x, y, s=1.0, skin="#a86b45", hair="#2b1d16", shirt="#2bb3a3", pants="#2f4a7a",
           arm="down", flip=False, adult=False, mouth="smile", hairstyle="short", eyes="open"):
    """Figure with feet at (x,y). Height ~270*s."""
    sx = -s if flip else s
    g = [f'<g transform="translate({x},{y}) scale({sx},{s})">']
    legl = 120 if adult else 105
    # legs
    g.append(f'<rect x="-30" y="{-legl}" width="25" height="{legl}" rx="10" fill="{pants}" {st()}/>')
    g.append(f'<rect x="5" y="{-legl}" width="25" height="{legl}" rx="10" fill="{pants}" {st()}/>')
    g.append(f'<ellipse cx="-22" cy="-4" rx="22" ry="11" fill="{INK}"/>')
    g.append(f'<ellipse cx="22" cy="-4" rx="22" ry="11" fill="{INK}"/>')
    top = -legl - 105
    # arms
    if arm == "down":
        g.append(f'<rect x="-62" y="{top+12}" width="24" height="92" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="-50" cy="{top+108}" r="13" fill="{skin}" {st()}/>')
        g.append(f'<rect x="38" y="{top+12}" width="24" height="92" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="50" cy="{top+108}" r="13" fill="{skin}" {st()}/>')
    elif arm == "point":  # right arm points forward (+x)
        g.append(f'<rect x="-62" y="{top+12}" width="24" height="92" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="-50" cy="{top+108}" r="13" fill="{skin}" {st()}/>')
        g.append(f'<rect x="30" y="{top+14}" width="100" height="24" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="138" cy="{top+26}" r="13" fill="{skin}" {st()}/>')
    elif arm == "wave":  # right arm up
        g.append(f'<rect x="-62" y="{top+12}" width="24" height="92" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="-50" cy="{top+108}" r="13" fill="{skin}" {st()}/>')
        g.append(f'<rect x="40" y="{top-70}" width="24" height="96" rx="12" fill="{shirt}" {st()} transform="rotate(20 52 {top+20})"/>')
        g.append(f'<circle cx="70" cy="{top-74}" r="14" fill="{skin}" {st()}/>')
    elif arm == "hold":  # both hands in front (holding hands with neighbor)
        g.append(f'<rect x="-62" y="{top+12}" width="24" height="92" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="-50" cy="{top+108}" r="13" fill="{skin}" {st()}/>')
        g.append(f'<rect x="38" y="{top+12}" width="24" height="80" rx="12" fill="{shirt}" {st()} transform="rotate(-35 50 {top+20})"/>')
        g.append(f'<circle cx="98" cy="{top+82}" r="13" fill="{skin}" {st()}/>')
    elif arm == "up":  # right arm straight up, reaching
        g.append(f'<rect x="-62" y="{top+12}" width="24" height="92" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="-50" cy="{top+108}" r="13" fill="{skin}" {st()}/>')
        g.append(f'<rect x="34" y="{top-96}" width="24" height="118" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="46" cy="{top-102}" r="14" fill="{skin}" {st()}/>')
    elif arm == "front":  # both hands forward at chest height
        g.append(f'<rect x="-30" y="{top+40}" width="110" height="24" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<rect x="-10" y="{top+60}" width="100" height="24" rx="12" fill="{shirt}" {st()}/>')
        g.append(f'<circle cx="88" cy="{top+52}" r="13" fill="{skin}" {st()}/>')
        g.append(f'<circle cx="96" cy="{top+72}" r="13" fill="{skin}" {st()}/>')
    elif arm == "ears":  # hands up by the head
        g.append(f'<rect x="-74" y="{top-40}" width="24" height="70" rx="12" fill="{shirt}" {st()} transform="rotate(-10 -62 {top})"/>')
        g.append(f'<rect x="50" y="{top-40}" width="24" height="70" rx="12" fill="{shirt}" {st()} transform="rotate(10 62 {top})"/>')
    # torso
    g.append(f'<rect x="-45" y="{top}" width="90" height="112" rx="28" fill="{shirt}" {st()}/>')
    # head
    hy = top - 52
    g.append(f'<rect x="-11" y="{top-18}" width="22" height="24" fill="{skin}" {st()}/>')
    g.append(f'<circle cx="-46" cy="{hy+4}" r="11" fill="{skin}" {st()}/>')
    g.append(f'<circle cx="46" cy="{hy+4}" r="11" fill="{skin}" {st()}/>')
    g.append(f'<circle cx="0" cy="{hy}" r="48" fill="{skin}" {st()}/>')
    if hairstyle == "short":
        g.append(f'<path d="M -48 {hy-2} C -50 {hy-62}, 50 {hy-62}, 48 {hy-2} C 30 {hy-30}, -10 {hy-34}, -48 {hy-2} Z" fill="{hair}" {st()}/>')
    elif hairstyle == "bun":
        g.append(f'<circle cx="0" cy="{hy-58}" r="20" fill="{hair}" {st()}/>')
        g.append(f'<path d="M -48 {hy-2} C -50 {hy-62}, 50 {hy-62}, 48 {hy-2} C 20 {hy-34}, -20 {hy-34}, -48 {hy-2} Z" fill="{hair}" {st()}/>')
    elif hairstyle == "puffs":
        g.append(f'<circle cx="-42" cy="{hy-38}" r="22" fill="{hair}" {st()}/>')
        g.append(f'<circle cx="42" cy="{hy-38}" r="22" fill="{hair}" {st()}/>')
        g.append(f'<path d="M -48 {hy-2} C -50 {hy-62}, 50 {hy-62}, 48 {hy-2} C 20 {hy-30}, -20 {hy-30}, -48 {hy-2} Z" fill="{hair}" {st()}/>')
    if arm == "ears":
        g.append(f'<circle cx="-52" cy="{hy+4}" r="14" fill="{skin}" {st()}/><circle cx="52" cy="{hy+4}" r="14" fill="{skin}" {st()}/>')
    # face
    if eyes == "closed":
        g.append(f'<path d="M -24 {hy+2} Q -17 {hy+8} -10 {hy+2} M 10 {hy+2} Q 17 {hy+8} 24 {hy+2}" fill="none" {st(5)}/>')
    else:
        g.append(f'<circle cx="-17" cy="{hy+2}" r="6" fill="{INK}"/><circle cx="17" cy="{hy+2}" r="6" fill="{INK}"/>')
    if mouth == "smile":
        g.append(f'<path d="M -16 {hy+20} Q 0 {hy+32} 16 {hy+20}" fill="none" {st()} />')
    elif mouth == "o":
        g.append(f'<ellipse cx="0" cy="{hy+24}" rx="8" ry="10" fill="{INK}"/>')
    elif mouth == "sad":
        g.append(f'<path d="M -14 {hy+30} Q 0 {hy+18} 14 {hy+30}" fill="none" {st()} />')
    elif mouth == "flat":
        g.append(f'<path d="M -12 {hy+24} L 12 {hy+24}" fill="none" {st()} />')
    g.append('</g>')
    return "".join(g)

def tree(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-14" y="-90" width="28" height="90" fill="#8a5a36" {st()}/>'
            f'<circle cx="0" cy="-130" r="62" fill="#5fae55" {st()}/></g>')

def house(x, y, s=1, wall="#f7c873", roof="#c8553d"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="0" y="-150" width="200" height="150" fill="{wall}" {st()}/>'
            f'<path d="M -20 -150 L 100 -240 L 220 -150 Z" fill="{roof}" {st()}/>'
            f'<rect x="80" y="-80" width="44" height="80" fill="#7a4b2c" {st()}/>'
            f'<rect x="22" y="-120" width="44" height="40" fill="#bfe3f5" {st()}/>'
            f'<rect x="138" y="-120" width="44" height="40" fill="#bfe3f5" {st()}/></g>')

# ---------- FRONTS ----------
def front_ball():
    b = []
    b.append('<rect x="0" y="0" width="1200" height="300" fill="#cfe9f7"/>')
    b.append(f'<circle cx="1080" cy="90" r="46" fill="#ffd34d" {st()}/>')
    b.append('<rect x="0" y="230" width="1200" height="110" fill="#9fd27b"/>')
    b.append(house(690, 280, 0.8))
    b.append(tree(140, 300, 0.85))
    b.append(tree(1040, 300, 0.75))
    b.append(f'<line x1="0" y1="340" x2="1200" y2="340" {st()}/>')
    # road
    b.append('<rect x="0" y="340" width="1200" height="230" fill="#6b7280"/>')
    for i in range(0, 1200, 140):
        b.append(f'<rect x="{i+20}" y="448" width="80" height="14" rx="5" fill="#ffd34d"/>')
    # curb + sidewalk
    b.append(f'<rect x="-10" y="570" width="1220" height="30" fill="#cbd2db" {st()}/>')
    b.append('<rect x="0" y="600" width="1200" height="200" fill="#eceff3"/>')
    for i in range(160, 1200, 220):
        b.append(f'<line x1="{i}" y1="600" x2="{i-40}" y2="800" stroke="#c9ced6" stroke-width="5"/>')
    # car coming from left (top lane)
    b.append('<g transform="translate(70,345)">'
             f'<path d="M 20 70 L 40 20 Q 50 0 75 0 L 190 0 Q 215 0 228 22 L 250 70 Z" fill="#3a86d9" {st()}/>'
             f'<rect x="0" y="62" width="300" height="70" rx="22" fill="#3a86d9" {st()}/>'
             f'<path d="M 62 60 L 76 22 L 140 22 L 140 60 Z" fill="#bfe3f5" {st()}/>'
             f'<path d="M 158 60 L 158 22 L 200 22 L 218 60 Z" fill="#bfe3f5" {st()}/>'
             f'<circle cx="70" cy="134" r="28" fill="{INK}"/><circle cx="70" cy="134" r="11" fill="#cbd2db"/>'
             f'<circle cx="232" cy="134" r="28" fill="{INK}"/><circle cx="232" cy="134" r="11" fill="#cbd2db"/>'
             f'<circle cx="290" cy="88" r="11" fill="#ffd34d" {st()}/></g>')
    # motion lines behind car
    for yy in (380, 420, 460):
        b.append(f'<line x1="10" y1="{yy}" x2="52" y2="{yy}" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')
    # ball in road
    b.append(f'<circle cx="720" cy="515" r="40" fill="#e63946" {st()}/>'
             f'<path d="M 684 500 Q 720 520 756 500" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>'
             f'<path d="M 690 540 Q 720 525 750 540" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>')
    for (x1, y1, x2, y2) in ((790, 520, 830, 540), (785, 548, 822, 572), (792, 494, 834, 504)):
        b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>')
    # kid on sidewalk looking at ball, at the curb
    b.append(person(900, 770, 0.95, arm="point", flip=True, mouth="o"))
    return svg("".join(b))

def front_juice():
    b = []
    b.append('<rect x="0" y="0" width="1200" height="620" fill="#fdf1d8"/>')
    b.append(f'<rect x="90" y="80" width="260" height="190" fill="#cfe9f7" {st()}/>'
             f'<line x1="220" y1="80" x2="220" y2="270" {st()}/><line x1="90" y1="175" x2="350" y2="175" {st()}/>')
    b.append(f'<rect x="900" y="70" width="190" height="130" rx="10" fill="#ffffff" {st()}/>'
             f'<circle cx="995" cy="135" r="44" fill="#ffffff" {st()}/><line x1="995" y1="135" x2="995" y2="105" {st()}/><line x1="995" y1="135" x2="1018" y2="148" {st()}/>')
    b.append('<rect x="0" y="620" width="1200" height="180" fill="#e6cfa8"/>')
    b.append(f'<line x1="0" y1="620" x2="1200" y2="620" {st()}/>')
    # table
    b.append(f'<rect x="230" y="500" width="34" height="230" fill="#a56d3c" {st()}/>'
             f'<rect x="756" y="500" width="34" height="230" fill="#a56d3c" {st()}/>')
    b.append(f'<rect x="170" y="460" width="680" height="48" rx="12" fill="#c98b52" {st()}/>')
    # plate with sandwich
    b.append(f'<ellipse cx="330" cy="455" rx="95" ry="20" fill="#ffffff" {st()}/>'
             f'<path d="M 280 450 L 330 405 L 380 450 Z" fill="#f2d48f" {st()}/>')
    # tipped cup lying on its side, mouth to the right, juice pouring out
    b.append(f'<path d="M 590 470 C 640 452, 700 450, 760 456 C 805 460, 835 464, 852 466 L 852 482 C 790 484, 690 486, 620 484 C 585 482, 570 476, 590 470 Z" fill="#ffa62b" {st()}/>')
    b.append(f'<path d="M 836 480 C 840 520, 846 560, 838 596 C 834 612, 852 612, 850 596 C 856 560, 852 520, 852 480 Z" fill="#ffa62b" {st()}/>')
    b.append(f'<ellipse cx="872" cy="690" rx="72" ry="20" fill="#ffa62b" {st()}/>')
    b.append(f'<path d="M 470 412 L 590 400 L 590 470 L 470 458 Z" fill="#cdeafc" {st()}/>')
    b.append(f'<path d="M 476 440 L 588 446 L 590 468 L 472 456 Z" fill="#ffa62b"/>')
    b.append(f'<path d="M 470 412 L 590 400 L 590 470 L 470 458 Z" fill="none" {st()}/>')
    b.append(f'<ellipse cx="590" cy="435" rx="16" ry="36" fill="#fff4dc" {st()}/>')
    b.append(f'<path d="M 598 452 C 610 462, 600 468, 616 472" fill="none" stroke="#ffa62b" stroke-width="12" stroke-linecap="round"/>')
    # kid standing beside table, surprised
    b.append(person(1000, 770, 0.95, flip=True, mouth="o", shirt="#2bb3a3"))
    return svg("".join(b))

def alarm(x, y):
    a = [f'<g transform="translate({x},{y})">']
    for i, r in enumerate((70, 95, 120)):
        a.append(f'<path d="M {r*0.7:.0f} {-r*0.7:.0f} A {r} {r} 0 0 1 {r*0.7:.0f} {r*0.7:.0f}" fill="none" stroke="#e63946" stroke-width="8" stroke-linecap="round"/>')
        a.append(f'<path d="M {-r*0.7:.0f} {-r*0.7:.0f} A {r} {r} 0 0 0 {-r*0.7:.0f} {r*0.7:.0f}" fill="none" stroke="#e63946" stroke-width="8" stroke-linecap="round"/>')
    a.append(f'<rect x="-42" y="-55" width="84" height="110" rx="12" fill="#e63946" {st()}/>')
    a.append(f'<rect x="-26" y="-40" width="52" height="34" rx="8" fill="#ffffff" {st()}/>')
    a.append(f'<circle cx="0" cy="22" r="16" fill="#ffd34d" {st()}/>')
    a.append('</g>')
    return "".join(a)

def front_drill():
    b = []
    b.append('<rect x="0" y="0" width="1200" height="620" fill="#e6edfb"/>')
    b.append('<rect x="0" y="620" width="1200" height="180" fill="#d7c3a0"/>')
    b.append(f'<line x1="0" y1="620" x2="1200" y2="620" {st()}/>')
    # whiteboard
    b.append(f'<rect x="60" y="90" width="360" height="210" rx="8" fill="#ffffff" {st()}/>'
             f'<path d="M 100 160 L 200 160 M 100 205 L 260 205 M 100 250 L 180 250" stroke="#9aa6bd" stroke-width="10" stroke-linecap="round"/>')
    # alarm on wall
    b.append(alarm(560, 190))
    # door open on right with exit sign (pictogram, no words)
    b.append(f'<rect x="930" y="250" width="200" height="370" fill="#ffffff" {st()}/>'
             f'<path d="M 930 250 L 1010 290 L 1010 640 L 930 620 Z" fill="#9b6a43" {st()}/>'
             f'<path d="M 1050 380 C 1080 340, 1120 330, 1130 330 L 1130 620 L 1050 620 Z" fill="#a6dd8f"/>')
    b.append(f'<rect x="965" y="170" width="130" height="58" rx="8" fill="#2a9d55" {st()}/>'
             '<g transform="translate(1012,199)" stroke="#ffffff" stroke-width="7" stroke-linecap="round" fill="none">'
             '<circle cx="6" cy="-14" r="6" fill="#ffffff" stroke="none"/><path d="M 2 -4 L -6 10 M 2 -4 L 12 6 M -6 10 L -16 18 M -6 10 L 4 20 M 2 -4 L -10 -2"/></g>'
             '<path d="M 1060 199 L 1082 199 M 1072 189 L 1082 199 L 1072 209" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    # teacher at door pointing out
    b.append(person(860, 775, 1.15, skin="#f1c7a3", hair="#6b3e1f", shirt="#8a5cc7", pants="#3b3f58",
                    arm="point", adult=True, hairstyle="bun"))
    # kids in a line walking toward the door
    b.append(person(640, 780, 0.82, arm="down", mouth="flat"))
    b.append(person(450, 780, 0.82, skin="#e0ac7e", hair="#2b1d16", shirt="#f2a541", pants="#3a4f7a", arm="down", mouth="flat", hairstyle="puffs"))
    b.append(person(260, 780, 0.82, skin="#6e4428", hair="#120c09", shirt="#e76f8b", pants="#2f4a7a", arm="down", mouth="flat"))
    return svg("".join(b))

# ---------- ICONS for response strips (drawn in a 200x200 box centered at 0,0) ----------
def ic_stop():
    import math
    pts = " ".join(f"{80*math.cos(math.radians(22.5+45*i)):.1f},{80*math.sin(math.radians(22.5+45*i)):.1f}" for i in range(8))
    hand = ('<g fill="#ffffff" stroke="none">'
            '<rect x="-30" y="-10" width="60" height="50" rx="16"/>'
            '<rect x="-30" y="-48" width="13" height="50" rx="6"/><rect x="-14" y="-56" width="13" height="58" rx="6"/>'
            '<rect x="2" y="-54" width="13" height="56" rx="6"/><rect x="18" y="-44" width="13" height="46" rx="6"/>'
            '<rect x="-40" y="-8" width="14" height="44" rx="7" transform="rotate(-38 -33 32)"/></g>')
    return f'<polygon points="{pts}" fill="#d62828" {st()}/>' + hand

def ic_look():
    return (f'<ellipse cx="-34" cy="18" rx="30" ry="22" fill="#ffffff" {st()}/><circle cx="-44" cy="20" r="10" fill="{INK}"/>'
            f'<ellipse cx="34" cy="18" rx="30" ry="22" fill="#ffffff" {st()}/><circle cx="24" cy="20" r="10" fill="{INK}"/>'
            f'<path d="M -78 70 L -40 70 M -66 58 L -78 70 L -66 82" fill="none" {st()}/>'
            f'<path d="M 78 70 L 40 70 M 66 58 L 78 70 L 66 82" fill="none" {st()}/>'
            f'<path d="M -34 -60 L -24 -82 L 22 -82 L 34 -60 Z" fill="#3a86d9" {st(5)}/>'
            f'<rect x="-52" y="-64" width="104" height="30" rx="10" fill="#3a86d9" {st(5)}/>'
            f'<circle cx="-28" cy="-32" r="11" fill="{INK}"/><circle cx="28" cy="-32" r="11" fill="{INK}"/>')

def ic_stayout():
    return (f'<rect x="-80" y="-30" width="160" height="60" fill="#6b7280" {st()}/>'
            '<rect x="-60" y="-6" width="40" height="12" rx="4" fill="#ffd34d"/><rect x="20" y="-6" width="40" height="12" rx="4" fill="#ffd34d"/>'
            '<circle cx="0" cy="0" r="78" fill="none" stroke="#d62828" stroke-width="16"/>'
            '<line x1="-55" y1="-55" x2="55" y2="55" stroke="#d62828" stroke-width="16"/>')

def mini_person(x, y, s, shirt, skin="#a86b45", hair="#2b1d16"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-30" y="-60" width="60" height="70" rx="20" fill="{shirt}" {st()}/>'
            f'<circle cx="0" cy="-92" r="32" fill="{skin}" {st()}/>'
            f'<path d="M -32 -94 C -32 -136, 32 -136, 32 -94 C 18 -112, -12 -114, -32 -94 Z" fill="{hair}" {st()}/>'
            f'<circle cx="-11" cy="-90" r="4" fill="{INK}"/><circle cx="11" cy="-90" r="4" fill="{INK}"/></g>')

def ic_tell():
    return (mini_person(-38, 70, 0.75, "#2bb3a3") + mini_person(42, 70, 1.0, "#8a5cc7", skin="#f1c7a3", hair="#6b3e1f") +
            f'<path d="M -88 -80 L -10 -80 Q 0 -80 0 -70 L 0 -40 Q 0 -30 -10 -30 L -50 -30 L -64 -14 L -62 -30 L -88 -30 Q -98 -30 -98 -40 L -98 -70 Q -98 -80 -88 -80 Z" fill="#ffffff" {st()}/>'
            f'<circle cx="-70" cy="-55" r="5" fill="{INK}"/><circle cx="-50" cy="-55" r="5" fill="{INK}"/><circle cx="-30" cy="-55" r="5" fill="{INK}"/>')

def ic_ok():
    return (f'<circle cx="0" cy="0" r="78" fill="#ffd34d" {st()}/>'
            f'<circle cx="-26" cy="-16" r="9" fill="{INK}"/><circle cx="26" cy="-16" r="9" fill="{INK}"/>'
            f'<path d="M -36 18 Q 0 52 36 18" fill="none" {st(8)}/>')

def ic_ask():
    return (mini_person(-30, 80, 0.95, "#2bb3a3") +
            f'<path d="M 4 -96 L 84 -96 Q 96 -96 96 -84 L 96 -36 Q 96 -24 84 -24 L 44 -24 L 26 -6 L 30 -24 L 4 -24 Q -8 -24 -8 -36 L -8 -84 Q -8 -96 4 -96 Z" fill="#ffffff" {st()}/>'
            f'<text x="44" y="-44" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="56" fill="{INK}">?</text>')

def ic_clean():
    return (f'<ellipse cx="0" cy="40" rx="80" ry="26" fill="#ffa62b" {st()}/>'
            f'<g transform="rotate(-18)"><rect x="-50" y="-60" width="100" height="70" rx="10" fill="#7cc6f2" {st()}/>'
            '<path d="M -50 -40 L 50 -40 M -50 -20 L 50 -20" stroke="#ffffff" stroke-width="6"/></g>'
            f'<path d="M 60 -70 l 8 16 l 16 8 l -16 8 l -8 16 l -8 -16 l -16 -8 l 16 -8 Z" fill="#ffd34d" {st(4)}/>')

def ic_lineup():
    return "".join(mini_person(x, 70, 0.7, c) for x, c in ((-58, "#e76f8b"), (0, "#f2a541"), (58, "#2bb3a3"))) + \
        f'<path d="M -80 -70 L 70 -70 M 52 -86 L 72 -70 L 52 -54" fill="none" {st(8)}/>'

def ic_follow():
    return (mini_person(-46, 75, 0.75, "#2bb3a3") + mini_person(40, 75, 1.0, "#8a5cc7", skin="#f1c7a3", hair="#6b3e1f") +
            f'<path d="M -10 -70 L 80 -70 M 62 -86 L 82 -70 L 62 -54" fill="none" {st(8)}/>')

def ic_outside():
    return (f'<rect x="-80" y="-40" width="160" height="110" fill="#a6dd8f" {st()}/>'
            f'<circle cx="46" cy="-60" r="24" fill="#ffd34d" {st()}/>'
            f'<rect x="-46" y="-20" width="12" height="44" fill="#8a5a36" {st(4)}/><circle cx="-40" cy="-34" r="26" fill="#5fae55" {st(4)}/>'
            f'<path d="M -10 40 L 50 40 M 34 26 L 52 40 L 34 54" fill="none" {st(8)}/>')

SIZES = {
    "big": ("BIG DEAL", "#c62828"),
    "little": ("LITTLE DEAL", "#237a3b"),
}

def size_badge(kind):
    if kind == "big":
        return (f'<circle cx="0" cy="0" r="46" fill="#ffffff" {st()}/>'
                '<path d="M 0 -30 L 30 24 L -30 24 Z" fill="#c62828" stroke="#c62828" stroke-width="8" stroke-linejoin="round"/>'
                '<rect x="-4" y="-12" width="8" height="20" rx="3" fill="#ffffff"/><circle cx="0" cy="16" r="4.5" fill="#ffffff"/>')
    return (f'<circle cx="0" cy="0" r="46" fill="#ffffff" {st()}/>'
            '<path d="M -20 2 L -6 16 L 22 -14" fill="none" stroke="#237a3b" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')

def back(title, kind, steps):
    label, color = SIZES[kind]
    b = [f'<rect x="0" y="0" width="{W}" height="190" fill="{color}"/>']
    b.append(f'<g transform="translate(110,95)">{size_badge(kind)}</g>')
    b.append(f'<text x="190" y="118" font-family="{FONT}" font-weight="800" font-size="74" fill="#ffffff" letter-spacing="2">{label}</text>')
    b.append(f'<text x="{W-60}" y="116" text-anchor="end" font-family="{FONT}" font-weight="600" font-size="38" fill="#ffffff">{title}</text>')
    n = len(steps)
    slot = (W - 80) / n
    for i, (icon, word) in enumerate(steps):
        cx = 40 + slot * i + slot / 2
        b.append(f'<rect x="{cx - slot/2 + 14:.0f}" y="235" width="{slot - 28:.0f}" height="470" rx="28" fill="#f6f7f9" stroke="#d5d9e0" stroke-width="4"/>')
        b.append(f'<circle cx="{cx - slot/2 + 52:.0f}" cy="272" r="24" fill="{color}"/>'
                 f'<text x="{cx - slot/2 + 52:.0f}" y="285" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="34" fill="#ffffff">{i+1}</text>')
        b.append(f'<g transform="translate({cx:.0f},440) scale(1.05)">{icon()}</g>')
        lines = word.split("\n")
        for j, ln in enumerate(lines):
            b.append(f'<text x="{cx:.0f}" y="{610 + j*48}" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="{44 if n==4 else 48}" fill="{INK}">{ln}</text>')
        if i < n - 1:
            ax = cx + slot / 2
            b.append(f'<path d="M {ax-12:.0f} 440 L {ax+8:.0f} 470 L {ax-12:.0f} 500" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(f'<text x="{W/2:.0f}" y="760" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="24" fill="#8a93a3">ACT Safety Cards · test card</text>')
    return svg("".join(b))

CARDS = [
    ("01-ball-in-the-road", front_ball, "Ball in the road", "big",
     [(ic_stop, "Stop at\nthe curb"), (ic_look, "Look for\ncars"), (ic_stayout, "Stay out of\nthe road"), (ic_tell, "Tell a\ngrown-up")]),
    ("02-spilled-juice", front_juice, "Spilled juice", "little",
     [(ic_ok, "It's OK"), (ic_ask, "“Can you\nhelp me?”"), (ic_clean, "Clean it\nup")]),
    ("03-fire-drill", front_drill, "Fire drill at school", "big",
     [(ic_stop, "Stop and\nlisten"), (ic_lineup, "Line up"), (ic_follow, "Follow the\nteacher"), (ic_outside, "Go\noutside")]),
]

if __name__ == '__main__':
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    for slug, fr, title, kind, steps in CARDS:
        for side, content in (("front", fr()), ("back", back(title, kind, steps))):
            p = os.path.join(OUT, f"{slug}-{side}")
            open(p + ".svg", "w").write(content)
            cairosvg.svg2png(bytestring=content.encode(), write_to=p + ".png")
    print("done")
