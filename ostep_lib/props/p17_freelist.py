"""Free-list props (owner: episode 17, Free-Space Management).

* ``FsListNode``: a round free-list node with one or two mono lines ("addr 0" / "len 10", or "30").
* ``FsFreeList``: ``head -> node -> node -> NULL``, laid out on one row; ``layout_for`` builds the same
  list with other entries (for relayout animations via ``relayout``).
* ``fs_tie``: thin dashed line from a node to the heap cells it describes.
* ``FsStrip30``: the book's 30-byte heap (a p14 ``HeapRow`` of 30 byte-cells) with byte ticks.
* ``fs_scan_ring``: the policy ring that visits nodes.

Built on ``p14_heap.HeapRow`` (imported, not copied).
"""
import numpy as np
from manim import *

from ..style import *
from .core import mono_text, CARD_FILL, outline_of
from .p14_heap import HeapRow, heap_block

__all__ = ["FsListNode", "FsFreeList", "fs_tie", "FsStrip30", "fs_scan_ring"]


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


class FsListNode(VGroup):
    """``FsListNode(top, bottom=None, radius=0.48, font_size=16, color=MEM_COLOR)``.
    Parts: ``disc``, ``label`` (VGroup of 1-2 mono lines). ``retext(top, bottom)`` -> animation."""

    def __init__(self, top, bottom=None, radius=0.48, font_size=16, color=MEM_COLOR, **kwargs):
        super().__init__(**kwargs)
        self.r, self.fs, self.color = radius, font_size, color
        self.disc = Circle(radius=radius).set_fill(CARD_FILL, 1).set_stroke(color, 3)
        self.label = self._label(top, bottom)
        self.add(self.disc, self.label)

    def _label(self, top, bottom):
        lines = [mono_text(str(top), self.fs, TEXT)]
        if bottom is not None:
            lines.append(mono_text(str(bottom), self.fs, TEXT))
        g = VGroup(*lines).arrange(DOWN, buff=0.06)
        if g.width > self.r * 1.7:
            g.scale_to_fit_width(self.r * 1.7)
        return g.move_to(self.disc.get_center())

    def retext(self, top, bottom=None, run_time=0.5):
        new = self._label(top, bottom)
        return Transform(self.label, new, run_time=run_time)

    def set_text_now(self, top, bottom=None):
        new = self._label(top, bottom)
        self.label.become(new)
        return self


def _arrow(a, b, color=DIM):
    return Arrow(a, b, buff=0.06, stroke_width=3, tip_length=0.14, max_tip_length_to_length_ratio=0.4).set_color(color)


