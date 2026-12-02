"""Episode 19 props (owner: 19): the TLB and its companions.

* ``TLBTable(rows=4, columns=("VPN", "PFN"), col_widths=None, row_h=0.34, font_size=20, title="TLB")``:
  a small table (header + rows).  ``set_row(i, values, tint=None)`` / ``set_row_now``, ``clear_row(i)``,
  ``clear_rows()``, ``flash_row(i, color)``, ``flash_all(color)``, ``search(hit_row)`` (all rows flash
  in parallel, the hit row ends green), ``flush()`` (valid column -> 0, rows greyed),
  ``grey_rows()``; points ``row_left(i)``, ``row_right(i)``, ``cell_center(i, j)``, ``entry_point()``,
  ``exit_point()``.  Parts: ``frame``, ``header``, ``row_rects``, ``seps``, ``vals[i][j]``, ``title``.
* ``TLBBox(tlb, width=3.4, height=2.3, label="MMU")``: the episode-15 MMU box holding a TLB.
* ``HitMissStrip(n=10, cell=0.32, indices=True)``: a row of marks; ``stamp(i, hit)``, ``unstamp(i)``,
  ``regroup(groups, gap)``, ``pulse(hits=True)``.  ``marks``, ``letters``.
* ``TripCounter(n=0)``: "memory trips: n"; ``set(n)`` animation (label and number share one Text).
* ``MipsEntry()``: Figure 19.4's 64-bit MIPS TLB entry (two rows of 32 bit-cells); ``field(name)``,
  ``light(name, color)``.
* ``exception_flag(color)``: a small red pennant (a trap / exception being raised).
* Colors: ``TLB_HIT`` (green) and ``TLB_MISS`` (red).
"""
import numpy as np
from manim import *

from ostep_lib.style import *
from ostep_lib.characters.base import mix
from ostep_lib.props.core import outline_of, mono_text, CARD_FILL

__all__ = ["TLB_HIT", "TLB_MISS", "TLBTable", "TLBBox", "HitMissStrip", "TripCounter", "MipsEntry",
           "exception_flag"]

TLB_HIT = "#8BE07A"
TLB_MISS = "#E5534B"


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def _flash_fill(rect, color, peak=0.65, run_time=0.5, owner=None):
    """There-and-back fill pulse of ``rect`` toward ``color`` (keeps its own fill afterwards).
    The animation runs on ``owner`` (the whole prop) so the rect is not pulled above the prop's texts."""
    c0 = rect.get_fill_color()
    o0 = rect.get_fill_opacity()

    def upd(m, a):
        k = there_and_back(a)
        rect.set_fill(interpolate_color(ManimColor(c0), ManimColor(color), k), o0 + (peak - o0) * k)

    return UpdateFromAlphaFunc(owner if owner is not None else rect, upd, run_time=run_time)


def _flash_many(owner, rects, colors, peaks, run_time=0.5):
    """Several rects pulse at once, in one animation on ``owner`` (one animation per mobject)."""
    start = [(r.get_fill_color(), r.get_fill_opacity()) for r in rects]

    def upd(m, a):
        k = there_and_back(a)
        for r, (c0, o0), col, pk in zip(rects, start, colors, peaks):
            r.set_fill(interpolate_color(ManimColor(c0), ManimColor(col), k), o0 + (pk - o0) * k)

    return UpdateFromAlphaFunc(owner, upd, run_time=run_time)


def _fill_to(owner, rect, color, opacity, run_time=0.5):
    """Animate ``rect``'s fill to (color, opacity) while animating ``owner`` (keeps z-order)."""
    c0, o0 = rect.get_fill_color(), rect.get_fill_opacity()

    def upd(m, a):
        rect.set_fill(interpolate_color(ManimColor(c0), ManimColor(color), a), o0 + (opacity - o0) * a)

    return UpdateFromAlphaFunc(owner, upd, run_time=run_time)


