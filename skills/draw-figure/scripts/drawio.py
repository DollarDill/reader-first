"""The drawing helper: draws each reader-first figure to the house bar, and exports one .drawio.svg.

The bar (figures.md, "How to draw it"): a purple letter badge on each part, or on none of them, a blue number badge
on each flow, a status dot on each part (green exists today, amber new), two-way arrows for a flow that goes both ways,
and a framed legend with a sample of every mark.

A part looks like the thing that it stands for: give part() a kind from KINDS, and the legend "shape:<kind>".
With no kind, it is a plain box.

A figure has letters only when its text uses them. Then every part has one: Doc("Name", 1100, 700), a letter for each
part, and ("letter:A", "A part") in the legend. Any other figure has letters=False, as below.

Usage, from a generator script:
    import drawio
    d = drawio.Doc("Name", 1100, 700, letters=False)
    a = d.part(30, 240, 170, 110, None, "You", "Brief, watch, decide", kind="person")
    ...
    d.legend(20, 600, 1060, [("shape:person", "A person"), ("number", "Step, in order")])
    d.export("diagrams/name.drawio.svg")
"""
import os
import shutil
import subprocess
import sys
import tempfile
from xml.sax.saxutils import escape

INK, EDGE, QUIET = "#1E293B", "#475569", "#64748B"
ITEM_FILL, ITEM_STROKE = "#F8FAFC", "#94A3B8"
ACCENT_FILL, ACCENT = "#DBEAFE", "#2563EB"
LETTER = "#7C3AED"                    # purple letter badges
NUMBER = "#2563EB"                    # blue number badges
EXISTS, NEW = "#16A34A", "#F59E0B"    # status dots
# Verdict marks: (fill, stroke, symbol)
MARKS = {"meets": ("#DCFCE7", "#15803D", "✓"), "partly": ("#FEF3C7", "#B45309", "~"),
         "misses": ("#FEE2E2", "#B91C1C", "✗"), "unknown": ("#F1F5F9", "#475569", "?")}

# The kinds of part, and what each one draws
KINDS = {"person": "a stick figure", "agent": "a robot's head", "folder": "a folder, for a repository",
         "database": "a cylinder", "plugin": "a block with two connectors", "script": "a terminal window",
         "documents": "a stack of pages, for text files", "browser": "a window with an address bar",
         "page": "a page with a folded corner, for one document", "speech": "a speech bubble, for a spoken request"}


def q(html):
    return escape(html, {chr(34): "&quot;"})


def badge_style(colour, size=11):
    return (f"ellipse;html=1;aspect=fixed;fillColor={colour};strokeColor=#FFFFFF;strokeWidth=1.5;fontColor=#FFFFFF;"
            f"fontSize={size};fontStyle=1;align=center;verticalAlign=middle;")


def text(size=12, bold=False, color=INK, align="left"):
    return (f"text;html=1;whiteSpace=wrap;align={align};verticalAlign=middle;fontSize={size};"
            f"fontColor={color};fontStyle={1 if bold else 0};strokeColor=none;fillColor=none;")


def part_style(accent=False, dashed=False, valign="middle"):
    fill, stroke, sw = (ACCENT_FILL, ACCENT, 2) if accent else (ITEM_FILL, ITEM_STROKE, 1.25)
    return (f"rounded=1;arcSize=8;html=1;whiteSpace=wrap;fillColor={fill};strokeColor={stroke};strokeWidth={sw};"
            f"align=left;verticalAlign={valign};spacingLeft=24;spacingRight=16;spacingTop=6;fontColor={INK};"
            f"fontSize=12;{'dashed=1;' if dashed else ''}")


