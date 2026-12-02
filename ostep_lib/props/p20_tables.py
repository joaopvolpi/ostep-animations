"""Smaller-page-table props (owner: episode 20; multi-level / hybrid / inverted tables).

API (only add, never rename or remove)
--------------------------------------
``DIR_COLOR`` (``VIRT``, page-directory index / directory frame), ``DIR2_COLOR`` (a lighter tint, second
directory level), ``PTI_COLOR`` (``USER_COLOR``, page-table index / page-of-PTEs frame).

``FramedTable(table, title=None, color=DIR_COLOR, pad=0.08, title_size=18)``
    Wraps any table mobject (e.g. p18 ``PageTable``) in a colored frame with a small title above it.
    Parts: ``table``, ``frame``, ``title``.  ``light(r, color)`` -> animation (row glow, needs ``table.highlight_row``).

``page_directory(entries, row_h=0.3, font_size=16, title="Page Directory", pdbr=None, widths=(0.6, 0.8))``
    A p18 ``PageTable`` with columns (valid, PFN) inside a ``FramedTable`` (``DIR_COLOR``). ``entries``
    = list of PFNs (``None`` = invalid).  ``pdbr`` adds a small "PDBR n" register cell above (part ``pdbr``).

``pte_page(rows, title, columns=("valid", "prot", "PFN"), row_h=0.25, font_size=14, color=PTI_COLOR)``
    A page of PTEs: a p18 ``PageTable`` in a ``FramedTable``.

``SegmentMMU(rows=("code", "heap", "stack"), width=3.6, row_h=0.6)``: the episode-15 MMU look with a base and
    a bounds register per segment.  ``base_cell(i)``, ``bounds_cell(i)``, ``row_label(i)``;
    animations ``set_base(i, text)``, ``set_bounds(i, text)``, ``light(i, color)``.

``BillCard(lines=(), width=2.5)``: a receipt (zig-zag bottom, header "THE BILL").  Lines are numbered
    receipt items; ``old`` ones show dimmed.  ``add_line(text)`` -> animation (the card grows downward,
    the new line writes).  ``slide_in()`` / ``slide_out()``.

``InvertedTable(entries, row_h=0.4, width=2.0)``: one row per physical frame; ``entries`` = list of
    ``(color, "VPN n")`` or ``None`` (free).  Parts ``rows``, ``dots``, ``texts``.  ``row(i)``,
    ``fill_row(i)`` -> animation (dot + text appear), ``light(i, color)``.

``index_brace(cells, label, color, direction=DOWN, font_size=18, tint=True)`` -> VGroup(brace, label);
    with ``tint`` the cells' fill tints to ``color`` (part ``tints``, a list of the tinted copies).

``AddressBits(n_bits, cell=0.4, numbers=True, number_size=12, bit_size=18)``: a plain row of bit cells
    numbered n-1..0 (book figures 20.x).  ``cells`` (left = highest bit), ``bits`` (containers),
    ``cells_for(hi, lo)`` -> VGroup of the cells for bit numbers hi..lo, ``set_bits(s)`` -> animation,
    ``set_bits_now(s)``.

Mini glyphs (≈0.9 tall, for lists and spectra): ``mini_linear()``, ``mini_tree()``, ``mini_segments()``,
``mini_inverted()``, ``mini_seesaw()``, ``mini_bigpage()``.
"""
import numpy as np
from manim import *

from ..style import *
from ..characters.base import mix
from .core import mono_text, outline_of, CARD_FILL
from .p04_icons import hatch_rect

__all__ = ["DIR_COLOR", "DIR2_COLOR", "PTI_COLOR", "FramedTable", "page_directory", "pte_page", "SegmentMMU",
           "BillCard", "InvertedTable", "index_brace", "AddressBits", "mini_linear", "mini_tree",
           "mini_segments", "mini_inverted", "mini_seesaw", "mini_bigpage"]

DIR_COLOR = VIRT
DIR2_COLOR = mix(VIRT, "#FFFFFF", 0.45)
PTI_COLOR = USER_COLOR
_GREY = "#5A5A5A"


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


