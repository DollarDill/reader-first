"""Tests for drawio.py, the drawing helper that draws every figure to the house bar.

Run: python3 -m unittest discover -s skills/draw-figure/scripts
"""
import os
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import drawio  # noqa: E402



def cell_with(doc, *parts):
    """The first cell whose XML holds every string in parts, or None."""
    return next((c for c in doc.cells if all(p in c for p in parts)), None)


class TestPart(unittest.TestCase):
    def test_part_draws_a_letter_badge_and_a_status_dot(self):
        d = drawio.Doc("t", 400, 300)
        d.part(40, 40, 200, 70, "A", "You", "Brief, watch, decide")
        self.assertIsNotNone(cell_with(d, 'value="A"', f"fillColor={drawio.LETTER}"))
        self.assertIsNotNone(cell_with(d, f"fillColor={drawio.EXISTS}"))
        self.assertIsNotNone(cell_with(d, "You", "Brief, watch, decide"))

    def test_a_new_part_has_the_new_dot(self):
        d = drawio.Doc("t", 400, 300)
        d.part(40, 40, 200, 70, "B", "Brief", new=True)
        self.assertIsNotNone(cell_with(d, f"fillColor={drawio.NEW}"))
        self.assertIsNone(cell_with(d, f"fillColor={drawio.EXISTS}"))

    def test_the_accent_part_has_the_accent_border(self):
        d = drawio.Doc("t", 400, 300)
        d.part(40, 40, 200, 70, "C", "Queue", accent=True)
        self.assertIsNotNone(cell_with(d, "Queue", f"strokeColor={drawio.ACCENT}"))


def kinds_doc(legend=True, h=96):
    """A figure with one part of each kind, two flows that meet the person, and a legend that samples each kind."""
    d = drawio.Doc("t", 1100, 700)
    ids = {}
    for n, kind in enumerate(drawio.KINDS):
        ids[kind] = d.part(40 + n % 4 * 265, 60 + n // 4 * 160, 200, h if kind != "person" else 110, "ABCDEFGHIJ"[n],
                           f"The {kind}", "What it does here", kind=kind, new=n % 2 == 1)
    d.flow(ids["person"], ids["agent"], "1", "", exit=(1, 0.5), entry=(0, 0.5))
    d.flow(ids["person"], ids["plugin"], "2", "", exit=(0.5, 1), entry=(0.5, 0))
    items = [("letter:A", "A part"), ("number", "A step"), ("exists", "Exists today"), ("new", "New")]
    d.legend(20, 540, 1060, items + ([(f"shape:{k}", f"One {k}") for k in drawio.KINDS] if legend else []), cols=5)
    return d, ids