# ---------------------------------------------------------------------------
# TLB table
# ---------------------------------------------------------------------------
class TLBTable(VGroup):
    def __init__(self, rows=4, columns=("VPN", "PFN"), col_widths=None, row_h=0.34, font_size=20,
                 title="TLB", title_size=20, **kwargs):
        super().__init__(**kwargs)
        self.n, self.cols = rows, list(columns)
        self.fs = font_size
        widths = list(col_widths or [0.9] * len(columns))
        self.widths = widths
        W = sum(widths)
        self.W, self.rh = W, row_h
        top = (rows + 1) * row_h / 2
        self.xs = []
        x = -W / 2
        for w in widths:
            self.xs.append(x + w / 2)
            x += w
        self.header = VGroup(*[Text(c, font_size=font_size - 3, color=DIM).move_to(_P(cx, top - row_h / 2))
                               for c, cx in zip(columns, self.xs)])
        self.row_rects = VGroup()
        for i in range(rows):
            y = top - row_h * (i + 1.5)
            r = Rectangle(width=W, height=row_h).move_to(_P(0, y)).set_stroke(DIM, 1.2).set_fill(BG, 0.0)
            self.row_rects.add(r)
        self.frame = Rectangle(width=W, height=row_h * (rows + 1)).set_stroke(TEXT, 2.5).set_fill(CARD_FILL, 1)
        seps = []
        x = -W / 2
        for w in widths[:-1]:
            x += w
            seps.append(Line(_P(x, top), _P(x, -top)).set_stroke(DIM, 1.2))
        self.seps = VGroup(*seps)
        self.vals = [[VGroup().move_to(self.cell_center(i, j)) for j in range(len(columns))] for i in range(rows)]
        self.val_group = VGroup(*[v for row in self.vals for v in row])
        self.title = VGroup()
        if title:
            self.title = Text(title, font_size=title_size, color=TEXT, weight=BOLD)
            self.title.next_to(self.frame, UP, buff=0.1)
        self.add(self.frame, self.row_rects, self.seps, self.header, self.val_group, self.title)

    # ---- geometry
    def col_index(self, name):
        return self.cols.index(name) if isinstance(name, str) else name

    def cell_center(self, i, j):
        j = self.col_index(j)
        r = self.row_rects[i]
        return _P(r.get_left()[0] + sum(self.widths[:j]) + self.widths[j] / 2, r.get_center()[1])

    def row_left(self, i):
        return self.row_rects[i].get_left()

    def row_right(self, i):
        return self.row_rects[i].get_right()

    def entry_point(self):
        return self.frame.get_left()

    def exit_point(self):
        return self.frame.get_right()

    def column_cells(self, j):
        j = self.col_index(j)
        return VGroup(*[self.vals[i][j] for i in range(self.n)])

    def column_box(self, j):
        j = self.col_index(j)
        x0 = self.frame.get_left()[0] + sum(self.widths[:j])
        return Rectangle(width=self.widths[j], height=self.frame.height).move_to(
            _P(x0 + self.widths[j] / 2, self.frame.get_center()[1]))

    # ---- values
    def _text(self, s, i, j, color=TEXT):
        t = mono_text(str(s), self.fs, color)
        maxw = self.widths[j] - 0.08
        if t.width > maxw:
            t.scale_to_fit_width(maxw)
        return t.move_to(self.cell_center(i, j))

    def _swap(self, i, j, new):
        old = self.vals[i][j]
        self.val_group.remove(old)
        self.val_group.add(new)
        self.vals[i][j] = new
        return old

    def set_row_now(self, i, values, tint=None, colors=None):
        for j, v in enumerate(values):
            if v is None:
                continue
            col = (colors or {}).get(j, TEXT)
            self._swap(i, j, self._text(v, i, j, col))
        self.row_rects[i].set_fill(tint or BG, 0.28 if tint else 0.0)
        return self

    def set_row(self, i, values, tint=None, colors=None, run_time=0.5):
        anims = []
        for j, v in enumerate(values):
            if v is None:
                continue
            col = (colors or {}).get(j, TEXT)
            new = self._text(v, i, j, col)
            old = self._swap(i, j, new)
            if len(old.get_family()) > 1 or old.has_points():
                anims.append(FadeOut(old, scale=0.7))
            anims.append(FadeIn(new, scale=1.3))
        anims.append(_fill_to(self, self.row_rects[i], tint or BG, 0.28 if tint else 0.0))
        return AnimationGroup(*anims, run_time=run_time)

    def clear_row(self, i, run_time=0.4):
        anims = []
        for j in range(len(self.cols)):
            old = self._swap(i, j, VGroup().move_to(self.cell_center(i, j)))
            if len(old.get_family()) > 1 or old.has_points():
                anims.append(FadeOut(old))
        anims.append(_fill_to(self, self.row_rects[i], BG, 0.0))
        return AnimationGroup(*anims, run_time=run_time)

    def clear_rows(self, run_time=0.5):
        return AnimationGroup(*[self.clear_row(i) for i in range(self.n)], run_time=run_time)

    def row_text(self, i):
        return VGroup(*[v for v in self.vals[i] if len(v.get_family()) > 1 or v.has_points()])

    # ---- flashes
    def flash_row(self, i, color=TLB_HIT, run_time=0.5):
        return _flash_fill(self.row_rects[i], color, run_time=run_time, owner=self)

    def flash_all(self, color=TLB_MISS, run_time=0.5):
        return _flash_many(self, list(self.row_rects), [color] * self.n, [0.5] * self.n, run_time)

    def search(self, hit_row=None, run_time=0.8):
        """All rows flash at once (parallel search); the hit row (if any) ends green, else all red."""
        if hit_row is None:
            return self.flash_all(TLB_MISS, run_time)
        cols = [YELLOW_E if k != hit_row else TLB_HIT for k in range(self.n)]
        peaks = [0.35 if k != hit_row else 0.7 for k in range(self.n)]
        return _flash_many(self, list(self.row_rects), cols, peaks, run_time)

    def grey_rows(self, run_time=0.6):
        anims = [_fill_to(self, r, BG, 0.0) for r in self.row_rects]
        anims += [v.animate.set_opacity(0.3) for v in self.val_group if len(v.get_family()) > 1 or v.has_points()]
        return AnimationGroup(*anims, run_time=run_time)

    def flush(self, valid_col="valid", run_time=1.2):
        """Every valid bit -> 0 (top-to-bottom wipe) and the rows grey out."""
        j = self.col_index(valid_col)
        steps = []
        for i in range(self.n):
            new = self._text("0", i, j, DIM)
            old = self._swap(i, j, new)
            sub = [FadeIn(new, scale=1.3), _fill_to(self, self.row_rects[i], BG, 0.0)]
            if len(old.get_family()) > 1 or old.has_points():
                sub.insert(0, FadeOut(old, scale=0.7))
            for k, v in enumerate(self.vals[i]):
                if k != j and (len(v.get_family()) > 1 or v.has_points()):
                    sub.append(v.animate.set_opacity(0.3))
            steps.append(AnimationGroup(*sub))
        return AnimationGroup(*steps, lag_ratio=0.3, run_time=run_time)


