"""Heap helpers (owner: episode 14, Memory API; reused by 17, free-space management).

A ``HeapRow`` is a horizontal zoom of a memory region: a row of byte-cells, hatched while free.
Blocks returned by ``heap_block`` are colored runs of cells drawn over the row; ``free_block``
fades a block back to free; ``pointer_arrow`` links a stack variable box (``var_box``) to a block.
``ErrorChip`` is the numbered "error n" chip, ``BreakMarker`` marks the heap's end (the break),
``GarbageCollector`` is the broom that sweeps unreferenced blocks.
"""
import numpy as np
from manim import *

from ..style import *
from ..characters.base import mix
from .core import outline_of, mono_text, CARD_FILL
from .p04_icons import hatch_rect

NUL = chr(92) + "0"   # the end-of-string character, as drawn in a cell

__all__ = ["NUL", "HeapRow", "HeapBlock", "heap_block", "free_block", "pointer_arrow", "var_box",
           "ErrorChip", "BreakMarker", "GarbageCollector"]


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


class HeapRow(VGroup):
    """``HeapRow(n=12, cell=0.42, label="heap", label_side=UP, color=MEM_COLOR)``.

    Cells left to right; ``first`` (center of cell 0) and ``y`` place it: ``HeapRow(...).place(x0, y)``.
    Parts: ``cells`` (outlined squares), ``hatches`` (one hatched fill per cell), ``label``.
    ``cell(i)``, ``cell_center(i)``, ``boundary_x(i)`` (left edge of cell i; i = n is the right end)."""

    def __init__(self, n=12, cell=0.42, label="heap", label_side=UP, color=MEM_COLOR, label_size=18, **kwargs):
        super().__init__(**kwargs)
        self.n, self.cw = n, cell
        self.hatches = VGroup()
        self.cells = VGroup()
        for i in range(n):
            h = hatch_rect(cell - 0.03, cell - 0.03, color=DIM, spacing=0.12, stroke_width=1.0, fill=BG)
            h[1].set_stroke(opacity=0.4)
            h.move_to(_P(i * cell, 0))
            self.hatches.add(h)
            sq = Square(cell).move_to(_P(i * cell, 0)).set_fill(opacity=0).set_stroke(color, 2)
            self.cells.add(sq)
        self.add(self.hatches, self.cells)
        self.label = VGroup()
        if label:
            self.label = Text(label, font_size=label_size, color=DIM)
            self.label.next_to(self.cells[0], label_side, buff=0.1).align_to(self.cells[0], LEFT)
            self.add(self.label)

    def place(self, x0, y):
        """Put the center of cell 0 at (x0, y)."""
        self.shift(_P(x0, y) - self.cells[0].get_center())
        return self

    def cell(self, i):
        return self.cells[i]

    def cell_center(self, i):
        return self.cells[i].get_center()

    def boundary_x(self, i):
        if i >= self.n:
            return self.cells[-1].get_right()[0]
        return self.cells[i].get_left()[0]


class HeapBlock(VGroup):
    """A colored run of cells over a ``HeapRow``. Parts: ``squares``, ``texts`` (one per cell)."""

    def __init__(self, row, start, k, color, texts=None, font_size=20, fill_opacity=0.75, **kwargs):
        super().__init__(**kwargs)
        self.row, self.start, self.k, self.color = row, start, k, color
        self.font_size = font_size
        self.squares = VGroup()
        for i in range(start, start + k):
            s = Square(row.cw - 0.05).move_to(row.cell_center(i))
            s.set_fill(color, fill_opacity).set_stroke(outline_of(color), 2)
            self.squares.add(s)
        self.texts = VGroup()
        texts = list(texts or []) + [""] * (k - len(texts or []))
        for s, t in zip(self.squares, texts):
            self.texts.add(self._text(t, s))
        self.add(self.squares, self.texts)

    def _text(self, t, sq, color=None):
        if not t:
            return VGroup().move_to(sq)
        m = mono_text(t, self.font_size, color or BG)
        if m.width > sq.width * 0.85:
            m.scale_to_fit_width(sq.width * 0.85)
        return m.move_to(sq)

    def set_text(self, i, t, color=None, run_time=0.3):
        old = self.texts[i]
        new = self._text(t, self.squares[i], color)
        self.texts.submobjects[i] = new
        if len(old.get_family()) <= 1 and not old.has_points():
            return FadeIn(new, scale=0.6, run_time=run_time)
        return AnimationGroup(FadeOut(old, run_time=run_time), FadeIn(new, scale=1.3, run_time=run_time))

    def fill_texts(self, texts, lag=0.15, run_time=None):
        anims = [self.set_text(i, t) for i, t in enumerate(texts) if t]
        return AnimationGroup(*anims, lag_ratio=lag)

    def grey(self, run_time=0.4):
        """Animation: the block greys out (nobody points at it any more)."""
        return self.squares.animate(run_time=run_time).set_fill(DIM, 0.45).set_stroke(DIM, 2)

    def top_point(self, i=0):
        return self.squares[i].get_top()

    def bottom_point(self, i=0):
        return self.squares[i].get_bottom()


def heap_block(row, start, k, color, texts=None, **kwargs):
    return HeapBlock(row, start, k, color, texts, **kwargs)


def free_block(block, run_time=0.6):
    """Animation: the block fades back into the row's hatched free cells."""
    return FadeOut(block, scale=0.85, run_time=run_time)