class TestKinds(unittest.TestCase):
    """A part looks like the thing that it stands for, and check() holds it to the same bar as a plain box."""

    def test_each_kind_has_its_letter_dot_and_text_and_passes_the_check(self):
        d, _ = kinds_doc()
        self.assertEqual(drawio.check_model(d.xml()), [])
        for kind in drawio.KINDS:
            self.assertIsNotNone(cell_with(d, f"The {kind}", "What it does here"), kind)

    def test_no_two_kinds_draw_the_same_cells(self):
        drawn = set()
        for kind in (None, *drawio.KINDS):
            d = drawio.Doc("t", 400, 300)
            d.part(40, 40, 200, 110, "A", "One", kind=kind)
            drawn.add("".join(d.cells).replace(f"kind={kind};", ""))
        self.assertEqual(len(drawn), len(drawio.KINDS) + 1)

    def test_a_kind_that_does_not_exist_is_refused_with_the_list(self):
        with self.assertRaises(ValueError) as ctx:
            drawio.Doc("t", 400, 300).part(40, 40, 200, 70, "A", "One", kind="robot")
        self.assertIn("agent", str(ctx.exception))

    def test_an_arrow_meets_a_person_at_the_figure_from_the_side_and_at_the_name_from_below(self):
        d, ids = kinds_doc()
        figure, name = ids["person"]
        self.assertIn(f'source="{figure}"', cell_with(d, 'edge="1"', f'target="{ids["agent"]}"'))
        self.assertIn(f'source="{name}"', cell_with(d, 'edge="1"', f'target="{ids["plugin"]}"'))

    def test_check_names_a_shape_that_lost_its_letter(self):
        for kind in drawio.KINDS:
            d, _ = kinds_doc()
            letter = "ABCDEFGHIJ"[list(drawio.KINDS).index(kind)]
            badge = next(c for c in d.cells if f'value="{letter}"' in c and 'width="22"' in c)
            d.cells.remove(badge)
            faults = drawio.check_model(d.xml())
            self.assertEqual(len(faults), 1, (kind, faults))
            self.assertIn("no letter", faults[0])
            self.assertIn(f"The {kind}", faults[0])

    def test_check_names_a_shape_that_lost_its_dot(self):
        for kind in drawio.KINDS:
            d = drawio.Doc("t", 400, 400)
            d.part(40, 40, 200, 110, "A", "One", kind=kind)
            d.legend(20, 220, 360, [("letter:A", "A part"), (f"shape:{kind}", "It")], cols=2)
            self.assertEqual(drawio.check_model(d.xml()), [], kind)
            d.cells = [c for c in d.cells if drawio.EXISTS not in c]
            self.assertTrue(any("no status dot" in f for f in drawio.check_model(d.xml())), kind)

    def test_check_names_faint_text_on_a_shape(self):
        d, _ = kinds_doc()
        d.cells = [c.replace(f"fontColor={drawio.INK}", "fontColor=#CBD5E1") if "kind=database" in c else c for c in d.cells]
        faults = drawio.check_model(d.xml())
        self.assertTrue(any("contrast" in f and "The database" in f for f in faults), faults)

    def faults_of(self, kind, w, h, name, sub=""):
        d = drawio.Doc("t", 500, 400)
        d.part(60, 60, w, h, "A", name, sub, kind=kind)
        d.legend(20, 260, 460, [("letter:A", "A part"), (f"shape:{kind}", "It")], cols=2)
        return drawio.check_model(d.xml())

    def test_84_px_holds_a_name_and_two_lines_and_a_person_needs_110(self):
        for kind in drawio.KINDS:
            self.assertEqual(self.faults_of(kind, 200, 110 if kind == "person" else 84, "One", "a<br>b"), [], kind)

    def test_check_names_a_word_wider_than_its_shape(self):
        for kind in drawio.KINDS:
            faults = self.faults_of(kind, 110, 120, "Internationalization_service.py")
            self.assertTrue(any("px wider" in f and "Internationalization" in f for f in faults), (kind, faults))
        self.assertEqual(self.faults_of("page", 130, 120, "beads-superpowers-plugin"), [])     # it wraps at a hyphen
        for name in ("Internationalised", "Services<br>Internationalised"):    # each line of a name is bold
            self.assertTrue(any("px wider" in f for f in self.faults_of("page", 126, 120, name)), name)

    def test_check_names_a_person_whose_name_runs_past_its_room(self):
        faults = self.faults_of("person", 90, 110, "Release manager on call for payments", "approves each one")
        self.assertTrue(any("px taller" in f and "Release manager" in f for f in faults), faults)
        self.assertTrue(any("px taller" in f for f in self.faults_of("person", 200, 50, "You")))

    def test_only_a_plain_box_takes_valign(self):
        with self.assertRaises(ValueError):
            drawio.Doc("t", 400, 300).part(40, 40, 200, 90, "A", "One", kind="page", valign="top")

    def test_check_names_text_that_does_not_fit_its_shape(self):
        for kind in drawio.KINDS:
            if kind == "person":        # the name stands free under the figure
                continue
            for h, sub, fits in ((96, "One line", True), (60, "a<br>b<br>c<br>d", False),
                                 (60, "many words that draw.io wraps onto a second line, and then onto a third", False)):
                d = drawio.Doc("t", 500, 400)
                d.part(60, 60, 200, h, "A", "One", sub, kind=kind)
                d.legend(20, 260, 460, [("letter:A", "A part"), (f"shape:{kind}", "It")], cols=2)
                found = any("touches the edge" in f and "px taller" in f for f in drawio.check_model(d.xml()))
                self.assertEqual(found, not fits, (kind, h, sub))

    def test_check_names_each_kind_that_the_legend_lacks(self):
        faults = drawio.check_model(kinds_doc(legend=False)[0].xml())
        self.assertEqual(len(faults), len(drawio.KINDS), faults)
        self.assertTrue(any("legend" in f and "agent" in f for f in faults), faults)


