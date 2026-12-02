"""Memory-trace plot (owner: episode 18; Figure 18.7). Episode 19 may reuse it for TLB hit/miss traces.

``MemoryTracePlot(strips=(("page table", 1024, 1224), ("array", 7232, 7332), ("code", 4096, 4196)),
                  x_range=(-4.4, 4.2), top=2.3, strip_h=0.95, gap=0.4, n_accesses=50, colors=None)``
    Stacked horizontal strips (top to bottom), each with a name on the left and its physical-address range
    on the right (low at the bottom, high at the top); a shared x axis "memory access" under the last strip.
    Parts: ``frames`` (strip rects), ``names``, ``ranges``, ``axis``, ``axis_label``, ``ticks`` (dict name -> VGroup).
    ``x_of(k)``: x of access k (0-based). ``y_of(strip, value)``: y of a physical address in a strip.
    ``tick(strip, k, value, color=None, label=None)`` -> animation (a small bar appears; kept in ``ticks``).
    ``book_iteration(i)`` -> list of (strip, value) for the book's array loop, iteration i (10 accesses).
    ``run_iteration(i, run_time=0.8, start_k=None)`` -> LaggedStart of the 10 ticks of iteration i.
    ``ticks_in(strip, ks=None)``: the tick mobjects of a strip (optionally only accesses ``ks``).
"""
import numpy as np
from manim import *

from ..style import *
from .core import mono_text

__all__ = ["MemoryTracePlot"]

_DEF_COLORS = {"page table": "#BDBDBD", "array": PROCESS_COLORS[0], "code": CPU_COLOR}


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


class MemoryTracePlot(VGroup):
    def __init__(self, strips=(("page table", 1024, 1224), ("array", 7232, 7332), ("code", 4096, 4196)),
                 x_range=(-4.4, 4.2), top=2.3, strip_h=0.95, gap=0.4, n_accesses=50, colors=None, **kwargs):
        super().__init__(**kwargs)
        self.x0, self.x1 = x_range
        self.n = n_accesses
        self.colors = dict(_DEF_COLORS)
        if colors:
            self.colors.update(colors)
        self.specs = {}
        self.frames, self.names, self.ranges = VGroup(), VGroup(), VGroup()
        self.ticks = {}
        self.k_of = {}
        y = top
        for name, lo, hi in strips:
            r = Rectangle(width=self.x1 - self.x0, height=strip_h).move_to(_P((self.x0 + self.x1) / 2, y - strip_h / 2))
            r.set_fill("#202020", 1).set_stroke(DIM, 1.5)
            self.frames.add(r)
            nm = Text(name, font_size=16, color=self.colors.get(name, TEXT))
            nm.move_to(_P(self.x0 - 0.12 - nm.width / 2, y - strip_h / 2))
            self.names.add(nm)
            lo_t = mono_text(str(lo), 13, DIM)
            hi_t = mono_text(str(hi), 13, DIM)
            lo_t.move_to(_P(self.x1 + 0.1 + lo_t.width / 2, y - strip_h + 0.1))
            hi_t.move_to(_P(self.x1 + 0.1 + hi_t.width / 2, y - 0.1))
            self.ranges.add(VGroup(lo_t, hi_t))
            self.specs[name] = (lo, hi, y - strip_h, y)
            self.ticks[name] = VGroup()
            self.k_of[name] = []
            y -= strip_h + gap
        bottom = y + gap
        self.axis = Line(_P(self.x0, bottom - 0.08), _P(self.x1, bottom - 0.08)).set_stroke(DIM, 1.5)
        self.axis_label = Text("memory access", font_size=14, color=DIM).next_to(self.axis, DOWN, buff=0.08)
        self.add(self.frames, self.names, self.ranges, self.axis, self.axis_label, *self.ticks.values())

    def x_of(self, k):
        return self.x0 + (self.x1 - self.x0) * (k + 0.5) / self.n

    def y_of(self, strip, value):
        lo, hi, yb, yt = self.specs[strip]
        frac = (value - lo) / max(hi - lo, 1e-9)
        frac = min(max(frac, 0.0), 1.0)
        return yb + 0.08 + (yt - yb - 0.16) * frac

    def tick(self, strip, k, value, color=None, label=None, run_time=0.25):
        col = color or self.colors.get(strip, TEXT)
        w = max(0.06, (self.x1 - self.x0) / self.n * 0.55)
        bar = Rectangle(width=w, height=0.12).set_fill(col, 1).set_stroke(width=0).move_to(_P(self.x_of(k), self.y_of(strip, value)))
        self.ticks[strip].add(bar)
        self.k_of[strip].append(k)
        anims = [FadeIn(bar, scale=1.6)]
        if label:
            t = Text(label, font_size=12, color=DIM).rotate(PI / 2).next_to(bar, UP, buff=0.05)
            self.ticks[strip].add(t)
            self.k_of[strip].append(-1)
            anims.append(FadeIn(t))
        return AnimationGroup(*anims, run_time=run_time)

    @staticmethod
    def book_iteration(i):
        """The 10 accesses of iteration i of the book's loop (Figure 18.7): PT[1], mov, PT[39], array, PT[1],
        inc, PT[1], cmp, PT[1], jne. Values are physical addresses (page table at 1024, 4-byte PTEs)."""
        pt1, pt39 = 1024 + 4 * 1, 1024 + 4 * 39
        arr = 7232 + 4 * i
        return [("page table", pt1), ("code", 4096), ("page table", pt39), ("array", arr), ("page table", pt1),
                ("code", 4100), ("page table", pt1), ("code", 4104), ("page table", pt1), ("code", 4108)]

    def run_iteration(self, i, run_time=0.8, start_k=None):
        k0 = 10 * i if start_k is None else start_k
        anims = [self.tick(s, k0 + j, v, run_time=0.2) for j, (s, v) in enumerate(self.book_iteration(i))]
        return LaggedStart(*anims, lag_ratio=0.6, run_time=run_time)

    def ticks_in(self, strip, ks=None):
        bars = [m for m, k in zip(self.ticks[strip], self.k_of[strip]) if k >= 0 and (ks is None or k in ks)]
        return VGroup(*bars)
