"""Address-translation props (owner: episode 15; reused by 16+).

* ``AddressChip(text, kind)``: a small pill; coral-ish process color = virtual, blue = physical.
* ``MMU()``: the box with a bounds cell, a base cell, a comparator "<" and an adder "+".
  ``translate(chip, start, end, new_text, ok=True)`` moves a chip from ``start`` through the
  comparator and the adder to ``end``, turning it physical after the adder; ``ok=False`` bounces
  it off the comparator with a red flash.
* ``physical_64kb()``: Figure 15.2's 64KB physical memory in four 16KB slots.
* ``TranslationStage()``: AS16 (A), CPU + A, MMU, PHYS64 and the formula, at the episode-15 stage spots.
"""
import numpy as np
from manim import *

from ..style import *
from ..characters.base import mix
from .core import Memory, CPU, outline_of, mono_text, place_on, CARD_FILL
from .p04_icons import hatch_rect

__all__ = ["AddressChip", "MMU", "PhysMem64", "physical_64kb", "TranslationStage", "translation_formula"]

RED_FLASH = "#E5534B"
OK_FLASH = "#8BE07A"


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


class AddressChip(VGroup):
    """``AddressChip(text, kind="virtual"|"physical", color=None)``. ``retext(text, kind)`` -> animation."""

    def __init__(self, text, kind="virtual", color=None, font_size=20, **kwargs):
        super().__init__(**kwargs)
        self.fs = font_size
        self.vcolor = color or PROCESS_COLORS[0]
        self._build(text, kind)

    def _parts(self, text, kind):
        col = self.vcolor if kind == "virtual" else MEM_COLOR
        t = mono_text(text, self.fs, BG)
        pill = RoundedRectangle(width=max(0.9, t.width + 0.3), height=0.36, corner_radius=0.18)
        pill.set_fill(col, 1).set_stroke(outline_of(col), 2)
        t.move_to(pill)
        return VGroup(pill, t)

    def _build(self, text, kind):
        g = self._parts(text, kind)
        self.kind = kind
        self.add(*g.submobjects)

    def retext(self, text, kind="physical", run_time=0.3):
        tgt = self._parts(text, kind).move_to(self.get_center())
        self.kind = kind
        return Transform(self, VGroup(*tgt.submobjects), run_time=run_time)