def rendered_ends(doc, whole=False):
    """The first and last point of each flow, in order, as draw.io draws them, in canvas px. With whole, its lines."""
    import re
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "x.drawio.svg")
        doc.export(out, verify=False)
        body = pathlib.Path(out).read_text()
    body = body[body.find(">", body.find("<svg")) + 1:]
    x0, y0 = [float(v) for v in re.search(r'<rect[^>]*x="([\d.]+)" y="([\d.]+)"[^>]*fill="#010101"', body).groups()]
    ends = []
    for d in re.findall(r'<path[^>]*?d="([^"]+)"[^>]*?stroke="#475569"[^>]*?/?>', body):
        segs = drawio._segments(d)
        if segs and "z" not in d.lower():
            ends.append(segs if whole else ((segs[0][0] - x0, segs[0][1] - y0), (segs[-1][2] - x0, segs[-1][3] - y0)))
    return ends


class TestArrowsMeetTheShape(unittest.TestCase):
    """An arrow ends where the shape is drawn, not at the edge of the invisible box around it."""

    @unittest.skipUnless(os.path.exists(drawio.find_binary()), "the draw.io app is not on this machine")
    def test_an_arrow_ends_at_the_drawn_edge(self):
        # The end of the line, down from the top of a part 90 px high. It stops up to 8 px short, at the arrow head.
        cases = [("agent", (0.5, 0), -31, -21), ("agent", (0.25, 0), -9, 1), ("folder", (0.5, 0), 7, 17),
                 ("folder", (0.2, 0), -9, 1), ("page", (0.5, 0), -9, 1), ("speech", (0.7, 1), 89, 99),
                 ("speech", (0, 0.5), 44, 46), ("documents", (0.5, 0), -9, 1),
                 ("documents", (0.5, 1), 84, 94)]          # the wavy foot crosses the middle 5.4 px up
        d = drawio.Doc("t", 2800, 500)       # one figure for all, as each export starts the draw.io app
        d.box(0, 0, 4, 4, "", "html=1;fillColor=#010101;strokeColor=none;")
        for n, (kind, at, _, _) in enumerate(cases):
            x, y = 100 + n * 300, 200
            shape = d.part(x, y, 200, 90, "B", "Two", kind=kind)
            px = x + at[0] * 200
            ax, ay, leave = {0: (px - 50, 40, (0.5, 1)), 1: (px - 50, 400, (0.5, 0))}.get(at[1], (x - 120, 225, (1, 0.5)))
            d.flow(d.part(ax, ay, 100 if at[1] in (0, 1) else 60, 40, "A", "One"), shape, "1", "", exit=leave, entry=at)
        ends = rendered_ends(d)
        self.assertEqual(len(ends), len(cases))
        for (kind, at, low, high), (_, (_, y)) in zip(cases, ends):
            self.assertTrue(low <= y - 200 <= high, (kind, at, y - 200))

    @unittest.skipUnless(os.path.exists(drawio.find_binary()), "the draw.io app is not on this machine")
    def test_an_arrow_from_the_right_ends_at_the_back_page_of_a_stack(self):
        d = drawio.Doc("t", 900, 400)
        d.box(0, 0, 4, 4, "", "html=1;fillColor=#010101;strokeColor=none;")
        stack = d.part(100, 100, 200, 90, "A", "Files", kind="documents")
        d.flow(d.part(500, 125, 100, 40, "B", "One"), stack, "1", "", exit=(0, 0.5), entry=(1, 0.5))
        (_, (x, _)), = rendered_ends(d)
        self.assertTrue(299 <= x <= 309, x)

    @unittest.skipUnless(os.path.exists(drawio.find_binary()), "the draw.io app is not on this machine")
    def test_an_arrow_between_two_parts_in_a_column_is_straight(self):
        d = drawio.Doc("t", 2800, 500)
        d.box(0, 0, 4, 4, "", "html=1;fillColor=#010101;strokeColor=none;")
        kinds = [k for k in drawio.KINDS if k != "person"]      # a stick figure is drawn with lines of its own
        for n, kind in enumerate(kinds):
            d.flow(d.part(60 + n * 260, 60, 200, 110, "A", "One", kind=kind), d.part(60 + n * 260, 300, 200, 60, "B", "Two"), "1", "")
        ends = rendered_ends(d)
        self.assertEqual(len(ends), len(kinds))
        for kind, ((x0, _), (x1, _)) in zip(kinds, ends):
            self.assertAlmostEqual(x0, x1, delta=0.5, msg=kind)

    @unittest.skipUnless(os.path.exists(drawio.find_binary()), "the draw.io app is not on this machine")
    def test_an_arrow_points_into_each_side_from_a_part_that_stands_higher_or_lower(self):
        d = drawio.Doc("t", 9000, 900)
        d.box(0, 0, 4, 4, "", "html=1;fillColor=#010101;strokeColor=none;")
        cases = [(kind, side, y) for kind in drawio.KINDS if kind != "person" for side in (0, 1) for y in (40, 560)]
        for n, (kind, side, y) in enumerate(cases):
            x = 300 + n * 240 * 3
            shape = d.part(x, 300, 180, 84, "A", "One", kind=kind)
            d.flow(d.part(x + (300 if side else -240), y, 120, 60, "B", "Two"), shape, "1", "")
        d.width = 300 + len(cases) * 720
        lines = rendered_ends(d, whole=True)
        self.assertEqual(len(lines), len(cases))
        for case, segs in zip(cases, lines):
            x0, y0, x1, y1 = segs[-1]
            self.assertAlmostEqual(y0, y1, delta=0.5, msg=case)       # the last line is level
            self.assertEqual(x1 < x0, bool(case[1]), case)            # and it points at the shape

    def test_an_arrow_at_mid_height_clears_the_connectors_of_a_plugin(self):
        import re
        for h in (70, 84, 120):
            d = drawio.Doc("t", 400, 300)
            d.part(40, 40, 200, h, "A", "One", kind="plugin")
            tops = [float(re.search(r' y="([\d.]+)"', c).group(1)) for c in d.cells if 'x="32"' in c]
            self.assertEqual(len(tops), 2)
            self.assertGreaterEqual(min(tops), 40 + h / 2 + 5, h)       # half of an arrow head is under 5 px

    def test_a_flow_with_no_sides_named_works_with_points_and_with_a_plain_box_cell(self):
        d = drawio.Doc("t", 900, 700)
        figure, name = person = d.part(300, 60, 160, 110, "A", "You", kind="person")
        far = d.part(600, 400, 160, 60, "B", "Far")
        d.flow(person, far, "1", "", points=[(380, 430)])
        self.assertIsNotNone(cell_with(d, f'source="{name}"', f'target="{far}"', "exitX=0.5;exitY=1;", "entryX=0;entryY=0.5;"))
        agent = d.part(40, 300, 160, 84, "C", "Agent", kind="agent")
        above = d.box(40, 100, 160, 40, "A note", drawio.part_style())
        d.flow(above, agent, "2", "")
        self.assertIsNotNone(cell_with(d, f'source="{above}"', "exitX=0.5;exitY=1;", "entryX=0.5;entryY=0;entryDx=0;entryDy=-22;"))

    def test_a_flow_from_a_shape_to_itself_keeps_the_loop_that_drawio_draws(self):
        for kind in drawio.KINDS:
            d = drawio.Doc("t", 400, 300)
            a = d.part(40, 40, 200, 110, "A", "One", kind=kind)
            d.flow(a, a, "1", "")
            self.assertNotIn("exitX", cell_with(d, 'edge="1"'), kind)

    def test_a_flow_with_no_sides_named_leaves_a_person_on_the_side_that_faces_the_other_part(self):
        d = drawio.Doc("t", 900, 700)
        figure, name = person = d.part(300, 60, 160, 110, "A", "You", kind="person")
        below, right = d.part(300, 300, 160, 60, "B", "Below"), d.part(600, 60, 160, 60, "C", "Right")
        d.flow(person, below, "1", "")
        d.flow(person, right, "2", "")
        self.assertIsNotNone(cell_with(d, f'source="{name}"', f'target="{below}"', "exitX=0.5;exitY=1;", "entryX=0.5;entryY=0;"))
        self.assertIsNotNone(cell_with(d, f'source="{figure}"', f'target="{right}"', "exitX=1;exitY=0.5;"))


