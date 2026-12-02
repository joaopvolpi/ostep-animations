"""Episode 14 (Interlude: Memory API): constants, builders and the scene base."""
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

COL = {"A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2], "D": PROCESS_COLORS[4]}
CORAL, MINT, GOLD, LILAC = COL["A"], COL["B"], COL["C"], COL["D"]
GREEN_OK = "#8BE07A"
RED = "#E5534B"
BADGE_TEXT = "14 · Memory API"
CRUX_Q = "How do you allocate and manage memory?"
CRUX_SUB = "What interfaces are commonly used? What mistakes should be avoided?"
HELLO0 = list("hello") + [NUL]

MAP_AT = np.array([-4.6, 0.4, 0.0])
ROW_X0 = -3.1
CODE_AT = np.array([3.1, 0.45, 0.0])
TERM_AT = np.array([3.2, -0.95, 0.0])
CHIP_AT = np.array([3.4, 2.15, 0.0])


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def crux_card():
    return CruxCard(CRUX_Q, CRUX_SUB, accent=VIRT, width=9.5, question_size=34, subtitle_size=24)


class Desk(VGroup):
    """The memory desk: map (AS16), heap row, stack row and the zoom wedges."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.map = address_space_16kb(owner_color=CORAL, addresses=False).scale(0.75).move_to(MAP_AT)
        hy = self.map.heap.get_center()[1]
        sy = self.map.stack.get_center()[1]
        self.heap = HeapRow(12, label="heap", label_side=UP).place(ROW_X0, hy)
        self.stack = HeapRow(12, label="stack", label_side=DOWN).place(ROW_X0, sy)
        self.heap_wedge = self._wedge(self.map.heap, self.heap)
        self.stack_wedge = self._wedge(self.map.stack, self.stack)
        self.add(self.map, self.heap_wedge, self.stack_wedge, self.heap, self.stack)

    @staticmethod
    def _wedge(region, row):
        a = DashedLine(region.get_corner(UR), row.cells[0].get_corner(UL), dash_length=0.06).set_stroke(DIM, 1.5)
        b = DashedLine(region.get_corner(DR), row.cells[0].get_corner(DL), dash_length=0.06).set_stroke(DIM, 1.5)
        return VGroup(a, b)

    def stack_parts(self):
        return VGroup(self.stack, self.stack_wedge)


class Ep14Scene(NarratedScene):
    def setup(self):
        super().setup()
        self.terms = TermHighlight(accent=VIRT)

    def world(self, stu="neutral", prof="neutral", mode="corner", badge=True, strip=True, desk=True, stack=True):
        if badge:
            self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
            self.add(self.badge)
        if strip:
            self.strip = crux_card().strip()
            self.add(self.strip)
        if desk:
            self.desk = Desk()
            if not stack:
                self.desk.remove(self.desk.stack, self.desk.stack_wedge)
            self.add(self.desk)
            self.allow_overlap(self.desk, self.desk, "desk parts touch by design")
        self.stu, self.prof = host_pair(mode, stu, prof)
        self.add(self.stu, self.prof)
        return self.stu, self.prof

    def own(self, *mobs):
        """Blocks and boxes sit on the desk's rows on purpose."""
        for m in mobs:
            self.allow_overlap(m, self.desk, "drawn on the desk rows")


def code(src, font_size=18, at=CODE_AT, max_width=4.0):
    cw = CodeWalker(src, font_size=font_size)
    if cw.width > max_width:
        cw.scale_to_fit_width(max_width)
    return cw.move_to(at)


def small_term(lines=(), at=TERM_AT, width=3.2, height=0.9):
    t = Terminal(width=width, height=height, font_size=18, prompt="$").move_to(at)
    for ln in lines:
        finish_now(t.print(ln))
    return t


def chip(n, name):
    return ErrorChip(n, name).move_to(CHIP_AT)


def box_at(desk, i, name, color):
    return var_box(name, color).move_to(desk.stack.cell_center(i))


def arrow(box, block, i=0, color=None, dashed=False):
    return pointer_arrow(box, block.bottom_point(i), color or block.color, dashed=dashed)


def puff(at):
    dots = VGroup(*[Dot(radius=0.04, color=DIM).move_to(at + 0.18 * np.array([np.cos(a), np.sin(a), 0]))
                    for a in np.linspace(0, TAU, 7)[:-1]])
    return dots


def finish_strip(scene, card):
    """After a dock, swap the docked card for the canonical strip (identical to the next scene's start)."""
    scene.remove(*card.get_family())
    s = crux_card().strip()
    scene.add(s)
    scene.strip = s
    scene.wait(0.3)
    return s