# ---------------------------------------------------------------------------
# framed tables (wrap episode 18's PageTable)
# ---------------------------------------------------------------------------
class FramedTable(VGroup):
    def __init__(self, table, title=None, color=DIR_COLOR, pad=0.08, title_size=18, **kwargs):
        super().__init__(**kwargs)
        self.table = table
        self.color = color
        self.frame = SurroundingRectangle(table, buff=pad, corner_radius=0.06).set_stroke(color, 3).set_fill(opacity=0)
        self.title = VGroup()
        if title:
            self.title = Text(title, font_size=title_size, color=color, weight=BOLD)
            self.title.next_to(self.frame, UP, buff=0.08)
        self.add(self.table, self.frame, self.title)

    def light(self, r, color=None):
        return self.table.highlight_row(r, color or self.color)

    def row_center(self, r):
        return self.table.row_center(r)

    def row_right(self, r):
        return _P(self.frame.get_right()[0], self.table.row_center(r)[1])

    def row_left(self, r):
        return _P(self.frame.get_left()[0], self.table.row_center(r)[1])


def _page_table(rows, columns, row_h, font_size, widths, color=None):
    from .p18_paging import PageTable
    kw = dict(columns=columns, row_h=row_h, font_size=font_size, color=color)
    if widths is not None:
        kw["col_widths"] = list(widths)
    return PageTable(rows, **kw)


def page_directory(entries, row_h=0.3, font_size=16, title="Page Directory", pdbr=None, widths=(0.6, 0.8),
                   color=DIR_COLOR):
    rows = [(1 if e is not None else 0, e) for e in entries]
    t = _page_table(rows, ("valid", "PFN"), row_h, font_size, widths, color)
    ft = FramedTable(t, title=title, color=color)
    ft.pdbr = VGroup()
    if pdbr is not None:
        cell = Rectangle(width=0.8, height=0.34).set_fill(mix(KERNEL_COLOR, BG, 0.85), 1).set_stroke(KERNEL_COLOR, 2)
        val = mono_text(str(pdbr), 16, TEXT).move_to(cell)
        nm = Text("PDBR", font_size=15, color=DIM).next_to(cell, LEFT, buff=0.1)
        reg = VGroup(cell, val, nm)
        anchor = ft.title if len(ft.title.submobjects) or ft.title.has_points() else ft.frame
        reg.next_to(anchor, UP, buff=0.12)
        ft.pdbr = reg
        ft.add(reg)
    return ft


def pte_page(rows, title=None, columns=("valid", "prot", "PFN"), row_h=0.25, font_size=14, color=PTI_COLOR,
             widths=None):
    t = _page_table(rows, columns, row_h, font_size, widths, color)
    return FramedTable(t, title=title, color=color, title_size=16)


# ---------------------------------------------------------------------------
# hybrid: one base/bounds pair per segment
# ---------------------------------------------------------------------------
class SegmentMMU(VGroup):
    def __init__(self, rows=("code", "heap", "stack"), width=3.6, row_h=0.6, **kwargs):
        super().__init__(**kwargs)
        n = len(rows)
        h = 0.55 + n * row_h + 0.15
        self.box = RoundedRectangle(width=width, height=h, corner_radius=0.15).set_fill(CARD_FILL, 1).set_stroke(DIM, 2.5)
        self.label = Text("MMU", font_size=18, color=DIM, weight=BOLD)
        self.label.move_to(self.box.get_corner(UL) + _P(0.14, -0.1), aligned_edge=UL)
        top = h / 2 - 0.55
        xb, xd = width * 0.02, width * 0.3
        self.heads = VGroup(Text("base", font_size=15, color=DIM).move_to(_P(xb, top + 0.12)),
                            Text("bounds", font_size=15, color=DIM).move_to(_P(xd, top + 0.12)))
        self.labels, self.bases, self.bounds, self.base_vals, self.bound_vals = [VGroup() for _ in range(5)]
        self.ys = []
        for i, name in enumerate(rows):
            y = top - row_h * (i + 0.5)
            self.ys.append(y)
            self.labels.add(Text(name, font_size=18, color=TEXT).move_to(_P(-width / 2 + 0.2, y), aligned_edge=LEFT))
            for grp, vals, x, w in ((self.bases, self.base_vals, xb, 0.9), (self.bounds, self.bound_vals, xd, 0.6)):
                c = Rectangle(width=w, height=0.36).set_fill(mix(KERNEL_COLOR, BG, 0.85), 1).set_stroke(KERNEL_COLOR, 2)
                c.move_to(_P(x, y))
                grp.add(c)
                vals.add(VGroup().move_to(c))
        self.glows = VGroup(*[Rectangle(width=width - 0.16, height=row_h - 0.08).move_to(_P(0, y))
                              .set_fill(CPU_COLOR, 0).set_stroke(width=0) for y in self.ys])
        self.add(self.box, self.glows, self.label, self.heads, self.labels, self.bases, self.bounds,
                 self.base_vals, self.bound_vals)

    def base_cell(self, i):
        return self.bases[i]

    def bounds_cell(self, i):
        return self.bounds[i]

    def row_label(self, i):
        return self.labels[i]

    def _set(self, vals, cells, i, text, run_time):
        old = vals[i]
        new = mono_text(str(text), 16, TEXT).move_to(cells[i])
        vals.submobjects[i] = new
        anims = [FadeIn(new, scale=1.3)]
        if old.has_points() or len(old.submobjects):
            anims.insert(0, FadeOut(old, scale=0.7))
        return AnimationGroup(*anims, run_time=run_time)

    def set_base(self, i, text, run_time=0.4):
        return self._set(self.base_vals, self.bases, i, text, run_time)

    def set_bounds(self, i, text, run_time=0.4):
        return self._set(self.bound_vals, self.bounds, i, text, run_time)

    def light(self, i, color=CPU_COLOR, run_time=0.5, on=True):
        return self.glows[i].animate(run_time=run_time).set_fill(color, 0.28 if on else 0)


