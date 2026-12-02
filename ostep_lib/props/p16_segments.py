"""Segmentation props (owner: episode 16).

* ``SegAddressSpace(owner_color)``: Figure 16.1 as a (not to scale) segmented 16KB column:
  code 0-2KB, free 2-4KB, heap 4-7KB, free 7-14KB (break mark), stack 14-16KB.
* ``SegPhys64(filled=True)``: Figure 16.2's 64KB physical memory: OS 0-16, free, stack 26-28,
  free, code 32-34, heap 34-37, free (not to scale).
* ``SegmentTable(columns, rows)``: the segment register table (Figures 16.3-16.5) that can gain
  columns (``add_column``) and highlight rows.
* ``SegAddressBits(n=14, seg_bits=2)``: a virtual address as a bit strip, segment | offset.
* ``FragColumn(blocks)``: Figure 16.6, a to-scale 64KB column with allocated blocks and hatched
  holes; ``relayout(spec)`` animates compaction (and back).
* ``seg_shade(name)``: the series' code / heap / stack fill shades (same as AS16).
"""
import numpy as np
from manim import *

from ..style import *
from ..characters.base import mix
from .core import mono_text, CARD_FILL, tag_role
from .p04_icons import hatch_rect

__all__ = ["SegAddressSpace", "SegPhys64", "SegmentTable", "SegAddressBits", "FragColumn", "seg_shade",
           "SEG16_VIRTUAL", "SEG16_PHYS"]

_HEAP_FILL = interpolate_color(ManimColor(MEM_COLOR), ManimColor("#FFFFFF"), 0.35)
_STACK_FILL = interpolate_color(ManimColor(MEM_COLOR), ManimColor("#000000"), 0.35)

# (name, kb0, kb1, weight)  -- weights are visual heights (not to scale)
SEG16_VIRTUAL = [("code", 0, 2, 0.55), ("free", 2, 4, 0.35), ("heap", 4, 7, 0.75),
                 ("free", 7, 14, 1.4), ("stack", 14, 16, 0.55)]
SEG16_PHYS = [("OS", 0, 16, 0.9), ("free", 16, 26, 0.55), ("stack", 26, 28, 0.45), ("free", 28, 32, 0.35),
              ("code", 32, 34, 0.45), ("heap", 34, 37, 0.6), ("free", 37, 64, 0.9)]


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def seg_shade(name):
    """Fill color of a segment kind ("code", "heap", "stack", "OS")."""
    if name == "code":
        return mix(MEM_COLOR, BG, 0.55)
    if name == "heap":
        return mix(_HEAP_FILL, BG, 0.6)
    if name == "stack":
        return mix(_STACK_FILL, BG, 0.45)
    if name == "OS":
        return KERNEL_COLOR
    return BG


def _hatch(w, h):
    hz = hatch_rect(max(0.05, w - 0.04), max(0.05, h - 0.04), color=DIM, spacing=0.16, stroke_width=1.2, fill=BG)
    hz[1].set_stroke(opacity=0.45)
    return hz


