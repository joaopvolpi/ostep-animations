"""Episode 12 (A Dialogue on Memory Virtualization): constants, builders and the scene base."""
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_ROOT = _HERE.parents[2]
for _p in (str(_ROOT), str(_HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import numpy as np  # noqa: E402
from manim import *  # noqa: E402,F401,F403
from ostep_lib import *  # noqa: E402,F401,F403
from ostep_lib.props.p04_icons import *  # noqa: E402,F401,F403
from ostep_lib.characters.base import mix  # noqa: E402

COL = {"A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2]}
GREEN_OK = "#8BE07A"
RED = "#E5534B"
BADGE_TEXT = "12 · Memory Dialogue"


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def proc(name, expr="ready", scale=1.0):
    p = Process(expr, color=COL[name], label=None)
    if scale != 1.0:
        p.scale(scale)
    return p


def feet_to(mob, point):
    place_on(mob, np.array(point, dtype=float))
    return mob


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


class Ep12Scene(NarratedScene):
    def setup(self):
        super().setup()
        self.terms = TermHighlight(accent=VIRT)

    def world(self, stu="neutral", prof="neutral", mode="corner", badge=True):
        if badge:
            self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
            self.add(self.badge)
        self.stu, self.prof = host_pair(mode, stu, prof)
        self.add(self.stu, self.prof)
        return self.stu, self.prof


# ---------------------------------------------------------------------------
# S02 sailboat
# ---------------------------------------------------------------------------
def sailboat(at=P3(-2.6, 0.95)):
    hull = Polygon(P3(-0.45, 0), P3(0.45, 0), P3(0.3, -0.2), P3(-0.3, -0.2))
    hull.set_fill("#A0764B", 1).set_stroke(outline_of("#A0764B"), 3)
    mast = Line(P3(0, 0), P3(0, 0.75)).set_stroke(TEXT, 3)
    sail = Polygon(P3(0.04, 0.72), P3(0.04, 0.08), P3(0.42, 0.08)).set_fill(TEXT, 1).set_stroke(DIM, 2)
    wind = VGroup(*[Arc(radius=0.18, start_angle=PI * 0.9, angle=-PI * 0.6).move_to(P3(-0.45, y)) for y in (0.55, 0.3)])
    wind.set_stroke(DIM, 3)
    g = VGroup(hull, mast, sail, wind).move_to(at)
    g.hull, g.mast, g.sail, g.wind = hull, mast, sail, wind
    return g


def limp_sail(boat):
    m = boat.mast
    top, bot = m.get_top(), m.get_bottom()
    s = Polygon(top + RIGHT * 0.04 + DOWN * 0.3, bot + RIGHT * 0.04 + UP * 0.08, bot + RIGHT * 0.2 + UP * 0.08)
    return s.set_fill(TEXT, 1).set_stroke(DIM, 2)


# ---------------------------------------------------------------------------
# S03 closet + monster
# ---------------------------------------------------------------------------
CLOSET_AT = P3(0, 0.9)


def closet(opened=False, at=CLOSET_AT, w=1.8, h=2.6):
    inner = Rectangle(width=w - 0.1, height=h - 0.1).set_fill("#0E0E0E", 1).set_stroke(width=0).move_to(at)
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.08).set_fill(opacity=0).set_stroke(DIM, 5).move_to(at)
    door = Rectangle(width=w - 0.1, height=h - 0.1).set_fill("#5A4632", 1).set_stroke("#8A6E50", 3).move_to(at)
    knob = Dot(radius=0.05, color="#D8C090").move_to(door.get_right() + LEFT * 0.18)
    door_g = VGroup(door, knob)
    if opened:
        door_g.stretch_to_fit_width(0.25).move_to(inner.get_left(), LEFT)
    g = VGroup(inner, frame, door_g)
    g.inner, g.frame, g.door = inner, frame, door_g
    return g


def monster(scale=1.0, at=CLOSET_AT + DOWN * 0.1, opened=True):
    mem = Memory(cells=4, width=0.9, height=1.8, addresses=False)
    eyes = VGroup(EyeIcon(0.3, opened=opened), EyeIcon(0.3, opened=opened)).arrange(RIGHT, buff=0.08)
    eyes.move_to(mem.cells[0])
    g = VGroup(mem, eyes).move_to(at)
    g.scale(scale)
    g.mem, g.eyes = mem, eyes
    return g


def build_s03_end(stu):
    cl = closet(opened=True)
    mon = monster(scale=1.25)
    mon.eyes[0].set_look(stu)
    mon.eyes[1].set_look(stu)
    return cl, mon


# ---------------------------------------------------------------------------
# S04 staircase
# ---------------------------------------------------------------------------
STEP_X = (-2.6, -0.6, 1.4, 3.4)
STEP_TOP = (-0.7, -0.1, 0.5, 1.1)
STEP_BASE = -1.5
STEP_LABELS = ("base/bounds", "TLBs", "multi-level\npage tables", "modern VM")
COLUMN_SCALE = 0.6 / 1.25        # the monster column at S03 end is 1.25; S04 shrinks it to 0.6
COLUMN_WAIT = P3(-4.3, 1.0)


def staircase():
    steps, labels = VGroup(), VGroup()
    for x, top, txt in zip(STEP_X, STEP_TOP, STEP_LABELS):
        h = top - STEP_BASE
        r = Rectangle(width=2.0, height=h).set_fill(mix(MEM_COLOR, BG, 0.85), 1).set_stroke(MEM_COLOR, 3)
        r.move_to(P3(x, STEP_BASE + h / 2))
        steps.add(r)
        t = Text(txt, font_size=20, color=TEXT, line_spacing=0.8)
        t.move_to(P3(x, STEP_BASE + min(0.4, h / 2)))
        labels.add(t)
    return steps, labels


def column_on_step(col, i):
    """Position for ``col.get_center()`` that puts the bottom-center of its cells on step i."""
    return P3(STEP_X[i], STEP_TOP[i]) + (col.get_center() - col.cells.get_bottom())


def build_s04_end():
    steps, labels = staircase()
    col = monster(scale=0.6, opened=True).mem
    col.move_to(column_on_step(col, 3))
    for k in (1, 2):
        steps[k].set_opacity(0.4)
        labels[k].set_opacity(0.4)
    return steps, labels, col


# ---------------------------------------------------------------------------
# S05 first rule
# ---------------------------------------------------------------------------
A5_FEET = P3(-3.0, -0.8)
MEM5_AT = P3(2.6, 0.5)


def real_memory(at=MEM5_AT, height=3.0, width=1.2):
    return Memory(cells=6, width=width, height=height, addresses=False).move_to(at)


def pretend_cell(mem, i=2):
    c = mem.cells[i]
    r = Rectangle(width=c.width, height=c.height).move_to(c.get_center() + P3(-0.25, 0.25))
    r.set_fill(USER_COLOR, 0.18)
    d = DashedVMobject(r.copy().set_fill(opacity=0).set_stroke(USER_COLOR, 3), num_dashes=18)
    return VGroup(r.set_stroke(width=0), d)


def virtual_arrow(a, cell):
    start = a.get_right() + UP * 0.25 + RIGHT * 0.1
    end = cell.get_left() + LEFT * 0.08
    ar = Arrow(start, end, buff=0, stroke_width=4, tip_length=0.2)
    ar.set_color(USER_COLOR)
    dashed = VGroup(DashedVMobject(Line(start, ar.get_end() - (end - start) / np.linalg.norm(end - start) * 0.18),
                                   num_dashes=16).set_stroke(USER_COLOR, 4), ar.tip.copy())
    lab = mono_text("0x200", 22, USER_COLOR).next_to(Line(start, end).get_center(), UP, buff=0.18)
    return dashed, lab


def build_s05_end():
    a = proc("A", "running", 0.9)
    feet_to(a, A5_FEET)
    mem = real_memory()
    pc = pretend_cell(mem)
    arrow, lab = virtual_arrow(a, pc)
    return a, mem, pc, arrow, lab


# ---------------------------------------------------------------------------
# S06 illusion split
# ---------------------------------------------------------------------------
SPLIT_AT = 0.2
ROWS = (1.3, 0.2, -0.9)
PROC_X = -4.6
BAR_X = -2.7
GEAR_AT = P3(0.2, 0.2)
MEM6_AT = P3(3.4, 0.2)
TARGET_CELLS = (0, 3, 5)


def vbar(color, y):
    r = Rectangle(width=2.6, height=0.55).move_to(P3(BAR_X, y))
    fill = r.copy().set_fill(MEM_COLOR, 0.28).set_stroke(width=0)
    dash = DashedVMobject(r.copy().set_fill(opacity=0).set_stroke(MEM_COLOR, 3), num_dashes=30)
    return VGroup(fill, dash)


def vtag(y):
    return mono_text("0x200", 20, TEXT).move_to(P3(BAR_X + 0.75, y))


def mapping_arrow(y, cell, color):
    gl = GEAR_AT + LEFT * 0.32
    gr = GEAR_AT + RIGHT * 0.32
    seg1 = Line(P3(BAR_X + 1.32, y), gl).set_stroke(color, 3)
    seg2 = Arrow(gr, cell.get_left() + LEFT * 0.05, buff=0, stroke_width=3, tip_length=0.16).set_color(color)
    return VGroup(seg1, seg2)


def build_s06_world():
    """The split at S06's end, as a dict of parts."""
    split = IllusionSplit(orientation="vertical", at=SPLIT_AT)
    procs = VGroup()
    for n, y in zip("ABC", ROWS):
        p = proc(n, "running" if n == "A" else "ready", 0.45)
        feet_to(p, P3(PROC_X, y - 0.3))
        procs.add(p)
    bars = VGroup(*[vbar(COL[n], y) for n, y in zip("ABC", ROWS)])
    tags = VGroup(*[vtag(y).set_color(COL[n]) for n, y in zip("ABC", ROWS)])
    gears = GearPair(radius=0.6).scale(0.45).move_to(GEAR_AT)
    mem = real_memory(at=MEM6_AT, height=3.0, width=1.4)
    for n, i in zip("ABC", TARGET_CELLS):
        mem.cells[i].set_fill(COL[n], 0.6)
    arrows = VGroup(*[mapping_arrow(y, mem.cells[i], COL[n]) for n, y, i in zip("ABC", ROWS, TARGET_CELLS)])
    return dict(split=split, procs=procs, bars=bars, tags=tags, gears=gears, mem=mem, arrows=arrows)


# ---------------------------------------------------------------------------
# S07 roomy vs cramped
# ---------------------------------------------------------------------------
ROOMY_AT = P3(-2.4, 0.4)
CRAMPED_AT = P3(2.6, 0.4)


def roomy():
    return address_space_16kb(addresses=False, width=1.4, height=3.4, translucent=True).move_to(ROOMY_AT)


def var_box(text="x"):
    sq = Square(0.36).set_fill(CPU_COLOR, 1).set_stroke(outline_of(CPU_COLOR), 2)
    t = mono_text(text, 22, BG).move_to(sq)
    return VGroup(sq, t)


def x_spot(as_):
    return P3(as_.free.get_center()[0], as_.free.get_top()[1] - 0.35)


def cramped():
    mem = Memory(cells=3, width=1.2, height=1.4, addresses=False).move_to(CRAMPED_AT)
    sq = VGroup()
    cols = [PROCESS_COLORS[i % 6] for i in (0, 1, 2, 3, 4)]
    pos = [(-0.3, 0.38), (0.12, 0.42), (-0.1, 0.0), (0.3, -0.05), (-0.2, -0.42)]
    for c, (dx, dy) in zip(cols, pos):
        s = Square(0.36).set_fill(c, 1).set_stroke(outline_of(c), 2).move_to(CRAMPED_AT + P3(dx, dy))
        sq.add(s)
    g = VGroup(mem, sq)
    g.mem, g.squares = mem, sq
    return g


def build_s07_end():
    r = roomy()
    x = var_box().move_to(x_spot(r))
    c = cramped()
    xm = x_mark(0.7, RED, 8).move_to(CRAMPED_AT)
    return r, x, c, xm


# ---------------------------------------------------------------------------
# S08 isolation
# ---------------------------------------------------------------------------
BOX_A = P3(-2.4, 0.5)
BOX_B = P3(2.4, 0.5)


def iso_box(name, at, value=None):
    frame = RoundedRectangle(width=2.6, height=2.8, corner_radius=0.12).set_fill(opacity=0).set_stroke(COL[name], 4).move_to(at)
    mem = Memory(cells=3, width=0.8, height=1.5, addresses=False, contents=["", value or "", ""], font_size=24)
    mem.move_to(at + P3(0.6, 0.4))
    p = proc(name, "ready", 0.6)
    feet_to(p, at + P3(-0.6, -1.15))
    g = VGroup(frame, mem)
    g.frame, g.mem = frame, mem
    return g, p


def wall():
    return DashedLine(P3(0, -0.9), P3(0, 1.85), dash_length=0.15).set_stroke(KERNEL_COLOR, 5)


def lock_on_wall():
    return Padlock(size=0.4).move_to(P3(0, 2.1))


def tombstone(at):
    body = RoundedRectangle(width=0.55, height=0.7, corner_radius=0.2).set_fill("#5A5A5A", 1).set_stroke(DIM, 3)
    cross = VGroup(Line(UP * 0.16, DOWN * 0.16), Line(LEFT * 0.1, RIGHT * 0.1).shift(UP * 0.05)).set_stroke(TEXT, 3)
    g = VGroup(body, cross)
    g.move_to(at + UP * 0.35)
    return g


def build_s08_end():
    boxA, a = iso_box("A", BOX_A)
    boxB, b = iso_box("B", BOX_B, "7")
    feet = base_point(a)
    tomb = tombstone(feet)
    token = KernelToken(scale=0.6).next_to(tomb, UP, buff=0.05)
    return boxA, boxB, b, tomb, token, wall(), lock_on_wall()


# ---------------------------------------------------------------------------
# S09 recap
# ---------------------------------------------------------------------------
RECAP_LINES = ("1. Memory: the next monster", "2. Every address is virtual",
               "3. OS + hardware translate it", "4. Why: ease of use, protection")
RECAP_Y = (1.2, 0.3, -0.6, -1.5)


def recap_icons():
    cl = closet(opened=True, at=ORIGIN, w=0.45, h=0.65)
    cl.frame.set_stroke(width=3)
    a = VGroup(DashedLine(LEFT * 0.35, RIGHT * 0.3, dash_length=0.08).set_stroke(USER_COLOR, 3),
               Triangle().scale(0.08).rotate(-PI / 2).set_fill(USER_COLOR, 1).set_stroke(width=0).move_to(RIGHT * 0.36))
    a.add(mono_text("0x200", 14, USER_COLOR).next_to(a, UP, buff=0.05))
    g = GearPair(radius=0.6).scale(0.28)
    cell = Square(0.25).set_fill(mix(MEM_COLOR, BG, 0.7), 1).set_stroke(MEM_COLOR, 2).next_to(g, RIGHT, buff=0.35)
    ar = Arrow(g.get_right(), cell.get_left(), buff=0.05, stroke_width=3, tip_length=0.1).set_color(TEXT)
    gears = VGroup(g, ar, cell)
    lock = Padlock(size=0.35)
    icons = VGroup(cl, a, gears, lock)
    for ic, y in zip(icons, RECAP_Y):
        ic.move_to(P3(3.8, y))
    return icons


def build_recap():
    head = Text("Into memory", font_size=34, color=VIRT).move_to(P3(-3.0, 2.1))
    lines = VGroup(*[Text(t, font_size=28, color=TEXT) for t in RECAP_LINES])
    for l, y in zip(lines, RECAP_Y):
        l.move_to(P3(-4.6, y), aligned_edge=LEFT)
    return head, lines, recap_icons()