class TestFlow(unittest.TestCase):
    def setUp(self):
        self.d = drawio.Doc("t", 600, 300)
        self.a = self.d.part(20, 40, 160, 70, "A", "One")
        self.b = self.d.part(320, 40, 160, 70, "B", "Two")

    def test_flow_draws_an_arrow_with_a_number_badge(self):
        e = self.d.flow(self.a, self.b, "1", "sends")
        self.assertIsNotNone(cell_with(self.d, f'id="{e}"', 'edge="1"', f'source="{self.a}"', f'target="{self.b}"'))
        self.assertIsNotNone(cell_with(self.d, 'value="1"', f"fillColor={drawio.NUMBER}", f'parent="{e}"'))
        self.assertIsNotNone(cell_with(self.d, 'value="sends"', f'parent="{e}"'))

    def test_a_one_way_flow_has_one_head(self):
        e = self.d.flow(self.a, self.b, "1", "sends")
        self.assertNotIn("startArrow=block", cell_with(self.d, f'id="{e}"'))

    def test_a_two_way_flow_has_two_heads(self):
        e = self.d.flow(self.a, self.b, "2", "reads", both=True)
        self.assertIn("startArrow=block", cell_with(self.d, f'id="{e}"'))


class TestLegendAndVerdict(unittest.TestCase):
    def test_legend_draws_a_frame_and_a_sample_of_each_mark(self):
        d = drawio.Doc("t", 800, 300)
        d.legend(20, 20, 760, [("letter:A", "A part"), ("number", "A step"), ("new", "New"), ("twoway", "Both ways")])
        self.assertIsNotNone(cell_with(d, 'value="Legend"'))
        for label in ("A part", "A step", "New", "Both ways"):
            self.assertIsNotNone(cell_with(d, f'value="{label}"'), label)
        self.assertIsNotNone(cell_with(d, "shape=doubleArrow"))

    def test_verdict_draws_its_symbol(self):
        d = drawio.Doc("t", 200, 200)
        d.verdict(20, 20, "misses")
        self.assertIsNotNone(cell_with(d, 'value="✗"'))