class MMU(VGroup):
    """``MMU(width=2.9, height=1.5, base="", bounds="", show_bounds=True)``.

    Parts: ``box``, ``bounds_cell``/``bounds_name``/``bounds_val``, ``base_cell``/``base_name``/``base_val``,
    ``cmp`` (comparator "<"), ``add`` ("+"), ``wires``, ``label`` (empty until ``label_on``).
    Points: ``cmp_point()``, ``add_point()``, ``exit_point()`` (right edge, level with the circles)."""

    def __init__(self, width=2.9, height=1.8, base="", bounds="", show_bounds=True, **kwargs):
        super().__init__(**kwargs)
        self.w, self.h = width, height
        self.box = RoundedRectangle(width=width, height=height, corner_radius=0.15).set_fill(CARD_FILL, 1).set_stroke(DIM, 2.5)
        x_cmp, x_add = -width * 0.28, width * 0.2
        y_reg, y_op = height / 2 - 0.75, -height / 2 + 0.38
        self.bounds_cell, self.bounds_name, self.bounds_val = self._cell("bounds", bounds, _P(x_cmp, y_reg))
        self.base_cell, self.base_name, self.base_val = self._cell("base", base, _P(x_add, y_reg))
        self.cmp = self._op("<", _P(x_cmp, y_op))
        self.add_op = self._op("+", _P(x_add, y_op))
        self.wires = VGroup(
            Line(self.bounds_cell.get_bottom(), self.cmp.get_top()).set_stroke(DIM, 2),
            Line(self.base_cell.get_bottom(), self.add_op.get_top()).set_stroke(DIM, 2),
            Line(self.cmp.get_right(), self.add_op.get_left()).set_stroke(DIM, 2),
            Line(self.add_op.get_right(), _P(width / 2, y_op)).set_stroke(DIM, 2),
        )
        self.label = VGroup()
        self.bounds_parts = VGroup(self.bounds_cell, self.bounds_name, self.bounds_val, self.cmp, self.wires[0])
        self.add(self.box, self.wires, self.bounds_cell, self.bounds_name, self.bounds_val,
                 self.base_cell, self.base_name, self.base_val, self.cmp, self.add_op)
        if not show_bounds:
            self.bounds_parts.set_opacity(0)
            self.wires[2].set_opacity(0)

    def _cell(self, name, value, at):
        cell = Rectangle(width=1.05, height=0.36).set_fill(mix(KERNEL_COLOR, BG, 0.85), 1).set_stroke(KERNEL_COLOR, 2).move_to(at)
        nm = Text(name, font_size=15, color=DIM).next_to(cell, UP, buff=0.05)
        val = self._val(value, cell)
        return cell, nm, val

    def _val(self, value, cell):
        if not value:
            return VGroup().move_to(cell)
        return mono_text(value, 18, TEXT).move_to(cell)

    def _op(self, sym, at):
        c = Circle(radius=0.2).set_fill(BG, 1).set_stroke(CPU_COLOR, 3).move_to(at)
        t = Text(sym, font_size=26, color=CPU_COLOR, weight=BOLD).move_to(c)
        return VGroup(c, t)

    # ---- points
    def cmp_point(self):
        return self.cmp.get_center()

    def add_point(self):
        return self.add_op.get_center()

    def exit_point(self):
        return _P(self.box.get_right()[0], self.add_op.get_y())

    # ---- animations
    def _set(self, which, value, run_time):
        cell = self.base_cell if which == "base" else self.bounds_cell
        old = self.base_val if which == "base" else self.bounds_val
        new = self._val(value, cell)
        idx = self.submobjects.index(old)
        self.submobjects[idx] = new
        if which == "base":
            self.base_val = new
        else:
            self.bounds_val = new
            self.bounds_parts.submobjects[2] = new
        anims = [FadeIn(new, scale=1.3)]
        if old.has_points() or len(old.submobjects):
            anims.insert(0, FadeOut(old, scale=0.7))
        return AnimationGroup(*anims, run_time=run_time)

    def set_base(self, value, run_time=0.4):
        return self._set("base", value, run_time)

    def set_bounds(self, value, run_time=0.4):
        return self._set("bounds", value, run_time)

    def show_bounds_parts(self, run_time=0.8):
        parts = [m for m in (*self.bounds_parts, self.wires[2])]
        return AnimationGroup(*[m.animate.set_opacity(1) for m in parts], run_time=run_time)

    def label_on(self, run_time=0.6):
        self.label = Text("MMU", font_size=20, color=TEXT, weight=BOLD)
        self.label.move_to(self.box.get_corner(UL) + _P(0.14, -0.1), aligned_edge=UL)
        self.add(self.label)
        return Write(self.label, run_time=run_time)

    def flash(self, which="cmp", color=OK_FLASH, run_time=0.4):
        op = self.cmp if which == "cmp" else self.add_op
        return Indicate(op, color=color, scale_factor=1.25, run_time=run_time)

    def translate(self, chip, start, end, new_text, ok=True, run_time=2.0, kind="physical"):
        """Animation: ``chip`` goes start -> comparator -> adder -> exit -> end (retexted after the adder).
        With ``ok=False`` it bounces off the comparator (red flash) and fades. The chip is placed at
        ``start`` first; it must not be on screen yet (the animation fades it in)."""
        chip.move_to(start)
        cp, ap, ep = self.cmp_point() + LEFT * 0.35, self.add_point(), self.exit_point()
        t = run_time
        steps = [FadeIn(chip, scale=0.6, run_time=0.15 * t),
                 chip.animate(run_time=0.25 * t).move_to(cp)]
        if not ok:
            back = (np.array(start) + cp) / 2
            steps += [AnimationGroup(self.flash("cmp", RED_FLASH, run_time=0.2 * t), chip.animate(run_time=0.2 * t).move_to(back)),
                      FadeOut(chip, run_time=0.15 * t)]
            return Succession(*steps)
        steps += [AnimationGroup(self.flash("cmp", OK_FLASH, run_time=0.12 * t), chip.animate(run_time=0.12 * t).move_to(ap)),
                  AnimationGroup(self.flash("add", CPU_COLOR, run_time=0.12 * t), chip.retext(new_text, kind, run_time=0.12 * t)),
                  chip.animate(run_time=0.12 * t).move_to(ep),
                  chip.animate(run_time=0.2 * t).move_to(end)]
        return Succession(*steps)