class TLBBox(VGroup):
    """The MMU box (episode-15 look) with a ``TLBTable`` inside it; ``label`` "MMU" at the top-left."""

    def __init__(self, tlb, width=3.4, height=2.3, label="MMU", **kwargs):
        super().__init__(**kwargs)
        self.tlb = tlb
        self.box = RoundedRectangle(width=width, height=height, corner_radius=0.15).set_fill(CARD_FILL, 1).set_stroke(DIM, 2.5)
        self.label = Text(label, font_size=18, color=DIM, weight=BOLD)
        self.label.move_to(self.box.get_corner(UL) + _P(0.12, -0.1), aligned_edge=UL)
        tlb.move_to(self.box.get_center() + DOWN * 0.08)
        self.add(self.box, self.label, tlb)

    def entry_point(self):
        return _P(self.box.get_left()[0], self.tlb.frame.get_center()[1])

    def exit_point(self):
        return _P(self.box.get_right()[0], self.tlb.frame.get_center()[1])


# ---------------------------------------------------------------------------
# Hit/miss strip
# ---------------------------------------------------------------------------
class HitMissStrip(VGroup):
    """Letters are built up front (hidden) so the strip's family never changes while stamping."""

    def __init__(self, n=10, cell=0.32, gap=0.06, indices=True, index_size=14, label=None, label_size=18, **kwargs):
        super().__init__(**kwargs)
        self.n, self.cell = n, cell
        self.marks = VGroup(*[Square(cell).set_stroke(DIM, 1.5).set_fill(BG, 0) for _ in range(n)])
        self.marks.arrange(RIGHT, buff=gap)
        fs = int(cell * 48)
        self.hit_letters = VGroup(*[Text("H", font_size=fs, color=BG, weight=BOLD).move_to(m).set_opacity(0) for m in self.marks])
        self.miss_letters = VGroup(*[Text("M", font_size=fs, color=BG, weight=BOLD).move_to(m).set_opacity(0) for m in self.marks])
        self.letter_group = VGroup(self.hit_letters, self.miss_letters)
        self.indices = VGroup()
        if indices:
            self.indices = VGroup(*[Text(str(k), font_size=index_size, color=DIM).next_to(m, UP, buff=0.06)
                                    for k, m in enumerate(self.marks)])
        self.label = VGroup()
        if label:
            self.label = Text(label, font_size=label_size, color=DIM).next_to(self.marks, LEFT, buff=0.2)
        self.add(self.marks, self.indices, self.letter_group, self.label)
        self.state = [None] * n

    @property
    def letters(self):
        return [VGroup(self.hit_letters[i], self.miss_letters[i]) for i in range(self.n)]

    def stamp_now(self, i, hit):
        col = TLB_HIT if hit else TLB_MISS
        self.marks[i].set_fill(col, 0.9).set_stroke(outline_of(col), 1.5)
        self.hit_letters[i].set_opacity(1 if hit else 0)
        self.miss_letters[i].set_opacity(0 if hit else 1)
        self.state[i] = hit
        return self

    def stamp_all(self, pattern):
        for i, h in enumerate(pattern):
            self.stamp_now(i, h)
        return self

    def stamp(self, i, hit, run_time=0.35):
        col = TLB_HIT if hit else TLB_MISS
        mark, on, off = self.marks[i], (self.hit_letters if hit else self.miss_letters)[i], (self.miss_letters if hit else self.hit_letters)[i]
        c0, o0 = mark.get_fill_color(), mark.get_fill_opacity()
        on0, off0 = on.get_fill_opacity(), off.get_fill_opacity()
        self.state[i] = hit

        def f(m, a):
            mark.set_fill(interpolate_color(ManimColor(c0), ManimColor(col), a), o0 + (0.9 - o0) * a)
            mark.set_stroke(interpolate_color(ManimColor(DIM), ManimColor(outline_of(col)), a), 1.5)
            on.set_opacity(on0 + (1 - on0) * a)
            off.set_opacity(off0 * (1 - a))

        return UpdateFromAlphaFunc(self, f, run_time=run_time)

    def regroup(self, groups, gap=0.25, run_time=0.8):
        """Shift marks right so that consecutive groups (sizes) get an extra ``gap`` between them (left edge fixed)."""
        shifts, acc = [], 0.0
        for g in groups:
            shifts += [acc] * g
            acc += gap
        anims = []
        for i in range(self.n):
            d = RIGHT * shifts[i]
            parts = [self.marks[i], self.hit_letters[i], self.miss_letters[i]] + ([self.indices[i]] if len(self.indices) else [])
            anims += [p.animate.shift(d) for p in parts]
        return AnimationGroup(*anims, run_time=run_time)

    def pulse(self, hits=True, color=None, run_time=0.8):
        """Marks of one kind flash (fill there-and-back toward white)."""
        idx = [i for i, s in enumerate(self.state) if s is hits]
        return _flash_many(self, [self.marks[i] for i in idx], [color or WHITE] * len(idx), [1.0] * len(idx), run_time)