class TestExportCommand(unittest.TestCase):
    def test_the_command_is_an_argument_list_with_the_light_theme(self):
        argv = drawio.export_command("/tmp/in.drawio", "/tmp/out.drawio.svg", binary="/x/draw.io")
        self.assertIsInstance(argv, list)
        self.assertEqual(argv[0], "/x/draw.io")
        for flag in ("-x", "-e", "--theme", "light", "-o", "/tmp/out.drawio.svg", "/tmp/in.drawio"):
            self.assertIn(flag, argv)
        self.assertEqual(argv[argv.index("-f") + 1], "svg")

    def test_a_png_preview_has_no_embedded_diagram(self):
        argv = drawio.export_command("in.drawio", "out.png", binary="d", fmt="png")
        self.assertEqual(argv[argv.index("-f") + 1], "png")
        self.assertNotIn("-e", argv)

    def test_the_binary_for_each_platform(self):
        self.assertEqual(drawio.find_binary("darwin", env={}, which=lambda n: None),
                         "/Applications/draw.io.app/Contents/MacOS/draw.io")
        self.assertEqual(drawio.find_binary("linux", env={}, which=lambda n: "/usr/bin/drawio" if n == "drawio" else None),
                         "/usr/bin/drawio")
        win = drawio.find_binary("win32", env={"ProgramFiles": r"C:\Program Files"}, which=lambda n: None)
        self.assertTrue(win.endswith("draw.io.exe"), win)

    def test_the_DRAWIO_variable_wins(self):
        self.assertEqual(drawio.find_binary("darwin", env={"DRAWIO": "/opt/d"}, which=lambda n: None), "/opt/d")


@unittest.skipUnless(os.path.exists(drawio.find_binary()), "the draw.io app is not on this machine")
class TestExportRuns(unittest.TestCase):
    def test_export_writes_a_drawio_svg_that_embeds_the_diagram(self):
        import tempfile
        d = drawio.Doc("t", 400, 200)
        d.part(30, 40, 200, 70, "A", "One")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "one.drawio.svg")
            d.export(out, verify=False)
            text = pathlib.Path(out).read_text()
        self.assertIn("<svg", text)
        self.assertIn("content=\"&lt;mxfile", text)
        self.assertIn("color-scheme:light", text)

    def test_export_refuses_a_figure_that_misses_the_bar_and_deletes_it(self):
        import tempfile
        d = drawio.Doc("t", 400, 200)
        d.part(30, 40, 200, 70, "A", "One")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "one.drawio.svg")
            with self.assertRaises(drawio.FigureError) as ctx:
                d.export(out)
            self.assertFalse(os.path.exists(out))
        self.assertIn("legend", str(ctx.exception))

    def test_a_real_figure_that_meets_the_bar_passes_check(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "good.drawio.svg")
            good_doc().export(out)
            self.assertEqual(drawio.check(out), [])


    def test_a_real_figure_with_every_kind_passes_check(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "kinds.drawio.svg")
            kinds_doc()[0].export(out)
            self.assertEqual(drawio.check(out), [])


