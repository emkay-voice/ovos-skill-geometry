# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The pictures of the glossary's terms and shapes, drawn as SVG.

    figure_svg("rhombus")                       # a whole picture
    figure("rectangle", {"length": 5, "width": 3}, mark="area")  # the body only

White lines on a dark screen, like the rest of Emkay; what a picture is
about (the radius of a circle, the area of a rectangle, the hypotenuse) is
blue. The measures given are written on the figure as numbers, and an
unknown measure as "?" - numbers and "?" read the same in every language, so
one picture serves them all. The figure keeps to the box y 50-330 of a
400 x 400 picture, leaving room above and below for what a quiz adds
(progress, the answer).

`figure()` returns the body for ovos-skill-geometry-practice to build on;
`figure_svg()` the finished picture, and `data_uri()` it ready for a screen.
"""
import base64
import math

WHITE, GREY, DIM, BLUE = "#fff", "#6f6f6f", "#3a3a3a", "#22a7f0"
GREEN, RED = "#7ee0a0", "#ff6b6b"
FONT = "system-ui,sans-serif"
CX, CY = 200, 190          # the middle of the figure's box
BOX_W, BOX_H = 300, 240    # what a figure may fill

COMMA_LANGS = ("da", "de", "es", "fr", "it", "nl", "pt", "ca", "gl", "eu", "sv", "nb", "no")


def num(value, lang="en-us"):
    """A measure as it is written in `lang`: 2 decimals at most, no ".0",
    and a decimal comma where the language writes one."""
    rounded = round(float(value), 2)
    text = str(int(rounded)) if rounded == int(rounded) else f"{rounded:g}"
    if lang and lang.split("-")[0].lower() in COMMA_LANGS:
        text = text.replace(".", ",")
    return text


def svg(body, w=400, h=400):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" fill="none" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            f'<rect width="{w}" height="{h}" fill="#000"/>{body}</svg>\n')


def data_uri(picture):
    return "data:image/svg+xml;base64," + base64.b64encode(picture.encode("utf-8")).decode("ascii")


def text(x, y, s, size=24, fill=WHITE, anchor="middle", weight="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" '
            f'font-family="{FONT}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')


def _pts(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def poly(points, stroke=WHITE, width=6, fill="none", opacity=1.0, dash=None):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polygon points="{_pts(points)}" stroke="{stroke}" stroke-width="{width}" '
            f'fill="{fill}" fill-opacity="{opacity}"{extra}/>')


def line(a, b, stroke=WHITE, width=6, dash=None):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{stroke}" '
            f'stroke-width="{width}"{extra}/>')


def dot(p, r=7, fill=WHITE):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{fill}"/>'


def ellipse_arc(cx, cy, rx, ry, front=True, stroke=WHITE, width=6, dash=None):
    """The near (lower) or far (upper) half of a flat ellipse."""
    sweep = 0 if front else 1
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{cx - rx:.1f} {cy:.1f}A{rx:.1f} {ry:.1f} 0 0 {sweep} {cx + rx:.1f} {cy:.1f}" '
            f'stroke="{stroke}" stroke-width="{width}"{extra}/>')


def tick(a, b, stroke=WHITE):
    """A small mark across the middle of a side: sides with the same mark are
    equally long."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    px, py = -dy / n * 10, dx / n * 10
    return line((mx - px, my - py), (mx + px, my + py), stroke, 4)


def right_angle(corner, d1, d2, size=18, stroke=WHITE):
    """The little square in a right angle; d1, d2 point along its two sides."""
    (x, y), (ax, ay), (bx, by) = corner, d1, d2
    p1 = (x + ax * size, y + ay * size)
    p2 = (x + ax * size + bx * size, y + ay * size + by * size)
    p3 = (x + bx * size, y + by * size)
    return f'<path d="M{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}L{p3[0]:.1f} {p3[1]:.1f}" stroke="{stroke}" stroke-width="3"/>'