# ---------------------------------------------------------------------------
# Trip counter
# ---------------------------------------------------------------------------
class TripCounter(VGroup):
    def __init__(self, n=0, font_size=24, prefix="memory trips: ", **kwargs):
        super().__init__(**kwargs)
        self.fs, self.prefix, self.n = font_size, prefix, n
        self.text = Text(f"{prefix}{n}", font_size=font_size, color=TEXT)
        self.add(self.text)

    def set(self, n, run_time=0.3, color=TEXT):
        self.n = n
        new = Text(f"{self.prefix}{n}", font_size=self.fs, color=color)
        new.move_to(self.text, aligned_edge=LEFT)
        return Transform(self.text, new, run_time=run_time)


# ---------------------------------------------------------------------------
# MIPS R4000 TLB entry (Figure 19.4)
# ---------------------------------------------------------------------------
MIPS_FIELDS = {
    # name: (row, first bit cell, n cells, label)
    "VPN": (0, 0, 19, "VPN"), "G": (0, 19, 1, "G"), "u0": (0, 20, 4, ""), "ASID": (0, 24, 8, "ASID"),
    "u1": (1, 0, 2, ""), "PFN": (1, 2, 24, "PFN"), "C": (1, 26, 3, "C"), "D": (1, 29, 1, "D"),
    "V": (1, 30, 1, "V"), "u2": (1, 31, 1, ""),
}


