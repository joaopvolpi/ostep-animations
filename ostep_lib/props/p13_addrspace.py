"""Memory-arc address-space columns (owner: episode 13; reused by 12, 14, 15 and later VM episodes).

* ``address_space_16kb(...)`` -> ``AddressSpace``: the canonical 16KB address space of Figure 13.3
  ("AS16"): regions code / heap / (free, weight 6) / stack, addresses 0KB, 1KB, 2KB, 15KB, 16KB
  (the last one under the column). Not to scale: a zigzag break mark sits on the hatched free
  region. ``grow_heap(k)`` / ``grow_stack(k)`` animate the heap down / the stack up by ``k`` scene
  units (free shrinks), ``region_arrows()`` builds the two growth arrows, ``set_owner(color)``
  animates the process-color frame.
* ``physical_512kb(...)`` / ``memory_copy_fly(...)``: built in episode 13 (see below when present).
"""
import numpy as np
from manim import *

from ..style import *
from ..characters.base import mix
from .core import Memory, make_translucent
from .p04_icons import hatch_rect

__all__ = ["AddressSpace", "address_space_16kb", "AS16_REGIONS", "AS16_ADDRESSES",
           "PhysicalMemory", "physical_512kb", "PHYS512_REGIONS", "memory_copy_fly"]

AS16_REGIONS = ["code", "heap", ("free", 6), "stack"]
AS16_ADDRESSES = ["0KB", "1KB", "2KB", "15KB", "16KB"]
_HEAP_FILL = interpolate_color(ManimColor(MEM_COLOR), ManimColor("#FFFFFF"), 0.35)
_STACK_FILL = interpolate_color(ManimColor(MEM_COLOR), ManimColor("#000000"), 0.35)


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