# ---------------------------------------------------------------------------
# the bill (a receipt of costs)
# ---------------------------------------------------------------------------
class BillCard(VGroup):
    LINE_H = 0.36

    def __init__(self, lines=(), old=0, width=2.5, font_size=17, **kwargs):
        super().__init__(**kwargs)
        self.w, self.fs = width, font_size
        self.header = Text("THE BILL", font_size=19, color=TEXT, weight=BOLD)
        self.rule = DashedLine(_P(-width / 2 + 0.15, 0), _P(width / 2 - 0.15, 0), dash_length=0.06).set_stroke(DIM, 1.5)
        self.items = VGroup()
        self.paper = VMobject()
        self.add(self.paper, self.header, self.rule, self.items)
        for k, s in enumerate(lines):
            self.items.add(self._line(s, len(self.items), dim=k < old))
        self._layout()

    def _line(self, s, k, dim=False):
        t = Text(f"{k + 1}. {s}", font_size=self.fs, color=DIM if dim else TEXT)
        if t.width > self.w - 0.3:
            t.scale_to_fit_width(self.w - 0.3)
        return t

    def _paper_for(self, n):
        w = self.w
        h = 0.62 + max(n, 1) * self.LINE_H + 0.18
        top = 0.0
        pts = [_P(-w / 2, top), _P(w / 2, top), _P(w / 2, top - h)]
        k = 10
        for j in range(1, k + 1):
            x = w / 2 - j * w / k
            y = top - h + (0.09 if j % 2 else 0)
            pts.append(_P(x, y))
        pts.append(_P(-w / 2, top - h))
        p = Polygon(*pts).set_fill(mix(CARD_FILL, TEXT, 0.06), 1).set_stroke(DIM, 2)
        return p

    def _layout(self):
        anchor = self.get_top() if len(self.paper.points) else _P(0, 0)
        p = self._paper_for(len(self.items))
        if len(self.paper.points):
            p.move_to(self.paper.get_top(), aligned_edge=UP)
        self.paper.become(p)
        top = self.paper.get_top()
        self.header.move_to(top + DOWN * 0.24)
        self.rule.move_to(top + DOWN * 0.47)
        for k, it in enumerate(self.items):
            it.move_to(_P(self.paper.get_left()[0] + 0.15, top[1] - 0.62 - self.LINE_H * (k + 0.5)), aligned_edge=LEFT)
        return anchor

    def add_line(self, s, run_time=0.8):
        """The card grows downward, older lines dim, the new line writes."""
        olds = [it for it in self.items]
        t = self._line(s, len(self.items))
        newpaper = self._paper_for(len(self.items) + 1).move_to(self.paper.get_top(), aligned_edge=UP)
        top = self.paper.get_top()
        t.move_to(_P(self.paper.get_left()[0] + 0.15, top[1] - 0.62 - self.LINE_H * (len(self.items) + 0.5)), aligned_edge=LEFT)
        self.items.add(t)
        anims = [Transform(self.paper, newpaper, run_time=run_time * 0.5),
                 late(run_time * 0.4, Write(t, run_time=run_time * 0.6))]
        anims += [o.animate(run_time=run_time * 0.5).set_color(DIM) for o in olds]
        return AnimationGroup(*anims)

    def slide_in(self, run_time=0.8):
        return FadeIn(self, shift=LEFT * 1.2, run_time=run_time)

    def slide_out(self, run_time=0.6):
        return FadeOut(self, shift=RIGHT * 1.2, run_time=run_time)