def good_doc(letters=True):
    """A small figure that meets the bar: two lettered parts, one numbered flow, a legend."""
    d = drawio.Doc("t", 700, 360, letters=letters)
    a = d.part(30, 60, 180, 70, "A", "One")
    b = d.part(420, 60, 180, 70, "B", "Two")
    d.flow(a, b, "1", "sends", side="above")
    d.legend(20, 220, 660, [("letter:A", "A part"), ("number", "Step, in order"), ("exists", "Exists today")])
    return d


def svg(width=700, body=""):
    """A minimal rendered .drawio.svg: an svg element of a given width, holding body."""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="300" viewBox="0 0 {width} 300">{body}</svg>'


def label(x, y, text, align="center", size=11):
    """A draw.io label as the exporter writes it: a flex div anchored at (x, y)."""
    justify = {"center": "center", "left": "flex-start", "right": "flex-end"}[align]
    return (f'<foreignObject><div xmlns="http://www.w3.org/1999/xhtml" style="display:flex;align-items:unsafe center;'
            f'justify-content:unsafe {justify};width:1px;height:1px;padding-top:{y}px;margin-left:{x}px"><div>'
            f'<div style="display:inline-block;font-size:{size}px;font-family:Helvetica">{text}</div></div></div>'
            f'</foreignObject>')


class TestCheckModel(unittest.TestCase):
    """check_model() tests the diagram XML: letters, numbers, the legend and contrast."""

    def test_a_figure_that_meets_the_bar_passes(self):
        self.assertEqual(drawio.check_model(good_doc().xml()), [])

    def test_check_names_a_part_with_no_letter(self):
        d = good_doc()
        d.box(250, 160, 140, 40, "<b>Loose</b>", drawio.part_style())
        faults = drawio.check_model(d.xml())
        self.assertTrue(any("no letter" in f and "Loose" in f for f in faults), faults)

    def test_a_figure_with_letters_off_has_none_on_any_kind_or_in_the_legend_and_passes(self):
        d = good_doc(letters=False)
        self.assertEqual(drawio.check_model(d.xml()), [])
        self.assertNotIn(drawio.LETTER, d.xml())
        self.assertNotIn("A part", d.xml())
        for kind in drawio.KINDS:
            d = drawio.Doc("t", 400, 400, letters=False)
            d.part(40, 40, 200, 110, None, "One", kind=kind)
            d.legend(20, 220, 360, [("letter:A", "A part"), (f"shape:{kind}", "It")], cols=2)
            self.assertEqual(drawio.check_model(d.xml()), [], kind)
            self.assertNotIn(drawio.LETTER, d.xml(), kind)

    def test_check_names_a_legend_that_explains_letters_when_no_part_has_one(self):
        d = good_doc()
        d.cells = [c for c in d.cells if not (drawio.LETTER in c and 'width="22"' in c)]
        faults = drawio.check_model(d.xml())
        self.assertEqual(len(faults), 1, faults)
        self.assertIn("no part", faults[0])

    def test_a_part_with_no_letter_is_refused_while_letters_are_on(self):
        with self.assertRaises(ValueError) as ctx:
            drawio.Doc("t", 400, 300).part(40, 40, 200, 70, None, "One")
        self.assertIn("letters=False", str(ctx.exception))

    def test_letters_gives_the_badges_of_the_parts_and_not_the_legends_sample(self):
        self.assertEqual(drawio.letters(good_doc().xml()), {"A", "B"})
        self.assertEqual(drawio.letters(good_doc(letters=False).xml()), set())

    def test_check_names_a_flow_with_no_number(self):
        d = good_doc()
        a, b = d.box(30, 150, 60, 30, "<b>X</b>", drawio.part_style()), d.box(300, 150, 60, 30, "<b>Y</b>", drawio.part_style())
        d.badge(21, 141, "C", drawio.LETTER)
        d.badge(291, 141, "D", drawio.LETTER)
        d.cells.append(f'<mxCell id="e9" style="endArrow=block;" edge="1" parent="1" source="{a}" target="{b}">'
                       f'<mxGeometry relative="1" as="geometry"/></mxCell>')
        faults = drawio.check_model(d.xml())
        self.assertTrue(any("no number" in f for f in faults), faults)

    def test_a_line_with_no_arrow_head_needs_no_number(self):
        d = good_doc()
        a = d.part(30, 160, 120, 40, "C", "Three")
        b = d.part(420, 160, 120, 40, "D", "Four")
        d.cells.append(f'<mxCell id="e9" style="endArrow=none;startArrow=none;dashed=1;" edge="1" parent="1" '
                       f'source="{a}" target="{b}"><mxGeometry relative="1" as="geometry"/></mxCell>')
        self.assertEqual(drawio.check_model(d.xml()), [])

    def test_text_width_uses_helvetica_glyphs(self):
        self.assertAlmostEqual(drawio.text_width("tests, exports", 11), 65.4, places=1)
        self.assertGreater(drawio.text_width("Bold", 12, bold=True), drawio.text_width("Bold", 12))

    def test_a_frame_that_groups_parts_needs_no_letter(self):
        d = drawio.Doc("t", 700, 420)
        d.box(10, 40, 520, 140, "<b>The group</b>", drawio.part_style())
        d.part(30, 80, 180, 70, "A", "One")
        d.part(300, 80, 180, 70, "B", "Two")
        d.legend(20, 300, 660, [("letter:A", "A part")])
        self.assertEqual(drawio.check_model(d.xml()), [])

    def test_check_names_a_missing_legend(self):
        d = drawio.Doc("t", 700, 200)
        d.part(30, 60, 180, 70, "A", "One")
        self.assertTrue(any("legend" in f.lower() for f in drawio.check_model(d.xml())))

    def test_check_names_text_under_the_contrast_floor(self):
        d = good_doc()
        d.box(250, 170, 140, 30, "faint", drawio.text(12, color="#CBD5E1"))
        faults = drawio.check_model(d.xml())
        self.assertTrue(any("contrast" in f and "faint" in f for f in faults), faults)

    def test_the_house_colors_meet_the_floor(self):
        for fg, bg in [(drawio.INK, drawio.ITEM_FILL), (drawio.QUIET, drawio.ITEM_FILL), ("#FFFFFF", drawio.LETTER),
                       ("#FFFFFF", drawio.NUMBER), (drawio.INK, drawio.ACCENT_FILL)]:
            self.assertGreaterEqual(drawio.contrast(fg, bg), 4.5, (fg, bg))