class MipsEntry(VGroup):
    def __init__(self, cell_w=0.28, cell_h=0.42, row_gap=0.08, font_size=18, **kwargs):
        super().__init__(**kwargs)
        self.cw, self.ch = cell_w, cell_h
        self.rows = VGroup()
        for r in range(2):
            row = VGroup(*[Rectangle(width=cell_w, height=cell_h).set_stroke(DIM, 1).set_fill(BG, 0) for _ in range(32)])
            row.arrange(RIGHT, buff=0)
            self.rows.add(row)
        self.rows.arrange(DOWN, buff=row_gap)
        self.fields = {}
        self.field_labels = {}
        self.labels = VGroup()
        self.outlines = VGroup()
        for name, (r, a, n, lab) in MIPS_FIELDS.items():
            cells = VGroup(*self.rows[r][a:a + n])
            box = SurroundingRectangle(cells, buff=0).set_stroke(TEXT, 2)
            self.outlines.add(box)
            self.fields[name] = cells
            if name.startswith("u"):
                cells.set_fill(GREY_D, 0.8)
            if lab:
                t = Text(lab, font_size=font_size, color=TEXT)
                if t.width > max(cells.width, 0.5):
                    t.scale_to_fit_width(max(cells.width, 0.5))
                t.next_to(cells, UP if r == 0 else DOWN, buff=0.08)
                self.labels.add(t)
                self.field_labels[name] = t
        self.add(self.rows, self.outlines, self.labels)

    def field(self, name):
        return self.fields[name]

    def light(self, name, color, opacity=0.55, run_time=0.5):
        cells = list(self.fields[name])
        c0 = [(c.get_fill_color(), c.get_fill_opacity()) for c in cells]

        def upd(m, a):
            for c, (cc, oo) in zip(cells, c0):
                c.set_fill(interpolate_color(ManimColor(cc), ManimColor(color), a), oo + (opacity - oo) * a)

        return UpdateFromAlphaFunc(self, upd, run_time=run_time)


# ---------------------------------------------------------------------------
# icons
# ---------------------------------------------------------------------------
def exception_flag(color=TLB_MISS, height=0.6):
    pole = Line(_P(0, 0), _P(0, height)).set_stroke(TEXT, 3)
    flag = Polygon(_P(0, height), _P(height * 0.7, height * 0.78), _P(0, height * 0.56))
    flag.set_fill(color, 1).set_stroke(outline_of(color), 2)
    g = VGroup(pole, flag)
    return g
