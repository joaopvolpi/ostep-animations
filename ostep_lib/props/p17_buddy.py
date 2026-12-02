"""Buddy-allocator and size-class props (owner: episode 17, Free-Space Management).

* ``BuddyBar(width, label)``: a hatched free block of the buddy tree (Figure 17.8) with a centered label;
  ``used_overlay(frac, color)`` -> a coral fill over the left ``frac`` of the bar (not added).
* ``FsCacheRow(n, label)``: a segregated free list / object cache: ``n`` identical cells + a label above.
* ``fs_slab_strip(n)``: a slab (a strip of identical cells) handed from the general allocator to a cache.
"""
import numpy as np
from manim import *

from ..style import *
from .core import outline_of, CARD_FILL
from .p04_icons import hatch_rect

__all__ = ["BuddyBar", "FsCacheRow", "fs_slab_strip"]


class BuddyBar(VGroup):
    """``BuddyBar(width, label, height=0.5, font_size=20)``. Parts: ``hatch``, ``frame``, ``label``."""

    def __init__(self, width, label, height=0.5, font_size=20, **kwargs):
        super().__init__(**kwargs)
        self.w, self.h = width, height
        self.hatch = hatch_rect(width - 0.04, height - 0.04, color=DIM, spacing=0.14, stroke_width=1.0, fill=BG)
        self.hatch[1].set_stroke(opacity=0.4)
        self.frame = Rectangle(width=width, height=height).set_fill(opacity=0).set_stroke(MEM_COLOR, 3)
        self.label = Text(label, font_size=font_size, color=TEXT)
        if self.label.width > width - 0.12:
            self.label.scale_to_fit_width(width - 0.12)
        self.plate = BackgroundRectangle(self.label, color=BG, fill_opacity=0.85, buff=0.04)
        self.plate.set_z_index(2)
        self.label.set_z_index(3)
        self.add(self.hatch, self.frame, self.plate, self.label)

    def used_overlay(self, frac=1.0, color=None):
        color = color or PROCESS_COLORS[0]
        r = Rectangle(width=self.w * frac - 0.04, height=self.h - 0.04).set_fill(color, 0.85).set_stroke(width=0)
        r.move_to(self.frame.get_left() + RIGHT * (0.02 + r.width / 2))
        r.set_z_index(1)
        return r


class FsCacheRow(VGroup):
    """``FsCacheRow(n=5, label="32-byte objects", cell=0.38)``. Parts: ``cells``, ``label``.
    ``cell_center(i)``; ``fill_cell(i, color)`` -> (square, FadeIn) for an object placed in cell i."""

    def __init__(self, n=5, label="", cell=0.38, color=MEM_COLOR, font_size=18, **kwargs):
        super().__init__(**kwargs)
        self.cw = cell
        self.cells = VGroup(*[Square(cell).set_fill(BG, 1).set_stroke(color, 2.5) for _ in range(n)])
        self.cells.arrange(RIGHT, buff=0.06)
        self.label = Text(label, font_size=font_size, color=DIM).next_to(self.cells, UP, buff=0.12)
        self.add(self.cells, self.label)

    def cell_center(self, i):
        return self.cells[i].get_center()

    def object_in(self, i, color=None):
        color = color or PROCESS_COLORS[1]
        return Square(self.cw - 0.08).set_fill(color, 0.85).set_stroke(outline_of(color), 1.5).move_to(self.cell_center(i))

    def relabel(self, text, run_time=0.5):
        new = Text(text, font_size=int(self.label.font_size), color=DIM).next_to(self.cells, UP, buff=0.12)
        return Transform(self.label, new, run_time=run_time)


def fs_slab_strip(n=6, cell=0.3, color=None):
    color = color or PROCESS_COLORS[2]
    cells = VGroup(*[Square(cell).set_fill(color, 0.25).set_stroke(color, 2) for _ in range(n)]).arrange(RIGHT, buff=0.0)
    return cells