class FsFreeList(VGroup):
    """``FsFreeList(entries, center=(0, -0.7), spacing=2.1, radius=0.48, font_size=16, head="head")``.

    ``entries``: tuples ("addr 0", "len 10") or single values ("10"). Parts: ``head`` (label), ``nodes``,
    ``arrows`` (head->n0, n0->n1, ..., last->NULL), ``null``. ``node(i)``, ``node_x(i)``,
    ``layout_for(entries)`` -> a new list at the same center, ``relayout(new, mapping)`` -> animation
    (mapping: {old index: new index}; unmapped nodes fade)."""

    def __init__(self, entries, center=(0, -0.7, 0), spacing=2.1, radius=0.48, font_size=16, head="head",
                 null="NULL", label_size=20, **kwargs):
        super().__init__(**kwargs)
        self.entries = list(entries)
        self.center_pt = np.array(center, dtype=float)
        self.spacing, self.r, self.fs, self.ls = spacing, radius, font_size, label_size
        self.head_text, self.null_text = head, null
        n = len(self.entries)
        cx, cy = self.center_pt[0], self.center_pt[1]
        xs = [cx + (i - (n - 1) / 2) * spacing for i in range(n)]
        self.nodes = VGroup()
        for e, x in zip(self.entries, xs):
            top, bottom = (e if isinstance(e, (tuple, list)) else (e, None))
            self.nodes.add(FsListNode(top, bottom, radius, font_size).move_to(_P(x, cy)))
        left = (xs[0] if n else cx) - spacing * 0.95
        right = (xs[-1] if n else cx) + spacing * 0.95
        self.head = mono_text(head, label_size, TEXT).move_to(_P(left, cy))
        self.null = mono_text(null, label_size, DIM).move_to(_P(right, cy))
        self.arrows = VGroup()
        items = [self.head, *self.nodes, self.null]
        for a, b in zip(items, items[1:]):
            self.arrows.add(_arrow(a.get_right() + RIGHT * 0.04, b.get_left() + LEFT * 0.04))
        self.add(self.arrows, self.head, self.nodes, self.null)

    def node(self, i):
        return self.nodes[i]

    def node_x(self, i):
        return self.nodes[i].get_x()

    def layout_for(self, entries, spacing=None):
        return FsFreeList(entries, self.center_pt, spacing or self.spacing, self.r, self.fs, self.head_text,
                          self.null_text, self.ls)

    def relayout(self, new, mapping=None, run_time=0.9):
        """Animation from this list to ``new`` (another FsFreeList). The scene should then
        ``remove`` this list and keep ``new`` (ReplacementTransform does that for mapped parts)."""
        if mapping is None:
            mapping = {i: i for i in range(min(len(self.nodes), len(new.nodes)))}
        anims = [ReplacementTransform(self.head, new.head), ReplacementTransform(self.null, new.null),
                 FadeOut(self.arrows), FadeIn(new.arrows)]
        used = set()
        for i, node in enumerate(self.nodes):
            j = mapping.get(i)
            if j is None:
                anims.append(FadeOut(node))
            else:
                used.add(j)
                anims.append(ReplacementTransform(node, new.nodes[j]))
        for j, node in enumerate(new.nodes):
            if j not in used:
                anims.append(FadeIn(node, shift=DOWN * 0.3))
        return AnimationGroup(*anims, run_time=run_time)

    def flash(self, i, color, run_time=0.5):
        # a ring drawn around the node: animating the disc itself would lift it above its own label
        return Circumscribe(self.nodes[i], shape=Circle, color=color, buff=0.05, fade_out=True, run_time=run_time)

    def scan_dot(self, upto=None, run_time=1.5, color=CPU_COLOR):
        """A dot travels from ``head`` along the arrows to node ``upto`` (default: to NULL).
        Returns ``(dot, animation)``; the dot fades at the end."""
        items = [self.head, *self.nodes, self.null]
        stop = len(items) - 1 if upto is None else upto + 1
        pts = [m.get_center() for m in items[:stop + 1]]
        path = VMobject().set_points_as_corners(pts)
        dot = Dot(radius=0.08, color=color).move_to(pts[0])
        return dot, Succession(FadeIn(dot, run_time=0.1), MoveAlongPath(dot, path, run_time=run_time, rate_func=linear),
                               FadeOut(dot, run_time=0.15))


def fs_tie(node, point, color=DIM):
    """Thin dashed line from a node's top to ``point`` (e.g. the bottom-center of a hole)."""
    a = node.get_top() + UP * 0.04
    b = np.array(point, dtype=float) + DOWN * 0.04
    return DashedLine(a, b, dash_length=0.08).set_stroke(color, 1.6, opacity=0.8)


class FsStrip30(VGroup):
    """The book's 30-byte heap: ``HeapRow(n=30, cell=0.28)`` with cell 0 at (x0, y), ticks every ``tick_every``
    bytes under it. Parts: ``row``, ``ticks``. ``hole_bottom(a, b)`` (bottom-center of cells a..b-1),
    ``span_center(a, b)``, ``used_block(start, k, color)`` (a p14 ``HeapBlock``, not added)."""

    def __init__(self, n=30, cell=0.28, x0=-4.06, y=1.0, tick_every=10, tick_size=18, **kwargs):
        super().__init__(**kwargs)
        self.row = HeapRow(n=n, cell=cell, label=None).place(x0, y)
        self.ticks = VGroup()
        for b in range(0, n + 1, tick_every):
            t = Text(str(b), font_size=tick_size, color=DIM)
            t.move_to(_P(self.row.boundary_x(b), y - cell / 2 - 0.2))
            self.ticks.add(t)
        self.add(self.row, self.ticks)

    def span_center(self, a, b):
        return (self.row.cell_center(a) + self.row.cell_center(b - 1)) / 2

    def hole_bottom(self, a, b):
        return self.span_center(a, b) + DOWN * self.row.cw / 2

    def label_point(self, a, b, dy=0.42):
        return self.span_center(a, b) + UP * dy

    def used_block(self, start, k, color):
        return heap_block(self.row, start, k, color)


def fs_scan_ring(radius=0.56, color=CPU_COLOR):
    return Circle(radius=radius).set_stroke(color, 5).set_fill(opacity=0)