def label(value, lang):
    if value is None:
        return None
    return "?" if value == "?" else num(value, lang)


def _style(mark, what):
    """Stroke and fill for a figure's outline: blue fill for an area or a
    volume, a blue outline for a perimeter or a circumference."""
    if mark in ("area", "volume"):
        return {"stroke": WHITE, "fill": BLUE, "opacity": 0.35}
    if mark in ("perimeter", "circumference", "outline"):
        return {"stroke": BLUE, "fill": "none", "opacity": 1.0, "width": 8}
    return {"stroke": WHITE, "fill": "none", "opacity": 1.0}


# ---------------------------------------------------------------------------
# Flat shapes
# ---------------------------------------------------------------------------

def rectangle(length=8, width=5, mark=None, lang="en-us", labels=True, diagonal=False):
    s = min(BOX_W / length, (BOX_H - 30) / width)
    w, h = length * s, width * s
    x0, y0 = CX - w / 2, CY - h / 2
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    st = _style(mark, "rectangle")
    out = poly(pts, st["stroke"], st.get("width", 6), st["fill"], st["opacity"])
    if diagonal:
        out += line(pts[0], pts[2], BLUE, 7)
    if labels:
        out += text(CX, y0 + h + 36, label(length, lang), 28)
        out += text(x0 + w + 16, CY + 10, label(width, lang), 28, anchor="start")
    return out


def square(side=5, mark=None, lang="en-us", labels=True, diagonal=False):
    size = BOX_H - 30
    x0, y0 = CX - size / 2, CY - size / 2
    pts = [(x0, y0), (x0 + size, y0), (x0 + size, y0 + size), (x0, y0 + size)]
    st = _style(mark, "square")
    out = poly(pts, st["stroke"], st.get("width", 6), st["fill"], st["opacity"])
    out += "".join(tick(pts[i], pts[(i + 1) % 4], GREY) for i in range(4))
    if diagonal:
        out += line(pts[0], pts[2], BLUE, 7)
    if labels:
        out += text(CX, y0 + size + 36, label(side, lang), 28)
    return out


def triangle(base=8, height=5, mark=None, lang="en-us", labels=True, show_height=True):
    s = min(BOX_W / base, (BOX_H - 20) / height)
    w, h = base * s, height * s
    x0, yb = CX - w / 2, CY + h / 2
    apex = (x0 + w * 0.35, yb - h)
    pts = [(x0, yb), (x0 + w, yb), apex]
    st = _style(mark, "triangle")
    out = poly(pts, st["stroke"], st.get("width", 6), st["fill"], st["opacity"])
    if show_height:
        foot = (apex[0], yb)
        out += line(apex, foot, GREY, 4, dash="10 9")
        out += right_angle(foot, (1, 0), (0, -1), 14, GREY)
    if labels:
        out += text(CX, yb + 36, label(base, lang), 28)
        if show_height:
            out += text(apex[0] - 14, yb - h / 2 + 10, label(height, lang), 28, anchor="end")
    return out


def circle(radius=5, mark=None, lang="en-us", labels=True, show="radius"):
    r = BOX_H / 2 - 6
    st = _style(mark, "circle")
    out = (f'<circle cx="{CX}" cy="{CY}" r="{r:.1f}" stroke="{st["stroke"]}" '
           f'stroke-width="{st.get("width", 6)}" fill="{st["fill"]}" fill-opacity="{st["opacity"]}"/>')
    centre = (CX, CY)
    if show == "radius":
        out += line(centre, (CX + r, CY), BLUE if mark == "radius" else GREY, 6 if mark == "radius" else 4)
    elif show == "diameter":
        out += line((CX - r, CY), (CX + r, CY), BLUE, 7)
    out += dot(centre, 6, WHITE)
    if labels and show == "radius":
        out += text(CX + r / 2, CY - 14, label(radius, lang), 28)
    return out