class _KBColumn(VGroup):
    """A column of regions given as (name, kb0, kb1, weight); a piecewise KB -> y map."""

    def __init__(self, spec, width, height, addresses, font_size=14, label_size=16, filled=True,
                 break_on=None, addr_kb=None, **kwargs):
        super().__init__(**kwargs)
        self.spec = list(spec)
        self.w, self.h = width, height
        tot = sum(s[3] for s in spec)
        self.k = height / tot
        self.fs, self.ls = font_size, label_size
        self.cells, self.hatches, self.texts = VGroup(), VGroup(), VGroup()
        y = height / 2
        self.bounds = []        # (y_top, y_bot) per region
        for i, (name, a, b, wt) in enumerate(spec):
            hh = wt * self.k
            c = Rectangle(width=width, height=hh).move_to(_P(0, y - hh / 2)).set_stroke(MEM_COLOR, 2.5)
            c.set_fill(BG, 1)
            hz = _hatch(width, hh).move_to(c)
            self.bounds.append((y, y - hh))
            self.cells.add(c)
            self.hatches.add(hz)
            self.texts.add(VGroup().move_to(c))
            y -= hh
        self.names = [None] * len(spec)
        self.brk = VGroup()
        self.add(self.cells, self.hatches)
        for i, (name, a, b, wt) in enumerate(spec):
            if name != "free" and (filled or name == "OS"):
                self._fill_now(i)
            else:
                self.cells[i].set_fill(BG, 1)
        if break_on is not None:
            self.brk = self._break_mark(self.cells[break_on])
            self.add(self.brk)
        self.add(self.texts)
        self.addresses = VGroup()
        self.addr = {}
        if addresses:
            for kb in (addr_kb or sorted({s[1] for s in spec} | {spec[-1][2]})):
                self._add_addr_now(kb)
            self.add(self.addresses)

    # -- geometry
    def kb_y(self, kb):
        for i, (name, a, b, wt) in enumerate(self.spec):
            if a <= kb <= b:
                t, bt = self.cells[i].get_top()[1], self.cells[i].get_bottom()[1]
                return t + (bt - t) * (kb - a) / (b - a)
        raise ValueError(kb)

    def index(self, name, nth=0):
        idx = [i for i, s in enumerate(self.spec) if s[0] == name]
        return idx[nth]

    def region(self, name, nth=0):
        return self.cells[self.index(name, nth)]

    def text_of(self, name, nth=0):
        return self.texts[self.index(name, nth)]

    def point_in(self, name, frac=0.5, nth=0, dx=0.0):
        c = self.region(name, nth)
        return _P(c.get_x() + dx, c.get_top()[1] - c.height * frac)

    # -- parts
    def _break_mark(self, cell):
        y = cell.get_center()[1] - cell.height * 0.2
        x0, x1 = cell.get_left()[0] - 0.06, cell.get_right()[0] + 0.06
        xs = np.linspace(x0, x1, 11)
        g = VGroup()
        tops = [_P(x, y + 0.045 + (0.06 if i % 2 else -0.06)) for i, x in enumerate(xs)]
        bots = [_P(x, y - 0.045 + (0.06 if i % 2 else -0.06)) for i, x in enumerate(xs)]
        gap = Polygon(*(tops + bots[::-1])).set_fill(BG, 1).set_stroke(width=0)
        g.add(gap)
        for pts in (tops, bots):
            g.add(VMobject().set_points_as_corners(pts).set_stroke(TEXT, 2))
        return g

    def _label(self, i):
        name = self.spec[i][0]
        col = WHITE if name == "OS" else TEXT
        t = Text(name, font_size=self.ls, color=col, weight=BOLD if name == "OS" else NORMAL)
        if t.height > self.cells[i].height - 0.06:
            t.scale_to_fit_height(max(0.08, self.cells[i].height - 0.08))
        return t.move_to(self.cells[i])

    def _fill_now(self, i):
        name = self.spec[i][0]
        op = 0.85 if name == "OS" else 1
        self.cells[i].set_fill(seg_shade(name), op)
        self.hatches[i].set_opacity(0)
        self.texts.submobjects[i] = self._label(i)
        self.names[i] = name

    def fill_region(self, name, nth=0, run_time=0.5):
        i = self.index(name, nth)
        nm = self.spec[i][0]
        t = self._label(i)
        self.texts.submobjects[i] = t
        self.names[i] = nm
        return AnimationGroup(self.cells[i].animate.set_fill(seg_shade(nm), 0.85 if nm == "OS" else 1),
                              self.hatches[i].animate.set_opacity(0), FadeIn(t), run_time=run_time)

    def _addr_text(self, kb):
        return Text(f"{kb}KB", font=MONO_FONT, font_size=self.fs, color=DIM)

    def _add_addr_now(self, kb):
        t = self._addr_text(kb)
        y = self.kb_y(kb)
        top, bot = self.cells[0].get_top()[1], self.cells[-1].get_bottom()[1]
        if abs(y - top) < 1e-6:
            y -= 0.07
        elif abs(y - bot) < 1e-6:
            y += 0.07
        t.move_to(_P(self.cells[0].get_left()[0] - 0.12 - t.width / 2, y))
        self.addresses.add(t)
        self.addr[kb] = t
        return t

    def add_address(self, kb, run_time=0.4):
        if kb in self.addr:
            return Wait(0.01)
        if not len(self.addresses) and self.addresses not in self.submobjects:
            self.add(self.addresses)
        t = self._add_addr_now(kb)
        return FadeIn(t, run_time=run_time)

    def block_in(self, name, f0, f1, color, nth=0, label=None):
        """A colored (outlined) block inside region ``name`` between fractions f0..f1 (not a child)."""
        c = self.region(name, nth)
        t, h = c.get_top()[1], c.height
        r = Rectangle(width=c.width - 0.16, height=h * (f1 - f0)).move_to(_P(c.get_x(), t - h * (f0 + f1) / 2))
        r.set_fill(color, 0.35).set_stroke(color, 3)
        if label:
            lt = Text(label, font_size=12, color=TEXT)
            if lt.height > r.height - 0.04:
                lt.scale_to_fit_height(max(0.06, r.height - 0.06))
            return VGroup(r, lt.move_to(r))
        return VGroup(r)

    def grow_region(self, name, dy, nth=0, run_time=0.8):
        """Animation: region ``name`` grows down by ``dy``; the free region below shrinks."""
        i = self.index(name, nth)
        r, f = self.cells[i], self.cells[i + 1]
        top = r.get_top()[1]
        nh = r.height + dy
        fb = f.get_bottom()[1]
        fh = f.height - dy
        rc = _P(r.get_x(), top - nh / 2)
        fc = _P(f.get_x(), fb + fh / 2)
        nt = self.texts[i].copy().move_to(rc)
        return AnimationGroup(r.animate.stretch_to_fit_height(nh).move_to(rc),
                              f.animate.stretch_to_fit_height(fh).move_to(fc),
                              self.hatches[i + 1].animate.stretch_to_fit_height(max(0.05, fh - 0.04)).move_to(fc),
                              self.texts[i].animate.move_to(nt.get_center()), run_time=run_time)