def late(delay, anim):
    return AnimationGroup(Wait(delay), anim, lag_ratio=1)


# ---------------------------------------------------------------------------
# inverted page table
# ---------------------------------------------------------------------------
class InvertedTable(VGroup):
    def __init__(self, entries, row_h=0.4, width=2.0, font_size=17, title="inverted table", **kwargs):
        super().__init__(**kwargs)
        n = len(entries)
        self.rh = row_h
        self.rows = VGroup(*[Rectangle(width=width, height=row_h).set_fill(BG, 1).set_stroke(DIM, 1.5)
                             .move_to(_P(0, (n / 2 - k - 0.5) * row_h)) for k in range(n)])
        self.frame = Rectangle(width=width, height=n * row_h).set_stroke(TEXT, 2.5).set_fill(opacity=0)
        self.dots, self.texts = VGroup(), VGroup()
        for k, e in enumerate(entries):
            r = self.rows[k]
            if e is None:
                d = VGroup().move_to(r)
                t = Text("free", font_size=font_size - 2, color=DIM).move_to(r)
            else:
                col, s = e
                d = Dot(radius=0.09).set_fill(col, 1).set_stroke(outline_of(col), 1.5).move_to(r.get_left() + RIGHT * 0.3)
                t = mono_text(s, font_size, TEXT).move_to(r.get_center() + RIGHT * 0.2)
            self.dots.add(d)
            self.texts.add(t)
        self.title = Text(title, font_size=18, color=DIM).next_to(self.frame, UP, buff=0.1) if title else VGroup()
        self.glows = VGroup(*[r.copy().set_fill(CPU_COLOR, 0).set_stroke(width=0) for r in self.rows])
        self.add(self.rows, self.glows, self.frame, self.dots, self.texts, self.title)

    def row(self, i):
        return self.rows[i]

    def fill_row(self, i, run_time=0.4):
        parts = [m for m in (self.dots[i], self.texts[i]) if m.has_points() or len(m.submobjects)]
        return AnimationGroup(*[FadeIn(m, scale=1.2) for m in parts], run_time=run_time)

    def light(self, i, color=CPU_COLOR, run_time=0.5, on=True):
        return self.glows[i].animate(run_time=run_time).set_fill(color, 0.35 if on else 0)


# ---------------------------------------------------------------------------
# address bits with numbered cells, index braces
# ---------------------------------------------------------------------------
class AddressBits(VGroup):
    def __init__(self, n_bits, cell=0.4, height=None, numbers=True, number_size=12, bit_size=18, **kwargs):
        super().__init__(**kwargs)
        self.n = n_bits
        self.bs = bit_size
        h = height or min(0.42, max(cell, 0.3))
        self.cells = VGroup(*[Rectangle(width=cell, height=h).set_fill(BG, 1).set_stroke(TEXT, 1.6)
                              for _ in range(n_bits)]).arrange(RIGHT, buff=0)
        self.numbers = VGroup()
        if numbers:
            for k, c in enumerate(self.cells):
                t = Text(str(n_bits - 1 - k), font_size=number_size, color=DIM)
                if t.width > cell * 0.9:
                    t.scale_to_fit_width(cell * 0.9)
                t.next_to(c, DOWN, buff=0.05)
                self.numbers.add(t)
        self.bits = VGroup(*[VGroup().move_to(c) for c in self.cells])
        self.add(self.cells, self.numbers, self.bits)

    def idx(self, bit):
        return self.n - 1 - bit

    def cells_for(self, hi, lo):
        return VGroup(*[self.cells[self.idx(b)] for b in range(hi, lo - 1, -1)])

    def _bit(self, ch, k):
        return mono_text(ch, self.bs, TEXT).move_to(self.cells[k])

    def set_bits_now(self, s):
        s = s.replace(" ", "")
        for k, ch in enumerate(s):
            self.bits.submobjects[k] = self._bit(ch, k)
        return self

    def set_bits(self, s, run_time=1.0):
        s = s.replace(" ", "")
        news = []
        for k, ch in enumerate(s):
            b = self._bit(ch, k)
            self.bits.submobjects[k] = b
            news.append(FadeIn(b, shift=DOWN * 0.1))
        return LaggedStart(*news, lag_ratio=0.08, run_time=run_time)


