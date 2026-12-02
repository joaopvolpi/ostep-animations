"""Chunk-column props (owner: episode 17, Free-Space Management): Figures 17.1-17.7.

* ``FsHeaderSlab(fields)``: the grey header in front of a chunk, one mono field per row
  ("size: 100", "magic: 1234567" / "next: 0"); ``retext(i, text)``.
* ``fs_body(width, height, used=True)``: an allocated (coral, "· · ·") or free (hatched) body.
* ``FsChunkColumn(x, top, bottom, width)``: the heap column frame with a hatched (free) background.
* ``fs_ptr(label, y, tip_x)``: a pointer label + arrow coming from the left (``head``, ``ptr``, ``sptr``).
* ``fs_elbow(y_from, y_to, lane_x, edge_x)``: a ``next`` link drawn as an elbow arrow right of the column.
"""
import numpy as np
from manim import *

from ..style import *
from .core import mono_text, CARD_FILL, outline_of
from .p04_icons import hatch_rect

__all__ = ["FsHeaderSlab", "fs_body", "FsChunkColumn", "fs_ptr", "fs_elbow"]


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


class FsHeaderSlab(VGroup):
    """``FsHeaderSlab(fields, width=2.2, field_h=0.3, font_size=16)``; top-left at the origin until moved.
    Parts: ``boxes``, ``texts``. ``retext(i, text)`` -> animation; ``glow(i)`` -> Indicate of the field."""

    def __init__(self, fields, width=2.2, field_h=0.3, font_size=16, stroke=DIM, **kwargs):
        super().__init__(**kwargs)
        self.w, self.fh, self.fs = width, field_h, font_size
        self.boxes, self.texts = VGroup(), VGroup()
        for i, f in enumerate(fields):
            b = Rectangle(width=width, height=field_h).set_fill(CARD_FILL, 1).set_stroke(stroke, 2)
            b.move_to(_P(0, -field_h * (i + 0.5)))
            self.boxes.add(b)
            self.texts.add(self._text(f, b))
        self.add(self.boxes, self.texts)

    def _text(self, s, box):
        t = mono_text(s, self.fs, TEXT)
        if t.width > self.w - 0.2:
            t.scale_to_fit_width(self.w - 0.2)
        return t.move_to(box.get_left() + RIGHT * (0.12 + t.width / 2))

    def retext(self, i, s, run_time=0.5):
        return Transform(self.texts[i], self._text(s, self.boxes[i]), run_time=run_time)

    def glow(self, i, color=CPU_COLOR):
        return Indicate(self.texts[i], color=color, scale_factor=1.15)


def fs_body(width=2.2, height=0.45, used=True, color=None, dots=True, font_size=18):
    """A chunk's body. ``used=True``: translucent coral fill (``color``) with "· · ·"; else hatched free."""
    color = color or PROCESS_COLORS[0]
    if used:
        r = Rectangle(width=width, height=height).set_fill(color, 0.45).set_stroke(outline_of(color), 2)
        g = VGroup(r)
    else:
        h = hatch_rect(width - 0.04, height - 0.04, color=DIM, spacing=0.14, stroke_width=1.0, fill=BG)
        h[1].set_stroke(opacity=0.45)
        r = Rectangle(width=width, height=height).set_fill(opacity=0).set_stroke(MEM_COLOR, 2)
        g = VGroup(h, r)
    if dots and height >= 0.3:
        d = Text("· · ·", font_size=font_size, color=TEXT if used else DIM).move_to(r)
        g.add(d)
    g.rect = r
    return g


class FsChunkColumn(VGroup):
    """``FsChunkColumn(x=-0.6, top=2.3, bottom=-2.0, width=2.2)``: hatched free background + frame.
    ``y_at(offset)`` = top - offset."""

    def __init__(self, x=-0.6, top=2.3, bottom=-2.0, width=2.2, **kwargs):
        super().__init__(**kwargs)
        self.x, self.top_y, self.bottom_y, self.w = x, top, bottom, width
        h = top - bottom
        self.hatch = hatch_rect(width - 0.04, h - 0.04, color=DIM, spacing=0.16, stroke_width=1.0, fill=BG)
        self.hatch[1].set_stroke(opacity=0.4)
        self.hatch.move_to(_P(x, (top + bottom) / 2))
        self.frame = Rectangle(width=width, height=h).set_fill(opacity=0).set_stroke(MEM_COLOR, 3)
        self.frame.move_to(_P(x, (top + bottom) / 2))
        self.add(self.hatch, self.frame)

    def y_at(self, offset):
        return self.top_y - offset

    def left_x(self):
        return self.x - self.w / 2

    def right_x(self):
        return self.x + self.w / 2

    def place_top(self, mob, offset):
        """Put ``mob``'s top edge at ``top - offset``, centered on the column."""
        mob.move_to(_P(self.x, self.top_y - offset - mob.height / 2))
        return mob


def fs_ptr(label, y, tip_x, label_x=None, color=TEXT, font_size=20):
    """``label`` (mono) on the left and an arrow to (tip_x, y). ``label_x`` = label center x."""
    t = mono_text(label, font_size, color)
    lx = label_x if label_x is not None else tip_x - 0.75 - t.width / 2
    t.move_to(_P(lx, y))
    a = Arrow(t.get_right() + RIGHT * 0.05, _P(tip_x, y), buff=0.02, stroke_width=3, tip_length=0.14,
              max_tip_length_to_length_ratio=0.5).set_color(color)
    g = VGroup(t, a)
    g.text, g.arrow = t, a
    return g


def fs_elbow(y_from, y_to, lane_x, edge_x, color=DIM, stroke_width=3):
    """Elbow arrow: from (edge_x, y_from) right to the lane, along it to y_to, back left to the edge."""
    p0, p1, p2, p3 = _P(edge_x + 0.05, y_from), _P(lane_x, y_from), _P(lane_x, y_to), _P(edge_x + 0.04, y_to)
    seg = VMobject().set_points_as_corners([p0, p1, p2]).set_stroke(color, stroke_width)
    last = Arrow(p2, p3, buff=0, stroke_width=stroke_width, tip_length=0.13,
                 max_tip_length_to_length_ratio=0.6).set_color(color)
    return VGroup(seg, last)