class TestCheckRendered(unittest.TestCase):
    """check_rendered() tests the exported SVG: the width, and text that touches a line, a shape or other text."""

    def test_a_clear_figure_passes(self):
        body = '<path d="M10 100h200"/>' + label(110, 80, "above the line")
        self.assertEqual(drawio.check_rendered(svg(body=body)), [])

    def test_check_names_a_figure_over_2500_px_at_2x(self):
        faults = drawio.check_rendered(svg(width=1300))
        self.assertTrue(any("1,300" in f and "2,500" in f for f in faults), faults)

    def test_check_names_text_on_a_line(self):
        body = '<path d="M10 100h200"/>' + label(110, 100, "on the line")
        faults = drawio.check_rendered(svg(body=body))
        self.assertTrue(any("on the line" in f and "line" in f for f in faults), faults)

    def test_check_names_text_that_sticks_out_of_a_shape(self):
        body = '<rect x="100" y="80" width="80" height="40" fill="#F8FAFC" stroke="#94A3B8"/>' + label(100, 100, "half out")
        faults = drawio.check_rendered(svg(body=body))
        self.assertTrue(any("half out" in f for f in faults), faults)

    def test_text_inside_its_shape_passes(self):
        body = '<rect x="100" y="80" width="200" height="40" fill="#F8FAFC" stroke="#94A3B8"/>' + label(200, 100, "inside")
        self.assertEqual(drawio.check_rendered(svg(body=body)), [])

    def test_check_names_two_labels_that_touch(self):
        body = label(100, 100, "first label", align="left") + label(130, 102, "second", align="left")
        faults = drawio.check_rendered(svg(body=body))
        self.assertTrue(any("first label" in f and "second" in f for f in faults), faults)

    def test_a_badge_on_its_line_passes(self):
        body = '<path d="M10 100h200"/><ellipse cx="110" cy="100" rx="11" ry="11" fill="#2563EB"/>' + label(110, 100, "1")
        self.assertEqual(drawio.check_rendered(svg(body=body)), [])


if __name__ == "__main__":
    unittest.main()