class SegAddressSpace(_KBColumn):
    """Figure 16.1: ``SegAddressSpace(owner_color=None, width=1.0, height=3.6, addresses=True)``.
    Parts ``cells``/``hatches``/``texts`` (index order code, free, heap, free, stack), ``frame``,
    ``addr[kb]`` (address labels at 0, 2, 4, 7, 14, 16), ``brk``. ``region(name)``, ``kb_y(kb)``."""

    def __init__(self, owner_color=None, width=1.0, height=3.6, addresses=True, font_size=14, label_size=16, **kwargs):
        super().__init__(SEG16_VIRTUAL, width, height, addresses, font_size=font_size, label_size=label_size,
                         filled=True, break_on=3, **kwargs)
        self.frame = SurroundingRectangle(self.cells, buff=0.05, corner_radius=0.05)
        self.frame.set_stroke(owner_color or MEM_COLOR, 4.5, opacity=1.0 if owner_color else 0.0).set_fill(opacity=0)
        self.add(self.frame)
        self.owner_color = owner_color
        tag_role(self, "prop")

    def segment(self, name):
        """(cell, text) of a used segment."""
        return VGroup(self.region(name), self.text_of(name))


class SegPhys64(_KBColumn):
    """Figure 16.2: ``SegPhys64(width=1.2, height=4.2, filled=True)``. Only OS is filled when
    ``filled=False`` (use ``fill_region``). Address labels 0, 16, 28, 32, 34, 64 (``add_address(26)``)."""

    def __init__(self, width=1.2, height=4.2, filled=True, addresses=True, font_size=13, label_size=15, **kwargs):
        super().__init__(SEG16_PHYS, width, height, addresses, font_size=font_size, label_size=label_size,
                         filled=filled, addr_kb=(0, 16, 28, 32, 34, 64), **kwargs)
        tag_role(self, "prop")