class AddressSpace(Memory):
    """The AS16 column. Build it with ``address_space_16kb``.

    Extra parts: ``hatch`` (free-region hatching), ``brk`` (the not-to-scale break mark),
    ``frame`` (owner outline, invisible when no owner), ``end_address`` (the "16KB" under the column).
    """

    def __init__(self, owner_color=None, title=None, width=1.6, height=4.4, addresses=True,
                 font_size=20, break_mark=True, **kwargs):
        addr = list(AS16_ADDRESSES[:4]) if addresses else False
        super().__init__(regions=AS16_REGIONS, width=width, height=height, addresses=addr,
                         title=title, font_size=font_size, **kwargs)
        code, heap, free, stack = self.cells
        self.addresses.shift(LEFT * 0.1)          # clear the owner frame
        code.set_fill(mix(MEM_COLOR, BG, 0.55), 1)
        heap.set_fill(mix(_HEAP_FILL, BG, 0.6), 1)
        stack.set_fill(mix(_STACK_FILL, BG, 0.45), 1)
        free.set_fill(BG, 1)
        self.hatch = hatch_rect(width - 0.04, free.height - 0.04, color=DIM, spacing=0.16,
                                stroke_width=1.2, fill=BG).move_to(free)
        self.hatch[1].set_stroke(opacity=0.45)
        # the free label sits on a small BG plate so the hatching never crosses it
        ft = self.texts[2]
        self.free_plate = RoundedRectangle(width=ft.width + 0.16, height=ft.height + 0.12, corner_radius=0.05)
        self.free_plate.set_fill(BG, 1).set_stroke(width=0).move_to(ft)
        self.brk = VGroup()
        if break_mark:
            y = free.get_center()[1] - free.height * 0.28
            x0, x1 = free.get_left()[0] - 0.08, free.get_right()[0] + 0.08
            n = 6
            xs = np.linspace(x0, x1, 2 * n + 1)
            for dy in (0.05, -0.05):
                pts = [_P(x, y + dy + (0.07 if i % 2 else -0.07)) for i, x in enumerate(xs)]
                self.brk.add(VMobject().set_points_as_corners(pts).set_stroke(TEXT, 2))
            gap = Polygon(*([_P(x, y + 0.05 + (0.07 if i % 2 else -0.07)) for i, x in enumerate(xs)] +
                            [_P(x, y - 0.05 + (0.07 if i % 2 else -0.07)) for i, x in reversed(list(enumerate(xs)))]))
            gap.set_fill(BG, 1).set_stroke(width=0)
            self.brk.add_to_back(gap)
        # z-order: cells, hatch, plate, break, texts, addresses
        self.remove(self.texts)
        self.add(self.hatch, self.brk, self.free_plate, self.texts)
        self.end_address = VGroup()
        if addresses:
            self.end_address = Text(AS16_ADDRESSES[4], font=MONO_FONT, font_size=max(12, font_size - 4), color=DIM)
            self.end_address.next_to(stack.get_corner(DL), LEFT, buff=0.2).align_to(stack, DOWN).shift(UP * 0.04)
            self.addresses.add(self.end_address)
        self.frame = SurroundingRectangle(self.cells, buff=0.06, corner_radius=0.06)
        self.frame.set_stroke(owner_color or MEM_COLOR, 5, opacity=1.0 if owner_color else 0.0).set_fill(opacity=0)
        self.add(self.frame)
        self.owner_color = owner_color

    # -- regions ------------------------------------------------------------------
    @property
    def code(self):
        return self.cells[0]

    @property
    def heap(self):
        return self.cells[1]

    @property
    def free(self):
        return self.cells[2]

    @property
    def stack(self):
        return self.cells[3]

    def _resize(self, idx, new_h, anchor):
        r = self.cells[idx]
        edge = r.get_top() if anchor is UP else r.get_bottom()
        return r.animate.stretch_to_fit_height(new_h).move_to(edge, anchor)

    def grow_heap(self, k, run_time=1.0):
        """Animation: the heap grows down by ``k`` (scene units); free shrinks from the top."""
        return self._grow(1, k, UP, run_time)

    def grow_stack(self, k, run_time=1.0):
        """Animation: the stack grows up by ``k`` (scene units); free shrinks from the bottom."""
        return self._grow(3, k, DOWN, run_time)

    def _grow(self, idx, k, anchor, run_time):
        r, free = self.cells[idx], self.free
        nh, fh = r.height + k, free.height - k
        r_top, r_bot = r.get_top(), r.get_bottom()
        if anchor is UP:          # heap: top fixed, grows down
            new_r_center = r_top + DOWN * nh / 2
            new_f_center = free.get_bottom() + UP * fh / 2
        else:                     # stack: bottom fixed, grows up
            new_r_center = r_bot + UP * nh / 2
            new_f_center = free.get_top() + DOWN * fh / 2
        hatch_h = max(0.05, fh - 0.04)
        anims = [
            r.animate.stretch_to_fit_height(nh).move_to(new_r_center),
            free.animate.stretch_to_fit_height(fh).move_to(new_f_center),
            self.hatch.animate.stretch_to_fit_height(hatch_h).move_to(new_f_center),
        ]
        if len(self.brk):
            by = new_f_center[1] - fh * 0.28
            anims.append(self.brk.animate.move_to(_P(self.brk.get_center()[0], by)))
        # labels last, so each ends up drawn above the plates/cells it sits on
        anims += [self.free_plate.animate.move_to(new_f_center),
                  self.texts[idx].animate.move_to(new_r_center),
                  self.texts[2].animate.move_to(new_f_center)]
        return AnimationGroup(*anims, run_time=run_time)

    def region_arrows(self, color=TEXT, length=0.45):
        """The two growth arrows (heap grows down, stack grows up), inside the free region,
        right of center."""
        x = self.free.get_center()[0] + self.free.width * 0.25
        h0 = _P(x, self.heap.get_bottom()[1] - 0.08)
        s0 = _P(x, self.stack.get_top()[1] + 0.08)
        a = Arrow(h0, h0 + DOWN * length, buff=0, stroke_width=4, tip_length=0.15, max_tip_length_to_length_ratio=0.4)
        b = Arrow(s0, s0 + UP * length, buff=0, stroke_width=4, tip_length=0.15, max_tip_length_to_length_ratio=0.4)
        return VGroup(a, b).set_color(color)

    def set_owner(self, color, run_time=0.6):
        """Animation: show the owner's process-color frame (``None`` hides it)."""
        self.owner_color = color
        if color is None:
            return self.frame.animate(run_time=run_time).set_stroke(opacity=0)
        return self.frame.animate(run_time=run_time).set_stroke(color, 5, opacity=1)


def address_space_16kb(owner_color=None, title=None, scale=1.0, width=1.6, height=4.4, addresses=True,
                       translucent=False, **kwargs):
    """The canonical AS16 column (Figure 13.3, not to scale). ``translucent=True`` gives the
    "virtual / pretend" look (``make_translucent``)."""
    m = AddressSpace(owner_color=owner_color, title=title, width=width, height=height,
                     addresses=addresses, **kwargs)
    if scale != 1.0:
        m.scale(scale)
    if translucent:
        make_translucent(m, fill_opacity=0.5, stroke_opacity=0.7)
        for t in m.texts:
            t.set_opacity(0.85)
    return m


# ---------------------------------------------------------------------------
# PHYS512: Figure 13.2
# ---------------------------------------------------------------------------
PHYS512_REGIONS = [("OS", 1), ("free", 1), ("C", 1), ("B", 1), ("free", 1), ("A", 1), ("free", 2)]
_PHYS512_ADDR = ["0KB", "64KB", "128KB", "192KB", "256KB", "320KB", "384KB", "448KB", "512KB"]