def var_box(name, color, size=0.38, font_size=20):
    sq = Square(size).set_fill(color, 1).set_stroke(outline_of(color), 2)
    t = mono_text(name, font_size if len(name) < 3 else font_size - 6, BG).move_to(sq)
    if t.width > size * 0.9:
        t.scale_to_fit_width(size * 0.9)
    return VGroup(sq, t)


def pointer_arrow(src, dst_point, color, dashed=False, angle=0.0, stroke_width=4):
    """Arrow from the top of ``src`` (a stack box) to ``dst_point`` (e.g. ``block.bottom_point(0)``)."""
    a = src.get_top() + UP * 0.03
    b = np.array(dst_point, dtype=float) + DOWN * 0.03
    if angle:
        arr = CurvedArrow(a, b, angle=angle, tip_length=0.16)
    else:
        arr = Arrow(a, b, buff=0, stroke_width=stroke_width, tip_length=0.16)
    arr.set_color(color).set_stroke(width=stroke_width)
    if dashed:
        line = DashedVMobject(Line(a, b - (b - a) / np.linalg.norm(b - a) * 0.16), num_dashes=14).set_stroke(color, stroke_width)
        tip = arr.tip.copy()
        return VGroup(line, tip)
    return arr


class ErrorChip(VGroup):
    """``ErrorChip(n, name)``: a red numbered disc + the error's name. ``swap_to(n, name)`` -> Transform."""

    def __init__(self, n, name, font_size=22, **kwargs):
        super().__init__(**kwargs)
        self._build(n, name, font_size)

    def _parts(self, n, name, font_size):
        disc = Circle(radius=0.22).set_fill(KERNEL_COLOR, 1).set_stroke(outline_of(KERNEL_COLOR), 2)
        num = Text(str(n), font_size=font_size, color=WHITE, weight=BOLD).move_to(disc)
        txt = Text(name, font_size=font_size, color=TEXT)
        row = VGroup(VGroup(disc, num), txt).arrange(RIGHT, buff=0.15)
        box = RoundedRectangle(width=row.width + 0.35, height=row.height + 0.2, corner_radius=0.12)
        box.set_fill(CARD_FILL, 1).set_stroke(KERNEL_COLOR, 2).move_to(row)
        return VGroup(box, row)

    def _build(self, n, name, font_size):
        self.fs = font_size
        g = self._parts(n, name, font_size)
        self.add(*g.submobjects)

    def swap_to(self, n, name, run_time=0.6):
        tgt = self._parts(n, name, self.fs)
        tgt.move_to(self.get_center())
        return Transform(self, VGroup(*tgt.submobjects), run_time=run_time)


class BreakMarker(VGroup):
    """The heap's end ("the break"): a thin vertical line at a cell boundary of ``row`` with a label below.
    ``move_to_boundary(i)`` -> animation."""

    def __init__(self, row, i, color=CPU_COLOR, label_side=DOWN, **kwargs):
        super().__init__(**kwargs)
        self.row = row
        h = row.cw + 0.3
        self.line = Line(UP * h / 2, DOWN * h / 2).set_stroke(color, 5)
        self.label = Text("break", font_size=18, color=color).next_to(self.line, label_side, buff=0.06)
        self.add(self.line, self.label)
        self._at(i)

    def _target_shift(self, i):
        x = self.row.boundary_x(i)
        return _P(x - self.line.get_x(), self.row.cell_center(0)[1] - self.line.get_y())

    def _at(self, i):
        self.shift(self._target_shift(i))
        self.i = i

    def move_to_boundary(self, i, run_time=0.8):
        d = self._target_shift(i)
        self.i = i
        return self.animate(run_time=run_time).shift(d)


class GarbageCollector(VGroup):
    """A small broom (stick + bristle fan). ``sweep(row, blocks)`` -> animation: the broom slides
    along the row and frees ``blocks`` as it passes, then fades."""

    def __init__(self, size=0.8, color="#C9A26B", **kwargs):
        super().__init__(**kwargs)
        stick = Line(_P(0, 0.5), _P(0, -0.1)).set_stroke("#8A6E50", 5)
        fan = Polygon(_P(-0.06, -0.1), _P(0.06, -0.1), _P(0.22, -0.5), _P(-0.22, -0.5))
        fan.set_fill(color, 1).set_stroke(outline_of(color), 2)
        lines = VGroup(*[Line(_P(x * 0.5, -0.14), _P(x, -0.48)).set_stroke(outline_of(color), 1.5)
                         for x in (-0.14, -0.05, 0.05, 0.14)])
        self.add(stick, fan, lines)
        self.scale(size)

    def sweep(self, row, blocks, run_time=2.0):
        y = row.cell_center(0)[1] + 0.1
        x0 = row.boundary_x(0) - 0.3
        x1 = row.boundary_x(row.n) + 0.3
        self.move_to(_P(x0, y))
        span = x1 - x0
        anims = [FadeIn(self, run_time=0.2), self.animate(run_time=run_time, rate_func=linear).move_to(_P(x1, y))]
        frees = []
        for b in blocks:
            t = (b.get_center()[0] - x0) / span * run_time
            frees.append(AnimationGroup(Wait(max(0.01, t)), free_block(b, run_time=0.4), lag_ratio=1))
        return AnimationGroup(AnimationGroup(*anims, lag_ratio=0.05), *frees)