def right_triangle(leg_a=3, leg_b=4, hyp=None, mark="hypotenuse", lang="en-us", labels=True,
                   squares=False):
    """Leg a stands up on the left, leg b lies along the bottom, the right
    angle between them. hyp="?" asks for the hypotenuse; with squares the
    square on every side is drawn too - Pythagoras' a² + b² = c² to see."""
    # in the triangle's own units first (right angle at 0,0), then fitted
    if squares:
        xs, ys = (-leg_a, leg_b + leg_a), (-leg_a - leg_b, leg_b)
        box_w, box_h = BOX_W + 20, BOX_H + 40
    else:
        xs, ys = (0, leg_b), (-leg_a, 0)
        box_w, box_h = BOX_W - 60, BOX_H - 40
    s = min(box_w / (xs[1] - xs[0]), box_h / (ys[1] - ys[0]))
    x0 = CX - (xs[0] + xs[1]) / 2 * s
    yb = CY - (ys[0] + ys[1]) / 2 * s
    a, b = leg_a * s, leg_b * s
    top, corner, right = (x0, yb - a), (x0, yb), (x0 + b, yb)
    out = ""
    if squares:
        out += poly([corner, top, (x0 - a, yb - a), (x0 - a, yb)], GREY, 3, GREY, 0.25)
        out += poly([corner, right, (x0 + b, yb + b), (x0, yb + b)], GREY, 3, GREY, 0.25)
        out += poly([top, right, (right[0] + a, right[1] - b), (top[0] + a, top[1] - b)],
                    BLUE, 3, BLUE, 0.25)
    out += line(corner, top, WHITE, 6) + line(corner, right, WHITE, 6)
    hyp_colour = BLUE if mark == "hypotenuse" else WHITE
    out += line(top, right, hyp_colour, 7 if mark == "hypotenuse" else 6)
    out += right_angle(corner, (0, -1), (1, 0), 18, GREY)
    if labels and squares:
        # the area of each square in it: a² + b² = c² to see
        out += text(x0 - a / 2, yb - a / 2 + 10, f"{label(leg_a, lang)}²", 28)
        out += text(x0 + b / 2, yb + b / 2 + 10, f"{label(leg_b, lang)}²", 28)
        hx, hy = (top[0] + right[0] + a) / 2, (top[1] + right[1] - b) / 2
        out += text(hx, hy + 10, f"{label(hyp, lang)}²" if hyp is not None else "?", 30,
                    BLUE, weight="bold")
    elif labels:
        out += text(x0 - 14, yb - a / 2 + 10, label(leg_a, lang), 28, anchor="end")
        out += text(x0 + b / 2, yb + 36, label(leg_b, lang), 28)
        if hyp is not None:
            out += text(x0 + b / 2 + 18, yb - a / 2 - 8, label(hyp, lang), 30,
                        BLUE if hyp == "?" else WHITE, anchor="start", weight="bold")
    return out


def regular(n, mark=None, rotate=-90, r=None):
    r = r or BOX_H / 2 + 6
    pts = [(CX + r * math.cos(math.radians(rotate + i * 360 / n)),
            CY + 8 + r * math.sin(math.radians(rotate + i * 360 / n))) for i in range(n)]
    st = _style(mark, "polygon")
    out = poly(pts, st["stroke"], st.get("width", 6), st["fill"], st["opacity"])
    return out + "".join(tick(pts[i], pts[(i + 1) % n], GREY) for i in range(n))


def rhombus(mark=None):
    pts = [(CX, CY - 110), (CX + 150, CY), (CX, CY + 110), (CX - 150, CY)]
    st = _style(mark, "rhombus")
    out = poly(pts, st["stroke"], st.get("width", 6), st["fill"], st["opacity"])
    return out + "".join(tick(pts[i], pts[(i + 1) % 4], GREY) for i in range(4))


# ---------------------------------------------------------------------------
# Solids - hidden edges dashed and grey
# ---------------------------------------------------------------------------