class PhysicalMemory(Memory):
    """Figure 13.2's 512KB physical memory. Build it with ``physical_512kb``.

    Slices: OS (``KERNEL_COLOR``), C / B / A (``PROCESS_COLORS[2/1/0]``), hatched free slices.
    ``slice_of(name)`` -> the slice rect ("OS", "A", "B", "C"); ``address(label)`` -> the address
    Text ("320KB"); ``fill_slice(name)`` -> animation that fills a slice with its color and shows its
    label; ``hatches`` (one per free slice). ``filled=False`` builds the slices empty (labels hidden,
    hatching hidden) for a step-by-step reveal.
    """

    COLORS = {"OS": KERNEL_COLOR, "A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2]}

    def __init__(self, width=2.0, height=4.4, addresses=True, filled=True, font_size=20, **kwargs):
        addr = _PHYS512_ADDR[:8] if addresses else False
        super().__init__(regions=PHYS512_REGIONS, width=width, height=height, addresses=addr,
                         font_size=font_size, **kwargs)
        self.hatches = VGroup()
        for i, n in enumerate(self.names):
            if n == "free":
                c = self.cells[i]
                h = hatch_rect(width - 0.04, c.height - 0.04, color=DIM, spacing=0.16, stroke_width=1.2, fill=BG).move_to(c)
                h[1].set_stroke(opacity=0.45)
                self.hatches.add(h)
                self.texts[i].set_opacity(0)
        self.remove(self.texts)
        self.add(self.hatches, self.texts)
        self.end_address = VGroup()
        if addresses:
            last = self.cells[-1]
            self.end_address = Text(_PHYS512_ADDR[8], font=MONO_FONT, font_size=max(12, font_size - 4), color=DIM)
            self.end_address.next_to(last.get_corner(DL), LEFT, buff=0.1).align_to(last, DOWN).shift(UP * 0.04)
            mid = Text(_PHYS512_ADDR[7], font=MONO_FONT, font_size=max(12, font_size - 4), color=DIM)
            mid.next_to(last.get_left(), LEFT, buff=0.1)
            self.mid_address = mid
            self.addresses.add(mid, self.end_address)
        for n, col in self.COLORS.items():
            i = self.names.index(n)
            self.texts[i].set_color(WHITE if n == "OS" else BG)
            if filled:
                self.cells[i].set_fill(col, 0.85 if n != "OS" else 0.9)
            else:
                self.texts[i].set_opacity(0)
        if not filled:
            self.hatches.set_opacity(0)

    def slice_of(self, name):
        return self.cells[self.names.index(name)]

    def address(self, label):
        if label == "512KB":
            return self.end_address
        if label == "448KB":
            return self.mid_address
        return self.addresses[_PHYS512_ADDR.index(label)]

    def fill_slice(self, name, run_time=0.5):
        i = self.names.index(name)
        return AnimationGroup(self.cells[i].animate.set_fill(self.COLORS[name], 0.85 if name != "OS" else 0.9),
                              self.texts[i].animate.set_opacity(1), run_time=run_time)

    def show_free(self, run_time=0.5):
        return self.hatches.animate(run_time=run_time).set_opacity(1).set_stroke(opacity=0.45)


def physical_512kb(width=2.0, height=4.4, addresses=True, filled=True, scale=1.0, **kwargs):
    """Figure 13.2's physical memory (OS / free / C / B / free / A / free, 0KB to 512KB)."""
    m = PhysicalMemory(width=width, height=height, addresses=addresses, filled=filled, **kwargs)
    if scale != 1.0:
        m.scale(scale)
    return m


def memory_copy_fly(source, target_rect, run_time=1.5, arc=-0.8, opacity=0.45):
    """A translucent copy of ``source`` (an address-space column) lifts, arcs and shrinks onto
    ``target_rect`` (e.g. ``phys.slice_of("A")``). Returns ``(copy, animation)``; the copy is not
    added to the scene (the animation introduces it)."""
    cp = source.copy()
    for m in cp.family_members_with_points():
        m.set_fill(opacity=m.get_fill_opacity() * opacity).set_stroke(opacity=m.get_stroke_opacity() * 0.8)
    tgt = source.copy()
    tgt.stretch_to_fit_height(target_rect.height).stretch_to_fit_width(target_rect.width).move_to(target_rect)
    for m in tgt.family_members_with_points():
        m.set_fill(opacity=m.get_fill_opacity() * opacity).set_stroke(opacity=m.get_stroke_opacity() * 0.8)
    anim = Succession(FadeIn(cp, run_time=run_time * 0.2),
                      Transform(cp, tgt, path_arc=arc, run_time=run_time * 0.8))
    return cp, anim