class SegmentTable(VGroup):
    """``SegmentTable(columns=(("Segment", 1.1), ("Base", 0.8), ("Size", 0.8)), rows=("Code", "Heap", "Stack"),
    values=None, row_h=0.42, top=(0, 0), center_x=None)``.

    The first column holds the row names with a small segment-shade swatch. Other cells start empty
    unless ``values`` (list of row tuples) is given. Animations: ``fill_row(r, values)``,
    ``set_cell(r, col, text)``, ``highlight_row(r)`` / ``unhighlight()``, ``add_column(name, values, width, at=None)``
    (widens, re-centres on ``center_x``). ``cell(r, col)`` (r = 0 is the header; rows 1..n)."""

    def __init__(self, columns=(("Segment", 1.1), ("Base", 0.8), ("Size", 0.8)), rows=("Code", "Heap", "Stack"),
                 values=None, row_h=0.42, top=(0.0, 0.0), font_size=17, head_size=15, **kwargs):
        super().__init__(**kwargs)
        self.cols = [c for c, _ in columns]
        self.widths = {c: w for c, w in columns}
        self.rows = list(rows)
        self.row_h = row_h
        self.fs, self.hs = font_size, head_size
        self.cx = top[0]
        self.top_y = top[1]
        self.grid = {}           # (r, col) -> rect
        self.vals = {}           # (r, col) -> text mob (or empty VGroup)
        self.hl = None
        xs = self._xs(self.cols)
        for c in self.cols:
            self._build_col(c, xs[c])
        if values:
            for r, vs in enumerate(values, start=1):
                for c, v in zip(self.cols[1:], vs):
                    self._set_now(r, c, v)
        tag_role(self, "prop")

    # -- geometry
    def total_width(self, cols=None):
        return sum(self.widths[c] for c in (cols or self.cols))

    def _xs(self, cols):
        W = sum(self.widths[c] for c in cols)
        x = self.cx - W / 2
        out = {}
        for c in cols:
            out[c] = x + self.widths[c] / 2
            x += self.widths[c]
        return out

    def _ry(self, r):
        return self.top_y - self.row_h * (r + 0.5)

    def _build_col(self, c, x):
        w = self.widths[c]
        for r in range(len(self.rows) + 1):
            rect = Rectangle(width=w, height=self.row_h).move_to(_P(x, self._ry(r)))
            if r == 0:
                rect.set_fill(CARD_FILL, 1).set_stroke(DIM, 1.5)
            else:
                rect.set_fill(BG, 1).set_stroke(DIM, 1.5)
            self.grid[(r, c)] = rect
            self.add(rect)
            if r == 0:
                t = Text(c, font_size=self.hs, color=DIM) if c else VGroup()
            elif c == self.cols[0] and c == "Segment":
                name = self.rows[r - 1]
                sw = Square(0.16).set_fill(seg_shade(name.lower()), 1).set_stroke(MEM_COLOR, 1.2)
                t = VGroup(sw, Text(name, font_size=self.fs, color=TEXT)).arrange(RIGHT, buff=0.1)
            else:
                t = VGroup()
            t.move_to(rect)
            self.vals[(r, c)] = t
            self.add(t)

    def cell(self, r, c):
        return self.grid[(r, c)]

    def value(self, r, c):
        return self.vals[(r, c)]

    def row_group(self, r):
        return VGroup(*[self.grid[(r, c)] for c in self.cols])

    def _text(self, s, c):
        t = mono_text(s, self.fs if len(s) < 8 else self.fs - 2, TEXT)
        if t.width > self.widths[c] - 0.1:
            t.scale_to_fit_width(self.widths[c] - 0.1)
        return t

    def _set_now(self, r, c, s):
        old = self.vals[(r, c)]
        t = self._text(s, c).move_to(self.grid[(r, c)])
        i = self.submobjects.index(old)
        self.submobjects[i] = t
        self.vals[(r, c)] = t
        return old, t

    # -- animations
    def set_cell(self, r, c, s, run_time=0.4):
        old, t = self._set_now(r, c, s)
        anims = [FadeIn(t, scale=1.2)]
        if old.has_points() or len(old.submobjects):
            anims.insert(0, FadeOut(old, scale=0.8))
        return AnimationGroup(*anims, run_time=run_time)

    def fill_row(self, r, values, run_time=0.6):
        return AnimationGroup(*[self.set_cell(r, c, v) for c, v in zip(self.cols[1:], values)],
                              lag_ratio=0.3, run_time=run_time)

    def highlight_row(self, r, color=CPU_COLOR, run_time=0.4):
        if self.hl is not None:
            self.remove(self.hl)
        self.hl = SurroundingRectangle(self.row_group(r), buff=0.0).set_stroke(color, 4).set_fill(color, 0.12)
        self.add(self.hl)
        return Create(self.hl, run_time=run_time)

    def unhighlight(self, run_time=0.3):
        h = self.hl
        self.hl = None
        if h is None:
            return Wait(0.01)
        self.remove(h)
        return FadeOut(h, run_time=run_time)

    def add_column(self, name, values, width, at=None, run_time=0.8):
        """Insert a column (``at`` index, default last); existing columns slide so the table stays
        centred on its x. ``values`` = one string per row."""
        self.widths[name] = width
        new_cols = list(self.cols)
        new_cols.insert(len(new_cols) if at is None else at, name)
        xs = self._xs(new_cols)
        moves = []
        for c in self.cols:
            dx = xs[c] - self.grid[(0, c)].get_x()
            if abs(dx) > 1e-6:
                for r in range(len(self.rows) + 1):
                    moves.append(VGroup(self.grid[(r, c)], self.vals[(r, c)]).animate.shift(RIGHT * dx))
        hl_anim = []
        if self.hl is not None:
            h = self.hl
            self.remove(h)
            self.hl = None
            hl_anim.append(FadeOut(h, run_time=0.2))
        self.cols = new_cols
        self._build_col(name, xs[name])
        new = VGroup()
        for r in range(len(self.rows) + 1):
            if r >= 1 and values:
                self._set_now(r, name, values[r - 1])
            new.add(self.grid[(r, name)], self.vals[(r, name)])
        tag_role(self, "prop")      # the new cells belong to the table unit too
        # new column: start hidden, fade in after the slide
        return Succession(AnimationGroup(*hl_anim, *moves, run_time=run_time * 0.55),
                          FadeIn(new, run_time=run_time * 0.45))

    def column_group(self, c):
        return VGroup(*[VGroup(self.grid[(r, c)], self.vals[(r, c)]) for r in range(len(self.rows) + 1)])