class Doc:
    def __init__(self, name, width, height, letters=True):
        """letters=False leaves out every letter badge, for a figure whose text names no part by its letter."""
        self.letters = letters
        self.name, self.width, self.height, self.cells, self.n = name, width, height, [], 2
        self.drawn = {}       # the id of each box and part: (its kind, or None, and its box), for the arrows

    def _id(self):
        self.n += 1
        return f"c{self.n}"

    def box(self, x, y, w, h, html, style, parent="1"):
        i = self._id()
        self.cells.append(f'<mxCell id="{i}" value="{q(html)}" style="{style}" vertex="1" parent="{parent}">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        if parent == "1":
            self.drawn[i] = None, (x, y, w, h)
        return i

    def on_edge(self, edge, pos, dx, dy, w, h, html, style):
        i = self._id()
        self.cells.append(f'<mxCell id="{i}" value="{q(html)}" style="{style}" vertex="1" connectable="0" parent="{edge}">'
                          f'<mxGeometry x="{pos}" width="{w}" height="{h}" relative="1" as="geometry">'
                          f'<mxPoint x="{dx}" y="{dy}" as="offset"/></mxGeometry></mxCell>')

    def badge(self, x, y, label, colour, size=22):
        if colour == LETTER and not self.letters:
            return None
        if not label:
            raise ValueError("a badge needs its letter or number: for a figure with no letters, use Doc(..., letters=False)")
        return self.box(x, y, size, size, label, badge_style(colour, 11 if len(label) < 2 else 9))

    def dot(self, x, y, colour):
        return self.box(x, y, 10, 10, "", f"ellipse;html=1;fillColor={colour};strokeColor=#FFFFFF;strokeWidth=1;")

    def verdict(self, x, y, kind, size=22):
        fill, stroke, sym = MARKS[kind]
        return self.box(x, y, size, size, sym, f"ellipse;html=1;aspect=fixed;fillColor={fill};strokeColor={stroke};"
                        f"strokeWidth=1.5;fontColor={stroke};fontSize=12;fontStyle=1;align=center;verticalAlign=middle;")

    def part(self, x, y, w, h, letter, name, sub="", accent=False, dashed=False, new=False, valign="middle",
             kind=None):
        """A part, as a plain box, or as the kind of thing that it stands for (KINDS). figures.md, "Shapes", gives
        the room that each kind needs. The id of a person is a pair, its figure and its name: pass it to flow() whole."""
        if kind is not None:
            if valign != "middle":
                raise ValueError("valign is for a plain box: a kind sets its own")
            i = self._shape(x, y, w, h, letter, name, sub, accent, dashed, new, kind)
            self.drawn[i] = kind, (x, y, w, h)
            return i
        body = f"<b>{name}</b>" + (f"<br><font color=\"{QUIET}\">{sub}</font>" if sub else "")
        i = self.box(x, y, w, h, body, part_style(accent, dashed, valign))
        self.badge(x - 9, y - 9, letter, LETTER)
        self.dot(x + w - 16, y + 6, NEW if new else EXISTS)
        return i

    def _shape(self, x, y, w, h, letter, name, sub, accent, dashed, new, kind):
        """A part that looks like what it stands for. The style key "kind" tells check() that it is a part."""
        if kind not in KINDS:
            raise ValueError(f"no kind {kind!r}: use one of {', '.join(KINDS)}")
        fill, stroke, sw = (ACCENT_FILL, ACCENT, 2) if accent else (ITEM_FILL, ITEM_STROKE, 1.25)
        dash = "dashed=1;" if dashed else ""
        look = f"html=1;fillColor={fill};strokeColor={stroke};strokeWidth={sw};{dash}"
        body = f"<b>{name}</b>" + (f"<br><font color=\"{QUIET}\">{sub}</font>" if sub else "")
        dot = NEW if new else EXISTS
        if kind == "person":
            fx = x + w / 2 - 20
            figure = self.box(fx, y, 40, 64, "", f"shape=umlActor;kind=person;html=1;outlineConnect=0;fillColor={fill};"
                              f"strokeColor={ACCENT if accent else EDGE};strokeWidth=2;{dash}")
            label = self.box(x, y + 66, w, h - 66, body, f"text;html=1;whiteSpace=wrap;align=center;verticalAlign=top;"
                             f"fontColor={INK};fontSize=12;strokeColor=none;fillColor=none;")
            self.badge(fx - 24, y - 4, letter, LETTER)
            self.dot(fx + 46, y + 2, dot)
            return figure, label
        words = (f"kind={kind};whiteSpace=wrap;align=left;verticalAlign=middle;spacingLeft=24;spacingRight=12;"
                 f"fontColor={INK};fontSize=12;{look}")
        dot_x, dot_y = x + w - 16, y + 6
        if kind == "agent":
            self.box(x + w / 2 - 1, y - 14, 2, 14, "", f"html=1;fillColor={stroke};strokeColor=none;")
            self.box(x + w / 2 - 5, y - 22, 10, 10, "", "ellipse;" + look)
            i = self.box(x, y, w, h, body, f"rounded=1;arcSize=14;spacingTop=22;{words}")
            for ex in (-24, 10):
                self.box(x + w / 2 + ex, y + 10, 14, 14, "", f"ellipse;html=1;fillColor={EDGE};strokeColor=none;")
        elif kind == "database":
            i = self.box(x, y, w, h, body, f"shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=12;{words}")
            dot_y = y + 32
        elif kind == "folder":
            i = self.box(x, y, w, h, body, f"shape=folder;tabWidth=80;tabHeight=16;tabPosition=left;spacingTop=14;{words}")
            dot_y = y + 24
        elif kind == "plugin":
            i = self.box(x, y, w, h, body, f"rounded=1;arcSize=3;{words}")
            for up in (28, 14):              # low on the edge, clear of the letter and of an arrow at mid-height
                self.box(x - 8, y + h - up, 16, 8, "", look)
        elif kind in ("script", "browser"):  # a window: a bar at the top, then a prompt or an address
            i = self.box(x, y, w, h, body, f"rounded=1;arcSize=5;spacingTop=20;{words}")
            self.box(x, y + 20, w, 1, "", f"html=1;fillColor={stroke};strokeColor=none;")
            if kind == "script":
                self.box(x + 18, y + 2, 30, 17, "&gt;_", text(11, True))
            else:
                self.box(x + 22, y + 5, w - 60, 10, "", f"rounded=1;arcSize=50;html=1;fillColor=#FFFFFF;strokeColor={stroke};")
        elif kind == "documents":            # three pages that fill the box, and an unseen frame that the arrows meet
            for o in (10, 5):
                self.box(x + o, y + 10 - o, w - 10, h - 10, "", look)
            self.box(x, y + 10, w - 10, h - 10, body, f"shape=document;size=0.12;{words}")
            i = self.box(x, y, w, h, "", "html=1;fillColor=none;strokeColor=none;")
            y += 10
            dot_x, dot_y = x + w - 26, y + 6
        elif kind == "page":
            i = self.box(x, y, w, h, body, f"shape=note;size=18;{words}")
            dot_x = x + w - 34
        else:                                # speech: the tail hangs 18 px under the bubble
            i = self.box(x, y, w, h + 18, body, f"shape=callout;size=18;position=0.2;position2=0.12;base=22;rounded=1;"
                         f"arcSize=12;{words}")
        self.badge(x - 9, y - 9, letter, LETTER)
        self.dot(dot_x, dot_y, dot)
        return i

    def _end(self, part, at):
        """The cell and the point where an arrow meets a part: (id, (point, px down)). A shape does not fill its cell,
        so the point moves to the edge that a reader sees."""
        kind, (_, _, w, h) = self.drawn.get(part, (None, (0, 0, 0, 0)))
        if kind == "person":       # from below, the arrow meets the name, and from any other side, the figure
            part = part[1 if at and at[1] == 1 else 0]
        if not at:
            return part, None
        dy = 0
        if kind == "agent" and at[1] == 0 and abs(at[0] - 0.5) * w < 8:
            dy = -22               # the top of the antenna
        elif kind == "folder" and at[1] == 0 and at[0] * w > 80:
            dy = 16                # right of the tab
        elif kind == "speech":
            dy = -18 * at[1]       # the cell holds the tail too, under the bubble
        elif kind == "documents" and at[1] == 1:       # the foot is a wave of two curves, as draw.io draws it
            across = min(1, at[0] * w / (w - 10))
            u = across * 2 % 1
            dy = -0.12 * (h - 10) * (0.5 * ((1 - u) ** 2 + u ** 2) + 2 * u * (1 - u) * (1.4 if across > 0.5 else -0.4))
        return part, (at, round(dy, 1) if dy else 0)

    def flow(self, src, dst, num, label, exit=None, entry=None, points=(), pos=0, side="right", dashed=False, both=False):
        """both=True draws a double-headed arrow for a two-way flow, such as a read (AGENTS.md, two-way arrows)."""
        ends = self.drawn.get(src), self.drawn.get(dst)
        if src != dst and all(ends) and any(kind for kind, _ in ends):     # face the first bend, or else the other part
            bends = [(px, py, 0, 0) for px, py in points]
            (_, a), (_, b) = ends
            exit, entry = exit or _facing(a, (bends or [b])[0]), entry or _facing(b, (bends or [a])[-1])
        src, out = self._end(src, exit)
        dst, into = self._end(dst, entry)
        i = self._id()
        colour = ACCENT if dashed else EDGE
        s = (f"edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;strokeColor={colour};"
             f"strokeWidth={2 if dashed else 1.25};{'dashed=1;' if dashed else ''}"
             f"{'startArrow=block;startFill=1;' if both else ''}")
        for word, at in (("exit", out), ("entry", into)):
            if at:
                (ax, ay), dy = at
                s += f"{word}X={ax};{word}Y={ay};{word}Dx=0;{word}Dy={dy};" + (f"{word}Perimeter=0;" if dy else "")
        pts = "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points)
        arr = f'<Array as="points">{pts}</Array>' if points else ""
        self.cells.append(f'<mxCell id="{i}" value="" style="{s}" edge="1" parent="1" source="{src}" target="{dst}">'
                          f'<mxGeometry relative="1" as="geometry">{arr}</mxGeometry></mxCell>')
        self.on_edge(i, pos, -11, -11, 22, 22, num, badge_style(NUMBER))
        tx, ty = {"right": (14, -10), "above": (-60, -34), "below": (-60, 13)}[side]
        align = "left" if side == "right" else "center"
        self.on_edge(i, pos, tx, ty, 120, 20, label,
                     f"text;html=1;align={align};verticalAlign=middle;fontSize=11;fontColor={INK};"
                     f"labelBackgroundColor=#FFFFFF;strokeColor=none;fillColor=none;")
        return i

    def legend(self, x, y, w, items, cols=3):
        """items: (kind, label). kinds: part, accent, dashed, dashedline, oneway, twoway, letter[:sample], number, exists, new, mark, nomark, meets, partly, misses, unknown, shape:<a kind from KINDS>."""
        items = [i for i in items if self.letters or not i[0].startswith("letter")]
        row_h = 28
        rows = (len(items) + cols - 1) // cols
        h = 34 + rows * row_h
        self.box(x, y, w, h, "", f"rounded=1;arcSize=4;html=1;fillColor=#FFFFFF;strokeColor={ITEM_STROKE};strokeWidth=1;")
        self.box(x + 12, y + 6, 100, 20, "Legend", text(11, True, INK))
        cw = (w - 24) / cols
        for k, (kind, label) in enumerate(items):
            cx, cy = x + 12 + (k % cols) * cw, y + 32 + (k // cols) * row_h
            if kind == "part":
                self.box(cx, cy + 2, 26, 16, "", f"rounded=1;html=1;fillColor={ITEM_FILL};strokeColor={ITEM_STROKE};")
            elif kind == "accent":
                self.box(cx, cy + 2, 26, 16, "", f"rounded=1;html=1;fillColor={ACCENT_FILL};strokeColor={ACCENT};strokeWidth=2;")
            elif kind == "dashed":
                self.box(cx, cy + 2, 26, 16, "", f"rounded=1;html=1;fillColor=#FFFFFF;strokeColor={ITEM_STROKE};dashed=1;")
            elif kind.startswith("letter"):
                self.badge(cx + 2, cy, kind.partition(":")[2] or "A", LETTER, 20)
            elif kind == "number":
                self.badge(cx + 2, cy, "1", NUMBER, 20)
            elif kind == "twoway":
                self.box(cx, cy + 4, 26, 12, "", f"shape=doubleArrow;html=1;arrowWidth=0.15;arrowSize=0.3;fillColor={EDGE};strokeColor={EDGE};")
            elif kind == "oneway":
                self.box(cx, cy + 4, 26, 12, "", f"shape=singleArrow;html=1;arrowWidth=0.15;arrowSize=0.3;fillColor={EDGE};strokeColor={EDGE};")
            elif kind == "dashedline":
                self.box(cx, cy + 9, 26, 2, "", f"line;html=1;strokeColor={ACCENT};strokeWidth=2;dashed=1;")
            elif kind == "mark":
                self.box(cx + 6, cy + 3, 14, 14, "", f"ellipse;html=1;fillColor={ACCENT};strokeColor=none;")
            elif kind == "nomark":
                self.box(cx + 10, cy + 7, 6, 6, "", "ellipse;html=1;fillColor=#CBD5E1;strokeColor=none;")
            elif kind.startswith("shape:"):
                self._sample(kind[6:], cx, cy)
            elif kind in MARKS:
                self.verdict(cx + 3, cy, kind, 20)
            elif kind in ("exists", "new"):
                self.dot(cx + 8, cy + 5, EXISTS if kind == "exists" else NEW)
            self.box(cx + 32, cy, cw - 36, 20, label, text(11, color=INK))
        return h

    def _sample(self, kind, x, y):
        """A small drawing of one kind, 26 px wide, for the legend."""
        if kind not in KINDS:
            raise ValueError(f"no kind {kind!r}: use one of {', '.join(KINDS)}")
        s = f"html=1;fillColor={ITEM_FILL};strokeColor={EDGE};"
        solid = f"html=1;fillColor={EDGE};strokeColor=none;"
        key = f"sample={kind};" + s
        if kind == "agent":
            self.box(x + 12, y - 1, 2, 5, "", solid)
            self.box(x + 2, y + 4, 22, 15, "", "rounded=1;arcSize=24;" + key)
            for ex in (7, 15):
                self.box(x + ex, y + 9, 4, 4, "", "ellipse;" + solid)
        elif kind in ("script", "browser"):
            self.box(x, y + 1, 26, 18, "", "rounded=1;arcSize=8;" + key)
            self.box(x, y + 7, 26, 1, "", solid)
            if kind == "script":
                self.box(x + 2, y + 8, 20, 10, "&gt;_", text(8, True))
            if kind == "browser":
                self.box(x + 4, y + 3, 16, 3, "", f"rounded=1;html=1;fillColor=#FFFFFF;strokeColor={EDGE};strokeWidth=0.5;")
        elif kind == "plugin":
            self.box(x + 3, y, 23, 19, "", key)
            for jy in (6, 12):
                self.box(x, y + jy, 7, 3, "", s)
        elif kind == "documents":
            self.box(x + 5, y, 18, 15, "", s)
            self.box(x + 2, y + 3, 18, 16, "", "shape=document;size=0.2;" + key)
        else:
            dx, w, h, shape = {"person": (7, 13, 21, "umlActor;outlineConnect=0"), "database": (0, 26, 19, "cylinder3;size=4"),
                               "folder": (0, 26, 19, "folder;tabWidth=11;tabHeight=4;tabPosition=left"),
                               "page": (4, 18, 19, "note;size=6"),
                               "speech": (0, 26, 19, "callout;size=5;position=0.2;position2=0.1;base=6;rounded=1")}[kind]
            self.box(x + dx, y - (1 if kind == "person" else 0), w, h, "", f"shape={shape};{key}")

    def xml(self):
        """The diagram as draw.io XML."""
        return (f'<mxfile host="drawio"><diagram name="{q(self.name)}"><mxGraphModel grid="1" gridSize="10" '
                f'pageWidth="{self.width}" pageHeight="{self.height}" background="#FFFFFF"><root><mxCell id="0"/>'
                f'<mxCell id="1" parent="0"/>{"".join(self.cells)}</root></mxGraphModel></diagram></mxfile>')

    def export(self, path, fmt="svg", binary=None, verify=True):
        """Write one .drawio.svg with the light theme and the diagram embedded, or a throwaway PNG preview.
        Then run check() on the SVG: on a fault, delete the file and raise FigureError, which names each fault."""
        parent = os.path.dirname(os.path.abspath(path))
        os.makedirs(parent, exist_ok=True)
        fd, tmp = tempfile.mkstemp(suffix=".drawio")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(self.xml())
        try:
            subprocess.run(export_command(tmp, path, binary=binary or find_binary(), fmt=fmt), check=True,
                           capture_output=True)
        finally:
            os.remove(tmp)
        if fmt == "svg" and verify:
            faults = check(path)
            if faults:
                os.remove(path)
                raise FigureError(path, faults)
        return path


def _facing(a, b):
    """The middle of the side of box a that faces box b, as (x, y) from 0 to 1."""
    if a[0] < b[0] + b[2] and b[0] < a[0] + a[2]:
        return (0.5, 1) if b[1] >= a[1] + a[3] else (0.5, 0)
    return (1, 0.5) if b[0] > a[0] else (0, 0.5)


def export_command(src, out, binary, fmt="svg"):
    """The draw.io command line as an argument list, so that no shell reads a path.
    An SVG embeds the diagram, so it opens again for editing. A PNG is a preview only, at 2x."""
    if fmt == "png":
        return [binary, "-x", "-f", "png", "-s", "2", "--theme", "light", "-b", "10", "-o", out, src]
    return [binary, "-x", "-f", "svg", "-e", "--optimize-svg", "--theme", "light", "-b", "10", "-o", out, src]


def find_binary(platform=None, env=None, which=shutil.which):
    """The draw.io desktop binary: $DRAWIO, else the usual path for the platform."""
    platform = platform or sys.platform
    env = os.environ if env is None else env
    if env.get("DRAWIO"):
        return env["DRAWIO"]
    if platform == "darwin":
        return "/Applications/draw.io.app/Contents/MacOS/draw.io"
    if platform.startswith("win"):
        return which("draw.io") or os.path.join(env.get("ProgramFiles", r"C:\Program Files"), "draw.io", "draw.io.exe")
    return which("drawio") or which("draw.io") or "drawio"


# ---- check(): refuse a figure that misses the bar, and name each fault ----

MAX_CANVAS = 1250          # px on the canvas, so 2,500 px in a 2x export
CONTRAST_FLOOR = 4.5       # WCAG 2.2 AA for normal text
CORNER = 18                # px: how far a letter badge's center may sit from its part's top-left corner


class FigureError(Exception):
    """A figure that misses the bar. str() lists each fault on its own line."""

    def __init__(self, path, faults):
        self.path, self.faults = path, faults
        super().__init__(f"{path} misses the bar:\n" + "\n".join(f"- {f}" for f in faults))


def _luminance(hex_color):
    c = hex_color.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    chans = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [ch / 12.92 if ch <= 0.04045 else ((ch + 0.055) / 1.055) ** 2.4 for ch in chans]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(fg, bg):
    """The WCAG contrast ratio of two #RRGGBB colors."""
    hi, lo = sorted((_luminance(fg), _luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def _style(s):
    out = {}
    for item in (s or "").split(";"):
        k, sep, v = item.partition("=")
        if item:
            out[k] = v if sep else True
    return out


def _plain(html):
    import html as h
    import re
    return h.unescape(re.sub(r"<[^>]+>", " ", h.unescape(html or ""))).split()


def _model_root(text):
    """The <root> element of a draw.io diagram, from .drawio XML or a .drawio.svg (plain or compressed)."""
    import base64
    import html as h
    import re
    import urllib.parse
    import xml.etree.ElementTree as ET
    import zlib
    if "<svg" in text[:2000]:
        m = re.search(r'\scontent="([^"]*)"', text)
        if not m:
            raise ValueError("the SVG holds no draw.io diagram: export it with the diagram embedded")
        text = h.unescape(m.group(1))
    diagram = ET.fromstring(text).find(".//diagram")
    model = diagram.find("mxGraphModel")
    if model is None:
        raw = zlib.decompress(base64.b64decode(diagram.text.strip()), -15).decode("utf-8")
        model = ET.fromstring(urllib.parse.unquote(raw))
    return model.find("root")


def _box(cell):
    g = cell.find("mxGeometry")
    if g is None or g.get("relative") == "1":
        return None
    return tuple(float(g.get(k, 0)) for k in ("x", "y", "width", "height"))


def _is_part(st, value):
    """A part: a filled box with a label, not text, a badge, a dot, a line or an arrow sample."""
    if "kind" in st:           # a shape that part() drew, such as a person or a database
        return True
    if not value or "text" in st or "ellipse" in st or "line" in st or "shape" in st:
        return False
    return st.get("fillColor", "#FFFFFF") not in ("none",)


def _words_of(cell, b, vertices):
    """The cell that holds the words of a part. A person's name stands in its own cell, right under the figure."""
    return next((c for c in vertices if not cell.get("value") and c.get("value") and _box(c)
                 and _box(c)[1] == b[1] + b[3] + 2 and _box(c)[0] <= b[0] <= _box(c)[0] + _box(c)[2]), cell)


# The height in px that each kind keeps clear of its words, such as a robot's eyes or a cylinder's top. A page of
# text has a wavy foot, which takes a share of its height.
_CLEAR = {"agent": 30, "database": 28, "folder": 22, "plugin": 4, "script": 24, "browser": 24, "page": 4, "speech": 22}


def _fit(cell, b, kind):
    """How far the words of a shape run past its room, as draw.io wraps them: (px wider, px taller), 0 when they fit.
    For a person, the cell and the box are those of the name under the figure."""
    import re
    size, room, widest, lines, bold = 12, b[2] - (0 if kind == "person" else 36), 0, 0, False
    for part in re.split(r"<br\s*/?>", cell.get("value") or ""):
        used, lines, bold = 0, lines + 1, bold or "<b>" in part
        for word in _plain(part):
            bits = re.split(r"(?<=-)(?=.)", word)          # a line can break after a hyphen
            for n, bit in enumerate(bits):
                wide = text_width(bit, size, bold)
                widest = max(widest, wide)
                if used and used + wide > room:
                    lines, used = lines + 1, 0
                used += wide + (text_width(" ", size) if n == len(bits) - 1 else 0)
        bold = bold and "</b>" not in part
    free = b[3] * 0.76 if kind == "documents" else b[3] - _CLEAR.get(kind, 0)
    return max(0, round(widest - room + 0.49)), max(0, round(lines * size * 1.2 - free + 0.49))


def _vertices(root):
    return [c for c in root.findall("mxCell") if c.get("vertex") == "1"]


def _parts(vertices):
    """Each part of a figure, as (its cell, its box)."""
    return [(c, _box(c)) for c in vertices if _box(c) and c.get("parent") == "1"
            and _is_part(_style(c.get("style")), c.get("value"))]


def _letter_badges(vertices):
    """Each letter badge, the legend's sample too, as (its letter, the x of its center, its y)."""
    out = []
    for c in vertices:
        st, b = _style(c.get("style")), _box(c)
        if b and "ellipse" in st and st.get("fillColor", "").upper() == LETTER.upper() and c.get("value"):
            out.append((" ".join(_plain(c.get("value"))), b[0] + b[2] / 2, b[1] + b[3] / 2))
    return out


def _on_corner(badge, box):
    return abs(badge[1] - box[0]) <= CORNER and abs(badge[2] - box[1]) <= CORNER


def letters(text):
    """The letters on the parts of a figure, from its .drawio XML or .drawio.svg. The legend's sample is not one."""
    vertices = _vertices(_model_root(text))
    return {badge[0] for badge in _letter_badges(vertices) if any(_on_corner(badge, b) for _, b in _parts(vertices))}


def names(text):
    """Each capital that names something in a figure's own words, such as the B of "Option B" or "B. Wait"."""
    import re
    lines = [" ".join(_plain(line)) for c in _model_root(text).iter("mxCell")
             if _style(c.get("style")).get("fillColor") != LETTER
             for line in re.split(r"<br\s*/?>", c.get("value") or "")]
    return {m for line in lines for m in re.findall(r"^([A-Z])[.:)] |(?:^| )([A-Z])$", line) for m in m if m}


def check_model(text):
    """Test the diagram XML: a letter on every part or on none, a dot and a legend sample for each kind of shape, a number on
    each flow, a legend, and text contrast."""
    root = _model_root(text)
    cells = root.findall("mxCell")
    faults = []
    vertices = _vertices(root)
    badges, dots, samples = _letter_badges(vertices), [], set()
    for c in vertices:
        st, b = _style(c.get("style")), _box(c)
        samples.add(st.get("sample"))
        if b and "ellipse" in st and not c.get("value") and st.get("fillColor", "").upper() in (EXISTS, NEW):
            dots.append((b[0] + b[2] / 2, b[1] + b[3] / 2))
    parts = _parts(vertices)
    lettered = any(_on_corner(badge, b) for badge in badges for _, b in parts)
    if badges and not lettered:
        faults.append("a letter badge is in the figure, and no part has one on its top-left corner")
    for c, b in parts:
        kind, words = _style(c.get("style")).get("kind"), _words_of(c, b, vertices)
        name = " ".join(_plain(words.get("value")))[:40]
        holds = any(o is not c and b[0] <= ob[0] and b[1] <= ob[1] and ob[0] + ob[2] <= b[0] + b[2]
                    and ob[1] + ob[3] <= b[1] + b[3] for o, ob in parts)
        if not holds:          # a box that holds other parts is a group, and needs no letter
            if lettered and not any(_on_corner(badge, b) for badge in badges):
                faults.append(f"part \"{name}\" has no letter badge on its top-left corner, and other parts have one")
            if kind and not any(b[0] <= x <= b[0] + b[2] + CORNER and b[1] <= y <= b[1] + b[3] for x, y in dots):
                faults.append(f"part \"{name}\" has no status dot")
            wider, taller = _fit(words, _box(words), kind) if kind else (0, 0)
            for px, way in ((wider, "wider"), (taller, "taller")):
                if px:
                    faults.append(f"text \"{name}\" touches the edge of its {kind} shape: make it {px} px {way}, "
                                  f"or cut words")
    drawn = dict.fromkeys(_style(c.get("style")).get("kind") for c, _ in parts)
    faults += [f"the legend has no sample of the {kind} shape: add \"shape:{kind}\"" for kind in drawn
               if kind and kind not in samples]
    flows = [c for c in cells if c.get("edge") == "1" and c.get("source") and c.get("target")
             and not (_style(c.get("style")).get("endArrow") == "none"
                      and _style(c.get("style")).get("startArrow", "none") == "none")]
    for e in flows:
        badge = any(v.get("parent") == e.get("id") and "ellipse" in _style(v.get("style")) and v.get("value")
                    for v in vertices)
        if not badge:
            faults.append(f"flow {e.get('id')} has no number badge")
    if not any(" ".join(_plain(c.get("value"))).lower() == "legend" for c in vertices):
        faults.append("the figure has no framed legend")
    for c in vertices:
        words = _plain(c.get("value"))
        if not words:
            continue
        st, b = _style(c.get("style")), _box(c)
        fg = st.get("fontColor", "#000000")
        bg = st.get("fillColor") if st.get("fillColor") not in (None, "none") else st.get("labelBackgroundColor")
        if bg in (None, "none") and b:
            holders = [pb for _, pb in parts if pb[0] <= b[0] and pb[1] <= b[1] and b[0] + b[2] <= pb[0] + pb[2]
                       and b[1] + b[3] <= pb[1] + pb[3]]
            holder = min(holders, key=lambda pb: pb[2] * pb[3]) if holders else None
            bg = next((_style(pc.get("style")).get("fillColor") for pc, pb in parts if pb == holder), None) if holder else None
        bg = bg if bg not in (None, "none") else "#FFFFFF"
        if fg.startswith("#") and bg.startswith("#") and contrast(fg, bg) < CONTRAST_FLOOR:
            faults.append(f"text \"{' '.join(words)[:40]}\" has contrast {contrast(fg, bg):.1f}:1 with its fill, "
                          f"under the {CONTRAST_FLOOR}:1 floor")
    return faults


def _segments(d):
    """The straight segments of an SVG path that uses M, L, H, V and their relative forms."""
    import re
    segs, x, y = [], 0.0, 0.0
    for cmd, args in re.findall(r"([MLHVmlhv])([^MLHVmlhvCcQqZzAa]*)", d):
        nums = [float(n) for n in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", args)]
        step = 1 if cmd in "HVhv" else 2
        for i in range(0, len(nums) - step + 1, step):
            nx, ny = x, y
            if cmd == "M" or cmd == "L":
                nx, ny = nums[i], nums[i + 1]
            elif cmd == "m" or cmd == "l":
                nx, ny = x + nums[i], y + nums[i + 1]
            elif cmd == "H":
                nx = nums[i]
            elif cmd == "h":
                nx = x + nums[i]
            elif cmd == "V":
                ny = nums[i]
            elif cmd == "v":
                ny = y + nums[i]
            if cmd not in "Mm" or i > 0:
                segs.append((x, y, nx, ny))
            x, y = nx, ny
    return segs


def _seg_hits_box(s, b):
    """True when a segment passes through the inside of a box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = s
    t0, t1 = 0.0, 1.0
    dx, dy = x1 - x0, y1 - y0
    for p, q in ((-dx, x0 - b[0]), (dx, b[2] - x0), (-dy, y0 - b[1]), (dy, b[3] - y0)):
        if p == 0:
            if q <= 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 >= t1:
                return False
    return True


def _overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _inside(a, b, slack=0.5):
    return a[0] >= b[0] - slack and a[1] >= b[1] - slack and a[2] <= b[2] + slack and a[3] <= b[3] + slack


# Helvetica glyph widths, in 1/1000 em, for the printable ASCII characters 32 to 126 (Adobe's core font metrics).
# draw.io sets every label in Helvetica, so a label's width is the sum of its glyphs.
_HELV = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556, 556,
         556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556, 1015, 667, 667, 722, 722, 667, 611, 778, 722, 278,
         500, 667, 556, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469,
         556, 333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500,
         278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]
_HELV_BOLD = [278, 333, 474, 556, 556, 889, 722, 238, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556,
              556, 556, 556, 556, 556, 556, 333, 333, 584, 584, 584, 611, 975, 722, 722, 722, 722, 667, 611, 778,
              722, 278, 556, 722, 611, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 333,
              278, 333, 584, 556, 333, 556, 611, 556, 611, 556, 333, 611, 611, 278, 278, 556, 278, 889, 611, 611,
              611, 611, 389, 556, 333, 611, 556, 778, 556, 556, 500, 389, 280, 389, 584]


def text_width(text, size, bold=False):
    """The width in px of one line of text in Helvetica. A character outside ASCII counts as a digit."""
    table = _HELV_BOLD if bold else _HELV
    return sum(table[ord(ch) - 32] if 32 <= ord(ch) <= 126 else 556 for ch in text) * size / 1000


def _labels(svg_text):
    """Each rendered label: (its words, its box), with the width from Helvetica's glyph widths."""
    import html as h
    import re
    out = []
    for fo in re.findall(r"<foreignObject.*?</foreignObject>", svg_text, re.S):
        m = re.search(r"justify-content:unsafe ([\w-]+);width:(\d+(?:\.\d+)?)px;height:\d+(?:\.\d+)?px;"
                      r"padding-top:(-?\d+(?:\.\d+)?)px;margin-left:(-?\d+(?:\.\d+)?)px", fo)
        if not m:
            continue
        justify, width, top, left = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))
        size = float((re.findall(r"font-size:(\d+(?:\.\d+)?)px", fo) or ["12"])[-1])
        all_bold = "font-weight:bold" in fo
        lines = [(" ".join(_plain(part)), all_bold or "<b>" in part) for part in re.split(r"<br\s*/?>", fo)]
        lines = [(ln, b) for ln, b in lines if ln]
        if not lines:
            continue
        w = max(text_width(ln, size, b) for ln, b in lines)
        if width > 1:
            w = min(w, width)
        hgt = len(lines) * size * 1.2
        span = width if width > 1 else 0
        x = {"center": left + span / 2 - w / 2, "flex-start": left, "flex-end": left + span - w}.get(justify, left)
        y = top - hgt / 2 if "align-items:unsafe center" in fo else top
        out.append((h.unescape(" ".join(ln for ln, _ in lines)), (x, y, x + w, y + hgt)))
    return out


def check_rendered(svg_text):
    """Test the exported SVG: its width, and any text that touches a line, a shape or other text."""
    import re
    faults = []
    m = re.search(r'<svg[^>]*\swidth="(\d+(?:\.\d+)?)', svg_text)
    if m and float(m.group(1)) > MAX_CANVAS:
        w = float(m.group(1))
        faults.append(f"the figure is {w:,.0f} px wide, so {2 * w:,.0f} px in a 2x export: over 2,500 px. "
                      f"Keep the canvas to {MAX_CANVAS:,} px")
    body = svg_text[svg_text.find(">", svg_text.find("<svg")) + 1:]
    segs = []
    for d in re.findall(r'<path[^>]*\sd="([^"]+)"', body):
        segs += _segments(d)
    shapes, badges = [], []
    for r in re.finditer(r"<rect([^>]*)>", body):
        a = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', r.group(1)))
        if a.get("fill", "") == "none" and a.get("stroke", "none") == "none":
            continue
        try:
            x, y, w, h = (float(a.get(k, 0)) for k in ("x", "y", "width", "height"))
        except ValueError:          # the page background: width="100%"
            continue
        shapes.append((x, y, x + w, y + h))
    for e in re.finditer(r"<ellipse([^>]*)>", body):
        a = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', e.group(1)))
        cx, cy, rx, ry = (float(a.get(k, 0)) for k in ("cx", "cy", "rx", "ry"))
        badges.append((cx - rx, cy - ry, cx + rx, cy + ry))
    labels = _labels(body)
    free = []
    for words, b in labels:
        if any(_inside(b, e, slack=2) for e in badges):
            continue
        held = any(_inside(b, s) for s in shapes)
        hit_line = next((s for s in segs if _seg_hits_box(s, b)), None)
        if hit_line:
            faults.append(f"text \"{words[:40]}\" touches a line")
            continue
        if not held:
            for s in shapes + badges:
                if _overlap(b, s) and not _inside(s, b):
                    faults.append(f"text \"{words[:40]}\" touches a shape")
                    break
            free.append((words, b))
    for i, (w1, b1) in enumerate(free):
        for w2, b2 in free[i + 1:]:
            if _overlap(b1, b2):
                faults.append(f"text \"{w1[:40]}\" touches text \"{w2[:40]}\"")
    return faults


def check(path):
    """Every fault of a .drawio.svg against the bar: [] when it passes."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return check_model(text) + check_rendered(text)