def box(w=180, h=150, d=90, mark=None):
    """A cube or a rectangular prism in oblique view."""
    ox, oy = d * 0.7, -d * 0.55
    x0, y0 = CX - (w + ox) / 2, CY + (h - oy) / 2 - 10
    f = [(x0, y0), (x0 + w, y0), (x0 + w, y0 - h), (x0, y0 - h)]           # front
    bk = [(x + ox, y + oy) for x, y in f]                                    # back
    fill = mark == "volume"
    out = ""
    if fill:
        out += poly([f[0], f[1], bk[1], bk[2], bk[3], f[3]], "none", 0, BLUE, 0.35)
    hidden = [(bk[0], bk[1]), (bk[0], bk[3]), (bk[0], f[0])]
    out += "".join(line(a, b, GREY, 4, "10 9") for a, b in hidden)
    out += poly(f, WHITE, 6)
    out += line(f[1], bk[1]) + line(f[2], bk[2]) + line(f[3], bk[3])
    out += line(bk[1], bk[2]) + line(bk[2], bk[3])
    return out


def cylinder(mark=None):
    rx, ry, h = 110, 32, 190
    top, bot = CY - h / 2, CY + h / 2
    out = ""
    if mark == "volume":
        out += (f'<path d="M{CX - rx} {top}V{bot}A{rx} {ry} 0 0 0 {CX + rx} {bot}V{top}Z" '
                f'fill="{BLUE}" fill-opacity=".35"/>')
    out += f'<ellipse cx="{CX}" cy="{top}" rx="{rx}" ry="{ry}" stroke="{WHITE}" stroke-width="6"/>'
    out += line((CX - rx, top), (CX - rx, bot)) + line((CX + rx, top), (CX + rx, bot))
    out += ellipse_arc(CX, bot, rx, ry, True)
    out += ellipse_arc(CX, bot, rx, ry, False, GREY, 4, "10 9")
    return out


def cone():
    rx, ry = 120, 34
    apex, by = (CX, CY - 120), CY + 105
    out = line(apex, (CX - rx, by)) + line(apex, (CX + rx, by))
    out += ellipse_arc(CX, by, rx, ry, True)
    out += ellipse_arc(CX, by, rx, ry, False, GREY, 4, "10 9")
    out += line(apex, (CX, by), GREY, 3, "8 8")
    return out


def sphere():
    r = 125
    out = f'<circle cx="{CX}" cy="{CY}" r="{r}" stroke="{WHITE}" stroke-width="6"/>'
    out += ellipse_arc(CX, CY, r, 36, True, GREY, 4)
    out += ellipse_arc(CX, CY, r, 36, False, GREY, 4, "10 9")
    return out


def pyramid():
    base = [(CX - 140, CY + 95), (CX + 70, CY + 95), (CX + 140, CY + 35), (CX - 70, CY + 35)]
    apex = (CX, CY - 125)
    out = line(base[3], base[0], GREY, 4, "10 9") + line(base[3], base[2], GREY, 4, "10 9")
    out += line(apex, base[3], GREY, 4, "10 9")
    out += line(base[0], base[1]) + line(base[1], base[2])
    out += line(apex, base[0]) + line(apex, base[1]) + line(apex, base[2])
    return out


# ---------------------------------------------------------------------------
# The glossary
# ---------------------------------------------------------------------------

def angle_figure():
    v = (CX - 120, CY + 90)
    a, b = (CX + 140, CY + 90), (CX + 80, CY - 120)
    out = line(v, a) + line(v, b)
    r = 80
    ang = math.atan2(b[1] - v[1], b[0] - v[0])
    end = (v[0] + r * math.cos(ang), v[1] + r * math.sin(ang))
    out += (f'<path d="M{v[0] + r:.1f} {v[1]:.1f}A{r} {r} 0 0 0 {end[0]:.1f} {end[1]:.1f}" '
            f'stroke="{BLUE}" stroke-width="7"/>')
    return out + dot(v, 7)


def vertex_figure():
    pts = [(CX - 140, CY + 100), (CX + 140, CY + 100), (CX - 30, CY - 120)]
    return poly(pts) + "".join(dot(p, 14, BLUE) for p in pts)