class SegAddressBits(VGroup):
    """``SegAddressBits(n=14, seg_bits=2, cell_w=0.3, cell_h=0.42)``: cells (bit n-1 at the left),
    bit numbers above, braces + "segment" / "offset" labels below (``brackets``, not shown until
    added). ``write_groups(bits, groups)`` -> list of animations (one per group), ``digits``,
    ``clear_bits()``."""

    def __init__(self, n=14, seg_bits=2, cell_w=0.3, cell_h=0.42, font_size=20, **kwargs):
        super().__init__(**kwargs)
        self.n, self.sb = n, seg_bits
        self.cells = VGroup()
        for i in range(n):
            c = Rectangle(width=cell_w, height=cell_h)
            col = VIRT if i < seg_bits else MEM_COLOR
            c.set_fill(col, 0.18).set_stroke(DIM, 1.5)
            self.cells.add(c)
        self.cells.arrange(RIGHT, buff=0)
        self.nums = VGroup(*[Text(str(n - 1 - i), font=MONO_FONT, font_size=11, color=DIM).next_to(c, UP, buff=0.06)
                             for i, c in enumerate(self.cells)])
        self.seg_cells = VGroup(*self.cells[:seg_bits])
        self.off_cells = VGroup(*self.cells[seg_bits:])
        self.brackets = VGroup()
        self.fs = font_size
        self.digits = VGroup()
        self.add(self.cells, self.nums)
        tag_role(self, "prop")

    def _make_brackets(self):
        b1 = Brace(self.seg_cells, DOWN, buff=0.05, sharpness=1.5).set_color(VIRT)
        b2 = Brace(self.off_cells, DOWN, buff=0.05).set_color(MEM_COLOR)
        l1 = Text("segment", font_size=15, color=VIRT).next_to(b1, DOWN, buff=0.05)
        l2 = Text("offset", font_size=15, color=MEM_COLOR).next_to(b2, DOWN, buff=0.05)
        if l1.get_right()[0] > l2.get_left()[0] - 0.1:
            l1.shift(LEFT * (l1.get_right()[0] - l2.get_left()[0] + 0.15))
        self.brackets = VGroup(VGroup(b1, l1), VGroup(b2, l2))
        return self.brackets

    def brackets_now(self):
        """Add the braces + labels instantly (for a "starts with" state)."""
        self.add(self._make_brackets())
        return self

    def show_brackets(self, run_time=0.8):
        self.add(self._make_brackets())
        return AnimationGroup(GrowFromCenter(self.brackets[0]), GrowFromCenter(self.brackets[1]), lag_ratio=0.5, run_time=run_time)

    def make_digits(self, bits):
        bits = bits.replace(" ", "")
        return VGroup(*[Text(b, font=MONO_FONT, font_size=self.fs, color=TEXT).move_to(c) for b, c in zip(bits, self.cells)])

    def write_groups(self, bits, groups, run_time=0.5):
        """Set the digits and return one FadeIn animation per group (lengths in ``groups``)."""
        if len(self.digits):
            self.remove(self.digits)
        self.digits = self.make_digits(bits)   # not a child until ``adopt_digits()``: the FadeIns introduce them
        out, k = [], 0
        for g in groups:
            out.append(LaggedStart(*[FadeIn(d, scale=1.3) for d in self.digits[k:k + g]], lag_ratio=0.2, run_time=run_time))
            k += g
        return out

    def adopt_digits(self):
        """Make the current digits part of the strip (so moves / fades of the strip carry them)."""
        if self.digits not in self.submobjects:
            self.add(self.digits)
        return self

    def clear_bits(self, run_time=0.4):
        d = self.digits
        self.digits = VGroup()
        self.remove(d)
        return FadeOut(d, run_time=run_time)