class PhysMem64(VGroup):
    """Figure 15.2: ``PhysMem64(slots=("OS", None, "A", None), width=1.3, height=3.4)``.

    ``slot(i)`` (rect), ``slot_y(i, frac)`` (y at a fraction 0 = top .. 1 = bottom of slot i),
    ``fill_slot(i, name, color)`` / ``clear_slot(i)`` (animations; free slots are hatched).
    Parts: ``cells``, ``hatches`` (one per slot), ``texts``, ``addresses``."""

    def __init__(self, slots=("OS", None, "A", None), colors=None, width=1.3, height=3.4, addresses=True, font_size=18, **kwargs):
        super().__init__(**kwargs)
        self.colors = {"OS": KERNEL_COLOR, "A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2]}
        if colors:
            self.colors.update(colors)
        self.fs = font_size
        n = len(slots)
        h = height / n
        self.cells, self.hatches, self.texts = VGroup(), VGroup(), VGroup()
        for i in range(n):
            y = height / 2 - h * (i + 0.5)
            c = Rectangle(width=width, height=h).move_to(_P(0, y)).set_stroke(MEM_COLOR, 3).set_fill(BG, 0)
            hz = hatch_rect(width - 0.04, h - 0.04, color=DIM, spacing=0.16, stroke_width=1.2, fill=BG).move_to(c)
            hz[1].set_stroke(opacity=0.45)
            self.cells.add(c)
            self.hatches.add(hz)
            self.texts.add(VGroup().move_to(c))
        self.add(self.hatches, self.cells, self.texts)
        self.names = [None] * n
        for i, s in enumerate(slots):
            if s:
                self._fill_now(i, s)
        self.addresses = VGroup()
        if addresses:
            for i in range(n + 1):
                t = Text(f"{16 * i}KB", font=MONO_FONT, font_size=14, color=DIM)
                y = height / 2 - h * i
                t.move_to(_P(-width / 2 - 0.1 - t.width / 2, y))
                if i == 0:
                    t.shift(DOWN * 0.1)
                elif i == n:
                    t.shift(UP * 0.1)
                self.addresses.add(t)
            self.add(self.addresses)

    def _text(self, name, cell):
        col = WHITE if name == "OS" else BG
        return Text(name, font_size=self.fs + 2, color=col, weight=BOLD).move_to(cell)

    def _fill_now(self, i, name, color=None):
        col = color or self.colors.get(name, MEM_COLOR)
        self.cells[i].set_fill(col, 0.85)
        self.hatches[i].set_opacity(0)
        t = self._text(name, self.cells[i])
        self.texts.submobjects[i] = t
        self.names[i] = name

    def slot(self, i):
        return self.cells[i]

    def slot_y(self, i, frac=0.5):
        c = self.cells[i]
        return c.get_top()[1] - c.height * frac

    def fill_slot(self, i, name, color=None, run_time=0.5):
        col = color or self.colors.get(name, MEM_COLOR)
        old = self.texts[i]
        t = self._text(name, self.cells[i])
        self.texts.submobjects[i] = t
        self.names[i] = name
        anims = [self.cells[i].animate.set_fill(col, 0.85), self.hatches[i].animate.set_opacity(0), FadeIn(t)]
        if old.has_points() or len(old.submobjects):
            anims.append(FadeOut(old))
        return AnimationGroup(*anims, run_time=run_time)

    def clear_slot(self, i, run_time=0.5):
        old = self.texts[i]
        empty = VGroup().move_to(self.cells[i])
        self.texts.submobjects[i] = empty
        self.names[i] = None
        anims = [self.cells[i].animate.set_fill(BG, 0), self.hatches[i][0].animate.set_fill(opacity=1)]
        anims.append(self.hatches[i][1].animate.set_stroke(opacity=0.45))
        if old.has_points() or len(old.submobjects):
            anims.append(FadeOut(old))
        return AnimationGroup(*anims, run_time=run_time)


def physical_64kb(slots=("OS", None, "A", None), **kwargs):
    return PhysMem64(slots=slots, **kwargs)


def translation_formula(font_size=26):
    parts = [("physical", MEM_COLOR), ("=", TEXT), ("virtual", PROCESS_COLORS[0]), ("+", TEXT), ("base", KERNEL_COLOR)]
    return VGroup(*[Text(t, font_size=font_size, color=c) for t, c in parts]).arrange(RIGHT, buff=0.18)


class TranslationStage(VGroup):
    """Episode 15's stage: ``as_col`` (AS16, owner A), ``cpu`` + ``proc`` (A on it), ``mmu``, ``phys``, ``formula``.
    Positions: AS16 (-5.0, 0.45) scale 0.75; CPU (-1.8, 1.5); MMU (0.9, 0.95); PHYS64 (4.7, 0.5); formula (0.9, -0.65)."""

    def __init__(self, base="32 KB", bounds="16 KB", show_bounds=True, label=False, phys_slots=("OS", None, "A", None), **kwargs):
        super().__init__(**kwargs)
        from .p13_addrspace import address_space_16kb
        from ..characters.process import Process
        self.as_col = address_space_16kb(owner_color=PROCESS_COLORS[0]).scale(0.75).move_to(_P(-5.0, 0.45))
        self.cpu = CPU(size=0.9).move_to(_P(-1.8, 1.5))
        self.proc = Process("running", color=PROCESS_COLORS[0], label=None).scale(0.4)
        place_on(self.proc, self.cpu.slot_point())
        self.mmu = MMU(base=base, bounds=bounds, show_bounds=show_bounds).move_to(_P(0.9, 0.95))
        if label:
            self.mmu.label = Text("MMU", font_size=20, color=TEXT, weight=BOLD).move_to(self.mmu.box.get_corner(UL) + _P(0.14, -0.1), aligned_edge=UL)
            self.mmu.add(self.mmu.label)
        self.phys = physical_64kb(slots=phys_slots).move_to(_P(4.7, 0.5))
        self.formula = translation_formula().move_to(_P(0.9, -0.65))
        self.add(self.as_col, self.cpu, self.proc, self.mmu, self.phys)

    def chip_start(self):
        return self.cpu.get_right() + _P(0.3, -0.35)

    def phys_point(self, slot, frac):
        return _P(self.phys.cells[slot].get_center()[0], self.phys.slot_y(slot, frac))