def figure(key, dims=None, mark=None, lang="en-us", labels=True, hyp=None):
    """The body of the picture for a glossary key ("rhombus", "radius", ...).
    dims (numbers or "?") are written on the shape; mark is what to colour:
    "area", "perimeter", "circumference", "volume", "hypotenuse"."""
    dims = dims or {}
    if key == "rectangle":
        return rectangle(dims.get("length", 8), dims.get("width", 5), mark, lang, labels and bool(dims))
    if key == "square":
        return square(dims.get("side", 5), mark, lang, labels and bool(dims))
    if key == "triangle":
        return triangle(dims.get("base", 8), dims.get("height", 5), mark, lang, labels and bool(dims),
                        show_height=bool(dims) or mark == "area")
    if key == "circle":
        return circle(dims.get("radius", 5), mark, lang, labels and bool(dims),
                      show="radius" if dims else None)
    if key == "right_triangle":
        return right_triangle(dims.get("leg_a", 3), dims.get("leg_b", 4), hyp, mark, lang,
                              labels and bool(dims))
    if key == "pythagorean":
        return right_triangle(dims.get("leg_a", 3), dims.get("leg_b", 4), hyp or dims.get("hypotenuse", 5),
                              "hypotenuse", lang, True, squares=True)
    simple = {
        "pentagon": lambda: regular(5, mark),
        "hexagon": lambda: regular(6, mark, rotate=0, r=BOX_H / 2 + 4),
        "rhombus": lambda: rhombus(mark),
        "cube": lambda: box(170, 170, 100, mark),
        "rectangular_prism": lambda: box(220, 130, 90, mark),
        "cylinder": lambda: cylinder(mark),
        "cone": cone,
        "sphere": sphere,
        "pyramid": pyramid,
        "radius": lambda: circle(mark="radius", labels=False, show="radius"),
        "diameter": lambda: circle(labels=False, show="diameter"),
        "circumference": lambda: circle(mark="circumference", labels=False, show=None),
        "area": lambda: rectangle(8, 5, "area", labels=False),
        "perimeter": lambda: rectangle(8, 5, "perimeter", labels=False),
        "volume": lambda: box(170, 170, 100, "volume"),
        "hypotenuse": lambda: right_triangle(3, 4, None, "hypotenuse", labels=False),
        "vertex": vertex_figure,
        "angle": angle_figure,
        "diagonal": lambda: rectangle(8, 5, None, labels=False, diagonal=True),
    }
    if key in simple:
        return simple[key]()
    return ""


def figure_svg(key, dims=None, mark=None, lang="en-us", hyp=None):
    return svg(figure(key, dims, mark, lang, hyp=hyp))


def has_figure(key):
    return bool(figure(key))


def equation(shape, prop, dims, value, lang="en-us"):
    """How the answer is worked out, in numbers only ("5 × 3 = 15"), so it
    reads the same in every language."""
    n = lambda v: num(v, lang)  # noqa: E731
    v = n(value)
    exact = abs(value - round(value, 2)) < 1e-9
    eq = "=" if exact else "≈"
    if shape == "rectangle":
        l, w = n(dims["length"]), n(dims["width"])
        return f"{l} × {w} = {v}" if prop == "area" else f"2 × ({l} + {w}) = {v}"
    if shape == "square":
        s = n(dims["side"])
        return f"{s} × {s} = {v}" if prop == "area" else f"4 × {s} = {v}"
    if shape == "triangle":
        return f"½ × {n(dims['base'])} × {n(dims['height'])} = {v}"
    if shape == "circle":
        r = n(dims["radius"])
        return f"π × {r}² {eq} {v}" if prop == "area" else f"2 × π × {r} {eq} {v}"
    if shape == "pythagorean":
        a, b = n(dims["leg_a"]), n(dims["leg_b"])
        return f"√({a}² + {b}²) {eq} {v}"
    return f"= {v}"