class FragColumn(VGroup):
    """Figure 16.6: ``FragColumn(blocks, total_kb=64, unit_kb=8, width=1.4, height=4.4, addresses=True)``.

    ``blocks`` = list of (name, kb0, kb1, color) for OS / allocated blocks; everything else is a
    hatched hole. ``relayout(new_blocks)`` animates the blocks to new places (compaction) and
    rebuilds the holes. ``block(name)``, ``holes`` (VGroup), ``hole_rect(i)``, ``kb_y(kb)``."""

    def __init__(self, blocks, total_kb=64, unit_kb=8, width=1.4, height=4.4, addresses=True, font_size=13, **kwargs):
        super().__init__(**kwargs)
        self.total, self.unit = total_kb, unit_kb
        self.w, self.h = width, height
        self.outline = Rectangle(width=width, height=height).set_stroke(MEM_COLOR, 3).set_fill(BG, 1)
        self.add(self.outline)
        self.holes = VGroup()
        self.add(self.holes)
        self.blocks = {}
        self.spec = []
        self.addresses = VGroup()
        if addresses:
            for kb in range(0, total_kb + 1, unit_kb):
                t = Text(f"{kb}KB", font=MONO_FONT, font_size=font_size, color=DIM)
                y = self.kb_y(kb)
                if kb == 0:
                    y -= 0.07
                elif kb == total_kb:
                    y += 0.07
                t.move_to(_P(-width / 2 - 0.12 - t.width / 2, y))
                self.addresses.add(t)
            self.add(self.addresses)
        for name, a, b, col in blocks:
            blk = self._block(name, a, b, col)
            self.blocks[name] = blk
            self.add(blk)
        self.spec = [(n, a, b, c) for n, a, b, c in blocks]
        self._rebuild_holes_now()
        tag_role(self, "prop")

    def kb_y(self, kb):
        top = self.outline.get_top()[1]
        return top - self.outline.height * kb / self.total

    def _rect(self, a, b):
        x = self.outline.get_x()
        y0, y1 = self.kb_y(a), self.kb_y(b)
        return Rectangle(width=self.w, height=y0 - y1).move_to(_P(x, (y0 + y1) / 2))

    def _block(self, name, a, b, col):
        r = self._rect(a, b).set_fill(col, 0.85).set_stroke(MEM_COLOR, 3)
        t = Text(name, font_size=16, color=WHITE if name == "OS" else BG, weight=BOLD).move_to(r)
        return VGroup(r, t)

    def _hole_spans(self, spec):
        used = sorted((a, b) for _, a, b, _ in spec)
        spans, cur = [], 0
        for a, b in used:
            if a > cur:
                spans.append((cur, a))
            cur = max(cur, b)
        if cur < self.total:
            spans.append((cur, self.total))
        return spans

    def _make_holes(self, spec):
        g = VGroup()
        for a, b in self._hole_spans(spec):
            r = self._rect(a, b)
            hz = _hatch(self.w, r.height).move_to(r)
            g.add(VGroup(hz, r.set_fill(opacity=0).set_stroke(MEM_COLOR, 3)))
        return g

    def _rebuild_holes_now(self):
        new = self._make_holes(self.spec)
        i = self.submobjects.index(self.holes)
        self.submobjects[i] = new
        self.holes = new

    def block(self, name):
        return self.blocks[name]

    def hole_rect(self, i):
        return self.holes[i][1]

    def free_kb(self):
        return [b - a for a, b in self._hole_spans(self.spec)]

    def relayout(self, new_blocks, run_time=1.2):
        """Animation: blocks slide to new (kb0, kb1); the holes cross-fade to the new holes."""
        old_holes = self.holes
        spec = []
        moves = []
        for name, a, b in new_blocks:
            col = dict((n, c) for n, _, _, c in self.spec)[name]
            spec.append((name, a, b, col))
            tgt = self._rect(a, b)
            moves.append(self.blocks[name].animate.move_to(tgt.get_center()))
        self.spec = spec
        new = self._make_holes(spec)
        i = self.submobjects.index(old_holes)
        self.submobjects[i] = new
        self.holes = new
        tag_role(self, "prop")      # new holes are part of the column unit
        return AnimationGroup(FadeOut(old_holes, run_time=run_time * 0.4), *moves,
                              late_fade(new, run_time * 0.6, run_time * 0.4), run_time=run_time)


def late_fade(mob, delay, rt):
    return AnimationGroup(Wait(delay), FadeIn(mob, run_time=rt), lag_ratio=1)