def index_brace(cells, label, color=TEXT, direction=DOWN, font_size=18, tint=True, buff=0.06):
    br = Brace(cells, direction, buff=buff).set_color(color)
    lab = Text(label, font_size=font_size, color=color)
    lab.next_to(br, direction, buff=0.06)
    g = VGroup(br, lab)
    g.brace, g.label = br, lab
    g.tints = VGroup()
    if tint:
        for c in cells:
            g.tints.add(c.copy().set_fill(color, 0.35).set_stroke(width=0))
    return g


# ---------------------------------------------------------------------------
# mini glyphs
# ---------------------------------------------------------------------------
def mini_linear(height=0.9, color=MEM_COLOR):
    w = 0.32
    col = Rectangle(width=w, height=height).set_stroke(color, 2).set_fill(BG, 1)
    n = 9
    lines = VGroup(*[Line(_P(-w / 2, height / 2 - height * k / n), _P(w / 2, height / 2 - height * k / n)).set_stroke(DIM, 1)
                     for k in range(1, n)])
    grey = VGroup(*[Rectangle(width=w - 0.04, height=height / n - 0.03).set_fill(_GREY, 0.8).set_stroke(width=0)
                    .move_to(_P(0, height / 2 - height * (k + 0.5) / n)) for k in range(2, n - 2)])
    return VGroup(col, grey, lines)


def mini_tree(height=0.9):
    d = Rectangle(width=0.34, height=0.26).set_stroke(DIR_COLOR, 2).set_fill(BG, 1).move_to(_P(-0.42, 0))
    p1 = Rectangle(width=0.34, height=0.26).set_stroke(PTI_COLOR, 2).set_fill(BG, 1).move_to(_P(0.32, 0.3))
    p2 = Rectangle(width=0.34, height=0.26).set_stroke(PTI_COLOR, 2).set_fill(BG, 1).move_to(_P(0.32, -0.3))
    a1 = Line(d.get_right(), p1.get_left()).set_stroke(TEXT, 1.5)
    a2 = Line(d.get_right(), p2.get_left()).set_stroke(TEXT, 1.5)
    g = VGroup(a1, a2, d, p1, p2)
    return g.scale(height / 0.86)


def mini_segments(height=0.9):
    from .p16_segments import seg_shade
    rects = VGroup()
    for k, (nm, hh) in enumerate((("code", 0.25), ("heap", 0.2), ("stack", 0.25))):
        rects.add(Rectangle(width=0.32, height=hh).set_fill(seg_shade(nm), 1).set_stroke(TEXT, 1.5))
    rects.arrange(DOWN, buff=0.12)
    return rects.scale_to_fit_height(height)


def mini_inverted(height=0.9):
    n = 5
    rows = VGroup()
    cols = [PROCESS_COLORS[0], PROCESS_COLORS[1], PROCESS_COLORS[2], PROCESS_COLORS[0], PROCESS_COLORS[1]]
    for k in range(n):
        r = Rectangle(width=0.6, height=height / n).set_stroke(DIM, 1.2).set_fill(BG, 1)
        d = Dot(radius=0.045).set_fill(cols[k], 1).move_to(r.get_left() + RIGHT * 0.12)
        rows.add(VGroup(r, d))
    return rows.arrange(DOWN, buff=0)


def mini_seesaw(width=0.9):
    piv = Polygon(_P(-0.1, -0.2), _P(0.1, -0.2), _P(0, 0)).set_fill(DIM, 1).set_stroke(width=0)
    beam = Line(_P(-width / 2, -0.12), _P(width / 2, 0.12)).set_stroke(TEXT, 3)
    return VGroup(piv, beam)


def mini_bigpage(size=0.8):
    fr = Square(size).set_stroke(MEM_COLOR, 2).set_fill(BG, 1)
    used = Rectangle(width=size, height=size * 0.2).set_fill(MEM_COLOR, 0.7).set_stroke(width=0).move_to(fr.get_top(), aligned_edge=UP)
    h = hatch_rect(size - 0.04, size * 0.78, spacing=0.1, stroke_width=1.0, fill=BG).move_to(fr.get_bottom() + UP * (size * 0.4))
    return VGroup(fr, h, used)
