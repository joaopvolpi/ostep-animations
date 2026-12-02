"""Paging props (owner: episode 18; reused by 19 TLBs and 20 smaller tables).

API (keep stable: only add, never rename or remove)
--------------------------------------------------
``PagedAddressSpace(n_pages=4, page_bytes=16, color=coral, width=1.6, page_h=0.7, addresses=True,
                    page_labels=True, regions=None, numbers=False, label_fmt="page {i}", font_size=18)``
    A column of equal pages, page 0 at the top (Figure 18.1). ``addresses`` = byte addresses on the left
    at every boundary; ``numbers`` = page numbers on the left instead. ``regions={0: "code", 6: "stack"}``
    writes a region name inside those pages (page labels elsewhere are omitted when regions is given).
    Parts: ``cells``, ``hatches``, ``dividers``, ``outline``, ``labels`` (one container per page),
    ``addresses``/``numbers_col``.  Points: ``page(i)``, ``page_center(i)``, ``byte_point(i, off)``.
    Builders: ``page_tile(i, text=None)`` (a filled copy of page i to fly somewhere; not added).
    Animations: ``mark_invalid(i)``, ``mark_valid(i)``, ``highlight_page(i, color)``.

``PagedPhysMem(n_frames=8, frame_bytes=16, width=1.9, frame_h=0.42, reserved={0: "OS"}, addresses=True,
               frame_labels=True, font_size=16)``
    Physical memory as numbered page frames (Figure 18.2). Free frames are hatched; reserved frames are
    ``KERNEL_COLOR``. Parts: ``cells``, ``hatches``, ``texts`` (one container per frame), ``addresses``,
    ``frame_labels``. Points: ``frame(i)``, ``frame_center(i)``, ``byte_point(i, off)``.
    Instant: ``place_now(i, text, color)``, ``clear_now(i)``.
    Animations: ``place(tile, i, text=None, color=None)`` (tile flies in, is removed, the frame fills),
    ``fill_frame(i, text, color)``, ``clear_frame(i)``, ``store_table(i, mob, text="page table")``
    (any mobject shrinks into frame i and is removed; the frame becomes an OS frame with ``text``),
    ``highlight_frame(i | [i, ...], color)`` (a stroke flash).  Query: ``free_frames()``, ``owner(i)``.

``PageTable(rows, columns=("VPN", "PFN"), color=coral, row_h=0.45, col_widths=None, title=None, font_size=18)``
    A linear page table. ``rows`` = list of tuples aligned with ``columns`` (e.g. ``(1, 7)`` or
    ``(1, 7, 1, "rw-")``); a PFN of ``None`` is an invalid row ("-", greyed). Known columns:
    VPN, PFN, valid, prot, P, D, A, R/W, U/S (any other name works too).
    Parts: ``header`` (band + names), ``cells[r][c]`` (rects), ``texts[r][c]`` (containers), ``row_bgs[r]``,
    ``title_mob``. Points: ``row_center(r)``, ``cell(r, col)``, ``row_left(r)``.
    Query: ``row_index(vpn)``, ``pfn_cell(vpn)`` (the PFN text), ``text_at(r, col)``.
    Animations: ``highlight_row(r, color)``, ``unhighlight_row(r)``, ``set_cell(r, col, text, color)``,
    ``set_bit(r, col, value, flash=YELLOW)``, ``flash_cell(r, col, color)``, ``invalidate(r)``, ``lookup(vpn)`` (index arrow slides to the
    row, the row glows, the PFN pulses; the arrow stays in ``index_arrow``), ``clear_lookup()``,
    ``add_columns(names, values=None, widths=None)`` (the table widens to the right).
    ``lookup`` / ``clear_lookup`` keep the arrow inside the table group, so moving or fading the table
    takes it along.

``BitChip(bits="010101", split=2, labels=("VPN", "offset"), kind="virtual"|"physical", color=None,
          cell=0.45, label_side=UP, bit_names=None, show_braces=True, font_size=22)``
    An address as bit cells with two braces (Figures 18.3/18.5 style). ``bit_names="Va"`` writes
    Va5..Va0 in the cells instead of digits. Parts: ``cells``, ``texts`` (containers), ``vpn_cells``,
    ``offset_cells``, ``vpn_brace``/``vpn_label``, ``off_brace``/``off_label``.
    ``part("vpn"|"offset")`` -> cells + texts (+ brace + label) of that part.
    Instant: ``hide_part(which)``, ``show_part(which)``.  Animations: ``set_bits(bits)``,
    ``reveal_part(which)``, ``brace_anims(which="both")`` (grows braces built with show_braces=False),
    ``tint_vpn(color)``, ``drop_offset_to(other)`` (copies of the offset bits fall into ``other``'s offset
    cells, which must be on screen and hidden with ``hide_part("offset")``), ``pulse(which)``.
    ``value()`` -> int.

``FreeFrameList(frames, title="free list", chip=0.42)``: chips in a row under a small title.
    Animations: ``lift(frames)``, ``take_frame(n)`` (chip leaves, the rest re-pack), ``take(frames)``.

``X86PTE(width=10.6, height=0.9)``: Figure 18.5's 32-bit x86 PTE bar.
    ``field(name)`` (PFN, avail, G, PAT, D, A, PCD, PWT, U/S, R/W, P) -> rect; ``glow(names, color)``,
    ``unglow(names)``, ``show_value(name, v)`` (a small value under the cell; kept in ``values``).

``VPN_COLOR`` / ``OFFSET_TINT`` / ``PFN_COLOR``: the tints used for VPN, offset and PFN bits.

Note for users: highlights and restyles go through the owning prop (``UpdateFromAlphaFunc`` on the prop),
never ``Indicate`` / ``.animate`` on a background cell, so labels stay drawn on top while they play.
Do the same in scenes: prefer ``highlight_*`` / ``flash_cell`` / ``pulse`` over ``Indicate(cell)``.
The trace plot lives in ``p18_trace.py`` (``MemoryTracePlot``).
"""
import numpy as np
from manim import *

from ..style import *
from ..characters.base import mix
from .core import mono_text, outline_of, CARD_FILL

__all__ = ["PagedAddressSpace", "PagedPhysMem", "PageTable", "BitChip", "FreeFrameList", "X86PTE",
           "VPN_COLOR", "PFN_COLOR", "OFFSET_TINT", "INVALID_GREY"]

CORAL = PROCESS_COLORS[0]
VPN_COLOR = CORAL
PFN_COLOR = MEM_COLOR
OFFSET_TINT = "#9A9A9A"
INVALID_GREY = "#5A5A5A"
RED_FLASH = "#E5534B"
GLOW = YELLOW


def _P(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def _hatch(width, height, spacing=0.14):
    """A BG rect with faint diagonal lines. ``_set_hatch(h, level)`` fades it (0..1)."""
    rect = Rectangle(width=width, height=height).set_fill(BG, 1).set_stroke(width=0)
    lines = VGroup()
    hw, hh = width / 2, height / 2
    c = -(width + height)
    while c <= width + height:
        pts = []
        for x in (-hw, hw):
            y = x - c
            if -hh - 1e-9 <= y <= hh + 1e-9:
                pts.append(_P(x, y))
        for y in (-hh, hh):
            x = y + c
            if -hw - 1e-9 <= x <= hw + 1e-9:
                pts.append(_P(x, y))
        uniq = []
        for p in pts:
            if all(np.linalg.norm(p - q) > 1e-6 for q in uniq):
                uniq.append(p)
        if len(uniq) == 2:
            lines.add(Line(uniq[0], uniq[1]).set_stroke(DIM, 1.2, opacity=0.45))
        c += spacing
    g = VGroup(rect, lines)
    g.level = 1.0
    return g


def _set_hatch(h, level):
    h.level = level
    h[0].set_fill(BG, level)
    for ln in h[1]:
        ln.set_stroke(opacity=0.45 * level)


def _swap(container, new):
    """Replace the content of a container VGroup instantly."""
    container.remove(*container.submobjects)
    container.add(new)


def _content(container):
    return container.submobjects[0] if container.submobjects else None


def _ease(a, lo, hi):
    if a <= lo:
        return 0.0
    if a >= hi:
        return 1.0
    return smooth((a - lo) / (hi - lo))


def _fly_shrink(mob, target_rect, run_time=1.2, fade_from=0.7, margin=0.9):
    """mob (top level, added if needed) shrinks onto target_rect and fades out at the end; removed after."""
    start = mob.copy()
    s0 = start.get_center()
    sc = min(target_rect.width * margin / max(start.width, 1e-6), target_rect.height * margin / max(start.height, 1e-6), 1.0)

    def f(m, a):
        k = _ease(a, 0.0, fade_from)
        new = start.copy().scale(1 + (sc - 1) * k).move_to(s0 + (target_rect.get_center() - s0) * k)
        fade = _ease(a, fade_from, 1.0)
        if fade > 0:
            new.set_opacity(1 - fade)
        m.become(new)

    return UpdateFromAlphaFunc(mob, f, run_time=run_time, remover=True)


def _flash(owner, rects, color=GLOW, run_time=0.8, extra=3.0, fill=None):
    """A stroke flash (there and back) on ``rects`` animated through ``owner`` (the prop on screen), so the
    rects keep their drawing order (an ``Indicate`` would lift them above their labels)."""
    if not isinstance(rects, (list, tuple)):
        rects = [rects]
    st = [(r.get_stroke_color(), r.get_stroke_width(), r.get_stroke_opacity(), r.get_fill_color(), r.get_fill_opacity())
          for r in rects]

    def f(m, a):
        k = there_and_back(a)
        for r, (c0, w0, o0, fc, fo) in zip(rects, st):
            r.set_stroke(interpolate_color(ManimColor(c0), ManimColor(color), k), w0 + extra * k, max(o0, k))
            if fill is not None:
                r.set_fill(interpolate_color(ManimColor(fc), ManimColor(fill), 0.5 * k), fo)

    return UpdateFromAlphaFunc(owner, f, run_time=run_time)


def _restyle(owner, rects, fill=None, fill_opacity=None, stroke=None, width=None, stroke_opacity=None, run_time=0.5):
    """Animate fill / stroke of ``rects`` through ``owner`` (keeps drawing order; ``.animate`` or
    ``Indicate`` on a background rect would be drawn over its label while it moves)."""
    if not isinstance(rects, (list, tuple)):
        rects = [rects]
    st = [(r.get_fill_color(), r.get_fill_opacity(), r.get_stroke_color(), r.get_stroke_width(), r.get_stroke_opacity())
          for r in rects]

    def f(m, a):
        k = smooth(a)
        for r, (fc, fo, sc, sw, so) in zip(rects, st):
            r.set_fill(interpolate_color(ManimColor(fc), ManimColor(fill), k) if fill is not None else fc,
                       fo + ((fill_opacity if fill_opacity is not None else fo) - fo) * k)
            r.set_stroke(interpolate_color(ManimColor(sc), ManimColor(stroke), k) if stroke is not None else sc,
                         sw + ((width if width is not None else sw) - sw) * k,
                         so + ((stroke_opacity if stroke_opacity is not None else so) - so) * k)

    return UpdateFromAlphaFunc(owner, f, run_time=run_time)


# --------------------------------------------------------------------------- address space
class PagedAddressSpace(VGroup):
    def __init__(self, n_pages=4, page_bytes=16, color=None, width=1.6, page_h=0.7, addresses=True,
                 page_labels=True, regions=None, numbers=False, label_fmt="page {i}", font_size=18, **kwargs):
        super().__init__(**kwargs)
        self.n, self.page_bytes, self.color = n_pages, page_bytes, color or CORAL
        self.w, self.ph, self.fs = width, page_h, font_size
        H = n_pages * page_h
        self.cells, self.hatches, self.labels = VGroup(), VGroup(), VGroup()
        for i in range(n_pages):
            y = H / 2 - page_h * (i + 0.5)
            c = Rectangle(width=width, height=page_h).move_to(_P(0, y))
            c.set_fill(mix(self.color, BG, 0.78), 1).set_stroke(width=0)
            h = _hatch(width - 0.03, page_h - 0.03).move_to(c)
            _set_hatch(h, 0)
            self.cells.add(c)
            self.hatches.add(h)
            txt = None
            if regions is not None:
                if i in regions:
                    txt = regions[i]
            elif page_labels:
                txt = label_fmt.format(i=i)
            cont = VGroup()
            if txt:
                cont.add(Text(txt, font_size=font_size, color=TEXT).move_to(c))
            else:
                cont.move_to(c)
            self.labels.add(cont)
        self.dividers = VGroup(*[Line(_P(-width / 2, H / 2 - page_h * i), _P(width / 2, H / 2 - page_h * i)).set_stroke(self.color, 2)
                                 for i in range(1, n_pages)])
        self.outline = Rectangle(width=width, height=H).set_stroke(self.color, 3).set_fill(opacity=0)
        self.add(self.cells, self.hatches, self.dividers, self.outline, self.labels)
        self.addresses = VGroup()
        self.numbers_col = VGroup()
        if addresses and not numbers:
            for i in range(n_pages + 1):
                t = mono_text(str(page_bytes * i), 16, DIM)
                y = H / 2 - page_h * i
                t.move_to(_P(-width / 2 - 0.12 - t.width / 2, y))
                self.addresses.add(t)
            self.add(self.addresses)
        if numbers:
            for i in range(n_pages):
                t = mono_text(str(i), 15, DIM)
                t.move_to(_P(-width / 2 - 0.12 - t.width / 2, H / 2 - page_h * (i + 0.5)))
                self.numbers_col.add(t)
            self.add(self.numbers_col)

    # points
    def page(self, i):
        return self.cells[i]

    def page_center(self, i):
        return self.cells[i].get_center()

    def byte_point(self, i, off):
        c = self.cells[i]
        return _P(c.get_center()[0], c.get_top()[1] - c.height * (off + 0.5) / self.page_bytes)

    # builders
    def page_tile(self, i, text=None):
        c = self.cells[i]
        r = Rectangle(width=c.width, height=c.height).set_fill(self.color, 0.9).set_stroke(outline_of(self.color), 2)
        t = Text(text if text is not None else f"page {i}", font_size=self.fs, color=BG, weight=BOLD)
        if t.width > r.width * 0.9:
            t.scale_to_fit_width(r.width * 0.9)
        return VGroup(r, t.move_to(r)).move_to(c)

    # animations
    def mark_invalid(self, i, run_time=0.6):
        h, c, lab = self.hatches[i], self.cells[i], self.labels[i]

        def f(m, a):
            _set_hatch(h, a)
            c.set_fill(opacity=1 - a)
            lab.set_opacity(1 - 0.6 * a)

        return UpdateFromAlphaFunc(self, f, run_time=run_time)

    def mark_valid(self, i, run_time=0.6):
        h, c, lab = self.hatches[i], self.cells[i], self.labels[i]

        def f(m, a):
            _set_hatch(h, 1 - a)
            c.set_fill(opacity=a)
            lab.set_opacity(0.4 + 0.6 * a)

        return UpdateFromAlphaFunc(self, f, run_time=run_time)

    def highlight_page(self, i, color=GLOW, run_time=0.8):
        return _flash(self, self.cells[i], color, run_time, fill=color)


# --------------------------------------------------------------------------- physical memory
class PagedPhysMem(VGroup):
    def __init__(self, n_frames=8, frame_bytes=16, width=1.9, frame_h=0.42, reserved=None, addresses=True,
                 frame_labels=True, font_size=16, **kwargs):
        super().__init__(**kwargs)
        reserved = {0: "OS"} if reserved is None else reserved
        self.n, self.frame_bytes, self.w, self.fh, self.fs = n_frames, frame_bytes, width, frame_h, font_size
        H = n_frames * frame_h
        self.cells, self.hatches, self.texts = VGroup(), VGroup(), VGroup()
        self.owners = [None] * n_frames
        for i in range(n_frames):
            y = H / 2 - frame_h * (i + 0.5)
            c = Rectangle(width=width, height=frame_h).move_to(_P(0, y)).set_stroke(MEM_COLOR, 2.5).set_fill(BG, 0)
            h = _hatch(width - 0.04, frame_h - 0.04).move_to(c)
            self.cells.add(c)
            self.hatches.add(h)
            self.texts.add(VGroup().move_to(c))
        self.add(self.hatches, self.cells, self.texts)
        for i, name in reserved.items():
            self.place_now(i, name, KERNEL_COLOR)
        self.addresses = VGroup()
        if addresses:
            for i in range(n_frames + 1):
                t = mono_text(str(frame_bytes * i), 14, DIM)
                t.move_to(_P(-width / 2 - 0.1 - t.width / 2, H / 2 - frame_h * i))
                self.addresses.add(t)
            self.add(self.addresses)
        self.frame_labels = VGroup()
        if frame_labels:
            for i in range(n_frames):
                t = Text(f"frame {i}", font_size=15, color=DIM)
                t.move_to(_P(width / 2 + 0.12 + t.width / 2, H / 2 - frame_h * (i + 0.5)))
                self.frame_labels.add(t)
            self.add(self.frame_labels)

    # helpers
    def _text(self, text, color):
        col = WHITE if ManimColor(color).to_hex().upper() == ManimColor(KERNEL_COLOR).to_hex().upper() else BG
        fs = self.fs if len(str(text)) < 14 else self.fs - 3
        font = MONO_FONT if any(ch.isdigit() for ch in str(text)) and ":" in str(text) else FONT
        t = Text(str(text), font=font, font_size=fs, color=col, weight=BOLD)
        if t.width > self.w * 0.92:
            t.scale_to_fit_width(self.w * 0.92)
        if t.height > self.fh * 0.8:
            t.scale_to_fit_height(self.fh * 0.8)
        return t

    # points / queries
    def frame(self, i):
        return self.cells[i]

    def frame_center(self, i):
        return self.cells[i].get_center()

    def byte_point(self, i, off):
        c = self.cells[i]
        x = c.get_left()[0] + c.width * (off + 0.5) / self.frame_bytes
        return _P(x, c.get_center()[1])

    def free_frames(self):
        return [i for i, o in enumerate(self.owners) if o is None]

    def owner(self, i):
        return self.owners[i]

    # instant
    def place_now(self, i, text, color=None):
        color = color or CORAL
        self.cells[i].set_fill(color, 0.85)
        _set_hatch(self.hatches[i], 0)
        _swap(self.texts[i], self._text(text, color).move_to(self.cells[i]))
        self.owners[i] = text
        return self

    def clear_now(self, i):
        self.cells[i].set_fill(BG, 0)
        _set_hatch(self.hatches[i], 1)
        _swap(self.texts[i], VGroup().move_to(self.cells[i]))
        self.owners[i] = None
        return self

    # animations
    def _fill_anim(self, i, text, color, lo=0.0, hi=1.0, run_time=0.6):
        cell, h, cont = self.cells[i], self.hatches[i], self.texts[i]
        old = _content(cont)
        new = self._text(text, color).move_to(cell) if text else VGroup().move_to(cell)
        old_fill = cell.get_fill_opacity()
        old_col = cell.get_fill_color()
        h0 = getattr(h, "level", 1.0)
        state = {"swapped": False}
        self.owners[i] = text

        def f(m, a):
            k = _ease(a, lo, hi)
            if not state["swapped"]:
                cont.add(new)
                state["swapped"] = True
            cell.set_fill(interpolate_color(ManimColor(old_col), ManimColor(color), k), old_fill + (0.85 - old_fill) * k)
            _set_hatch(h, h0 * (1 - k))
            new.set_opacity(k)
            if old is not None:
                old.set_opacity(1 - k)
            if a >= 1 and old is not None and old in cont.submobjects:
                cont.remove(old)

        return UpdateFromAlphaFunc(self, f, run_time=run_time)

    def fill_frame(self, i, text, color=None, run_time=0.6):
        return self._fill_anim(i, text, color or CORAL, run_time=run_time)

    def clear_frame(self, i, run_time=0.6):
        cell, h, cont = self.cells[i], self.hatches[i], self.texts[i]
        old = _content(cont)
        f0 = cell.get_fill_opacity()
        self.owners[i] = None

        def f(m, a):
            k = smooth(a)
            cell.set_fill(opacity=f0 * (1 - k))
            _set_hatch(h, k)
            if old is not None:
                old.set_opacity(1 - k)
                if a >= 1 and old in cont.submobjects:
                    cont.remove(old)

        return UpdateFromAlphaFunc(self, f, run_time=run_time)

    def place(self, tile, i, text=None, color=None, run_time=1.2):
        """``tile`` (e.g. ``PagedAddressSpace.page_tile``) flies into frame ``i`` and is removed; the frame
        fills with ``color`` and ``text`` (default: the tile's own text)."""
        if text is None:
            txt = [m for m in tile.family_members_with_points() if isinstance(m, Text)]
            text = txt[0].text if txt else ""
        color = color or (tile[0].get_fill_color() if len(tile.submobjects) else CORAL)
        return AnimationGroup(_fly_shrink(tile, self.cells[i], run_time=run_time, fade_from=0.72, margin=1.0),
                              self._fill_anim(i, text, color, lo=0.6, hi=1.0, run_time=run_time))

    def store_table(self, i, mob, text="page table", run_time=1.2):
        return AnimationGroup(_fly_shrink(mob, self.cells[i], run_time=run_time, fade_from=0.7),
                              self._fill_anim(i, text, KERNEL_COLOR, lo=0.6, hi=1.0, run_time=run_time))

    def highlight_frame(self, i, color=GLOW, run_time=0.8):
        """``i``: a frame number or a list of them."""
        idx = list(i) if isinstance(i, (list, tuple, range)) else [i]
        return _flash(self, [self.cells[k] for k in idx], color, run_time)


# --------------------------------------------------------------------------- free list
class FreeFrameList(VGroup):
    def __init__(self, frames=(1, 2, 3, 4, 5, 6, 7), title="free list", chip=0.42, gap=0.08, **kwargs):
        super().__init__(**kwargs)
        self.chip, self.gap = chip, gap
        self.title = Text(title, font_size=18, color=DIM)
        self.chips = VGroup(*[self._chip(n) for n in frames])
        self.frames = list(frames)
        self.chips.arrange(RIGHT, buff=gap)
        self.title.next_to(self.chips, UP, buff=0.12)
        self.add(self.title, self.chips)
        self.base_dy = self.chips.get_center()[1] - self.title.get_center()[1]

    def _chip(self, n):
        sq = RoundedRectangle(width=self.chip, height=self.chip, corner_radius=0.06).set_fill(CARD_FILL, 1).set_stroke(MEM_COLOR, 2)
        t = mono_text(str(n), 18, TEXT).move_to(sq)
        g = VGroup(sq, t)
        g.frame_no = n
        return g

    def chip_of(self, n):
        return self.chips[self.frames.index(n)]

    def lift(self, frames, run_time=0.5):
        return AnimationGroup(_restyle(self, [self.chip_of(n)[0] for n in frames], stroke=GLOW, width=3, run_time=run_time),
                              *[self.chip_of(n)[1].animate.set_color(GLOW) for n in frames], run_time=run_time)

    def take_frame(self, n, run_time=0.5):
        return self.take([n], run_time)

    def take(self, frames, run_time=0.6):
        gone = [self.chip_of(n) for n in frames]
        y = self.title.get_center()[1] + self.base_dy
        left = self.chips.get_left()[0]
        for n, g in zip(frames, gone):
            self.chips.remove(g)
            self.frames.remove(n)
        anims = [FadeOut(g, shift=UP * 0.3) for g in gone]
        x = left + self.chip / 2
        for g in self.chips:
            anims.append(g.animate.move_to(_P(x, y)))
            x += self.chip + self.gap
        return AnimationGroup(*anims, run_time=run_time)


# --------------------------------------------------------------------------- page table
_COL_W = {"VPN": 0.8, "PFN": 0.9, "valid": 0.8, "prot": 0.85, "P": 0.5, "D": 0.5, "A": 0.5, "R/W": 0.6, "U/S": 0.6}


class PageTable(VGroup):
    """See the module docstring. Rows are 0-based in the order given (row r, not VPN r);
    ``row_index(vpn)`` converts."""

    def __init__(self, rows, columns=("VPN", "PFN"), color=None, row_h=0.45, col_widths=None, title=None,
                 font_size=18, **kwargs):
        super().__init__(**kwargs)
        self.color = color or CORAL
        self.columns = list(columns)
        self.rh, self.fs = row_h, font_size
        self.widths = [(col_widths[i] if col_widths else _COL_W.get(c, 0.7)) for i, c in enumerate(self.columns)]
        self.rows_data = [list(r) + [None] * (len(self.columns) - len(r)) for r in rows]
        self.vpns = [r[0] for r in self.rows_data]
        n = len(rows)
        W = sum(self.widths)
        hh = row_h * 0.9
        top = (hh + n * row_h) / 2
        self.header = VGroup()
        self.header_band = Rectangle(width=W, height=hh).set_fill(mix(self.color, BG, 0.5), 1).set_stroke(self.color, 2)
        self.header_band.move_to(_P(0, top - hh / 2))
        self._hb0 = self.header_band.get_center().copy()
        self.header_names = VGroup()
        self.header.add(self.header_band, self.header_names)
        self.cell_group, self.row_bgs, self.text_group = VGroup(), VGroup(), VGroup()
        self.cells = [[] for _ in range(n)]
        self.texts = [[] for _ in range(n)]
        self._x0 = -W / 2
        self._top_rows = top - hh
        x = -W / 2
        for c, name in enumerate(self.columns):
            self._build_column(c, name, x, self.widths[c], [r[c] for r in self.rows_data])
            x += self.widths[c]
        for r in range(n):
            bg = Rectangle(width=W, height=row_h).move_to(_P(0, self._row_y(r))).set_fill(GLOW, 0).set_stroke(GLOW, 0, opacity=0)
            self.row_bgs.add(bg)
        self.arrow_holder = VGroup()
        self.index_arrow = None
        self.title_mob = VGroup()
        if title:
            self.title_mob = Text(title, font_size=18, color=DIM).next_to(self.header_band, UP, buff=0.12)
        self.add(self.title_mob, self.header, self.cell_group, self.row_bgs, self.text_group, self.arrow_holder)
        for r, row in enumerate(self.rows_data):
            if len(row) > 1 and "PFN" in self.columns and row[self.columns.index("PFN")] is None:
                self._grey_now(r)

    # ---- construction helpers
    def _row_y(self, r):
        return self._top_rows - self.rh * (r + 0.5)

    def _fmt(self, name, v):
        if v is None:
            return "-" if name == "PFN" else ""
        return str(v)

    def _text(self, name, s, color=None):
        if s == "":
            return VGroup()
        col = color or (lighter_blue() if name == "PFN" else TEXT)
        return mono_text(s, self.fs, col)

    def _build_column(self, c, name, x, w, values, origin=None):
        """Build header name + cells + texts for column c; returns the new mobjects (already added to groups)."""
        o = origin if origin is not None else _P(0, 0)
        hb = self.header_band
        nm = Text(name, font_size=16, color=TEXT, weight=BOLD)
        if nm.width > w * 0.9:
            nm.scale_to_fit_width(w * 0.9)
        nm.move_to(_P(x + w / 2, 0) + o).set_y(hb.get_center()[1])
        self.header_names.add(nm)
        new = [nm]
        for r, v in enumerate(values):
            rect = Rectangle(width=w, height=self.rh).move_to(_P(x + w / 2, self._row_y(r)) + o)
            rect.set_fill(CARD_FILL, 1).set_stroke(DIM, 1.5)
            cont = VGroup()
            t = self._text(name, self._fmt(name, v))
            if len(t.submobjects) or t.has_points():
                cont.add(t.move_to(rect))
            else:
                cont.move_to(rect)
            self.cell_group.add(rect)
            self.text_group.add(cont)
            if c < len(self.cells[r]):
                self.cells[r][c], self.texts[r][c] = rect, cont
            else:
                self.cells[r].append(rect)
                self.texts[r].append(cont)
            new += [rect, cont]
        return new

    def _grey_now(self, r):
        for c, rect in enumerate(self.cells[r]):
            rect.set_fill(mix(CARD_FILL, BG, 0.6), 1)
            t = _content(self.texts[r][c])
            if t is not None:
                t.set_color(INVALID_GREY)

    def _col(self, col):
        return self.columns.index(col) if isinstance(col, str) else col

    # ---- queries / points
    def row_index(self, vpn):
        return self.vpns.index(vpn)

    def row_center(self, r):
        return self.row_bgs[r].get_center()

    def row_left(self, r):
        return self.row_bgs[r].get_left()

    def cell(self, r, col):
        return self.cells[r][self._col(col)]

    def text_at(self, r, col):
        return _content(self.texts[r][self._col(col)])

    def pfn_cell(self, vpn):
        return self.text_at(self.row_index(vpn), "PFN")

    # ---- animations
    def highlight_row(self, r, color=GLOW, run_time=0.4):
        self.row_bgs[r].set_fill(color).set_stroke(color)
        return _restyle(self, self.row_bgs[r], fill_opacity=0.22, width=2.5, stroke_opacity=1, run_time=run_time)

    def unhighlight_row(self, r, run_time=0.4):
        return _restyle(self, self.row_bgs[r], fill_opacity=0, width=0, stroke_opacity=0, run_time=run_time)

    def flash_cell(self, r, col, color=GLOW, run_time=0.8):
        """A stroke flash on one cell (keeps its text visible)."""
        return _flash(self, self.cells[r][self._col(col)], color, run_time)

    def set_cell(self, r, col, text, color=None, run_time=0.4):
        c = self._col(col)
        name = self.columns[c]
        cont = self.texts[r][c]
        old = _content(cont)
        new = self._text(name, str(text), color)
        new.move_to(self.cells[r][c])
        _swap(cont, new)
        if r < len(self.rows_data) and c < len(self.rows_data[r]):
            self.rows_data[r][c] = text
        anims = [FadeIn(new, scale=1.2)]
        if old is not None and (old.has_points() or len(old.submobjects)):
            anims.insert(0, FadeOut(old, scale=0.8))
        return AnimationGroup(*anims, run_time=run_time)

    def set_bit(self, r, col, value, flash=GLOW, run_time=0.5):
        c = self._col(col)
        return AnimationGroup(self.set_cell(r, c, value, run_time=run_time),
                              _flash(self, self.cells[r][c], flash, run_time))

    def invalidate(self, r, run_time=0.6):
        anims = []
        if "PFN" in self.columns:
            anims.append(self.set_cell(r, "PFN", "-", color=INVALID_GREY, run_time=run_time))
        if "valid" in self.columns:
            anims.append(self.set_cell(r, "valid", "0", color=INVALID_GREY, run_time=run_time))
        skip = {self.columns.index(n) for n in ("PFN", "valid") if n in self.columns}
        anims.append(_restyle(self, list(self.cells[r]), fill=mix(CARD_FILL, BG, 0.6), fill_opacity=1, run_time=run_time))
        for c, rect in enumerate(self.cells[r]):
            t = _content(self.texts[r][c])
            if c not in skip and t is not None and (t.has_points() or len(t.submobjects)):
                anims.append(t.animate(run_time=run_time).set_color(INVALID_GREY))
        return AnimationGroup(*anims)

    def _arrow_at(self, y):
        x = self.header_band.get_left()[0]
        return Arrow(_P(x - 0.65, y), _P(x - 0.05, y), buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.35,
                     color=GLOW)

    def lookup(self, vpn, run_time=1.4, pulse=True):
        r = self.row_index(vpn)
        y = self.row_center(r)[1]
        steps = []
        if self.index_arrow is None:
            self.index_arrow = self._arrow_at(self.header_band.get_center()[1])
            self.arrow_holder.add(self.index_arrow)
            steps.append(FadeIn(self.index_arrow, shift=RIGHT * 0.2, run_time=0.25 * run_time))
        dy = y - self.index_arrow.get_center()[1]
        steps.append(self.index_arrow.animate(run_time=0.35 * run_time).shift(UP * dy))
        last = [self.highlight_row(r, run_time=0.4 * run_time)]
        if pulse and "PFN" in self.columns:
            t = self.text_at(r, "PFN")
            if t is not None and (t.has_points() or len(t.submobjects)):
                last.append(Indicate(t, color=GLOW, scale_factor=1.35, run_time=0.4 * run_time))
        steps.append(AnimationGroup(*last))
        return Succession(*steps)

    def clear_lookup(self, run_time=0.4):
        anims = [self.unhighlight_row(r, run_time=run_time) for r in range(len(self.row_bgs))]
        if self.index_arrow is not None:
            a = self.index_arrow
            self.arrow_holder.remove(a)
            self.index_arrow = None
            anims.append(FadeOut(a, run_time=run_time))
        return AnimationGroup(*anims)

    def add_columns(self, names, values=None, widths=None, run_time=0.8):
        """Widen the table to the right with new columns. ``values``: dict name -> list (one per row) or
        list of lists. Instant geometry, animated appearance."""
        new = []
        x = self.header_band.get_right()[0]
        y_off = 0.0
        total_add = 0.0
        for k, name in enumerate(names):
            w = widths[k] if widths else _COL_W.get(name, 0.7)
            if isinstance(values, dict):
                vals = values.get(name, [None] * len(self.rows_data))
            elif values:
                vals = values[k]
            else:
                vals = [None] * len(self.rows_data)
            c = len(self.columns)
            self.columns.append(name)
            self.widths.append(w)
            for r in range(len(self.rows_data)):
                self.rows_data[r].append(vals[r])
            off = self.header_band.get_center() - self._hb0
            mobs = self._build_column(c, name, x - off[0], w, vals, origin=off)
            new += mobs
            x += w
            total_add += w
            # grey invalid rows' new cells
            for r in range(len(self.rows_data)):
                if "PFN" in self.columns and self.rows_data[r][self.columns.index("PFN")] is None:
                    self.cells[r][c].set_fill(mix(CARD_FILL, BG, 0.6), 1)
        # widen header band and row backgrounds to the left edge
        left = self.header_band.get_left()[0]
        newW = x - left
        band, w0 = self.header_band, self.header_band.width
        for bg in self.row_bgs:
            bg.stretch_to_fit_width(newW).align_to(band, LEFT)

        def grow(m, a):
            band.stretch_to_fit_width(w0 + (newW - w0) * smooth(a)).align_to(_P(left, 0), LEFT)

        anims = [UpdateFromAlphaFunc(self, grow)]
        anims += [FadeIn(m, shift=LEFT * 0.15) for m in new]
        return AnimationGroup(*anims, run_time=run_time)


def lighter_blue():
    return mix(MEM_COLOR, WHITE, 0.25)


# --------------------------------------------------------------------------- bit chip
class BitChip(VGroup):
    def __init__(self, bits="010101", split=2, labels=("VPN", "offset"), kind="virtual", color=None, cell=0.45,
                 label_side=UP, bit_names=None, show_braces=True, font_size=22, **kwargs):
        super().__init__(**kwargs)
        self.bits, self.split, self.kind, self.cw, self.fs = str(bits), split, kind, cell, font_size
        self.hi_color = color or (VPN_COLOR if kind == "virtual" else PFN_COLOR)
        self.label_side = label_side
        n = len(self.bits)
        self.cells, self.texts = VGroup(), VGroup()
        for i in range(n):
            sq = Square(side_length=cell)
            if i < split:
                sq.set_fill(mix(self.hi_color, BG, 0.55), 1).set_stroke(self.hi_color, 2)
            else:
                sq.set_fill(mix(OFFSET_TINT, BG, 0.65), 1).set_stroke(OFFSET_TINT, 2)
            self.cells.add(sq)
        self.cells.arrange(RIGHT, buff=0)
        for i in range(n):
            cont = VGroup()
            cont.add(self._digit(i, bit_names).move_to(self.cells[i]))
            self.texts.add(cont)
        self.vpn_cells = VGroup(*self.cells[:split])
        self.offset_cells = VGroup(*self.cells[split:])
        self.vpn_brace = Brace(self.vpn_cells, direction=label_side, buff=0.06).set_color(self.hi_color)
        self.off_brace = Brace(self.offset_cells, direction=label_side, buff=0.06).set_color(OFFSET_TINT)
        self.vpn_label = Text(labels[0], font_size=18, color=self.hi_color).next_to(self.vpn_brace, label_side, buff=0.06)
        self.off_label = Text(labels[1], font_size=18, color=TEXT).next_to(self.off_brace, label_side, buff=0.06)
        self.add(self.cells, self.texts)
        self.braces_on = False
        if show_braces:
            self.add(self.vpn_brace, self.vpn_label, self.off_brace, self.off_label)
            self.braces_on = True

    def _digit(self, i, names=None):
        n = len(self.bits)
        if names:
            return mono_text(f"{names}{n - 1 - i}", int(self.fs * 0.68), TEXT)
        return mono_text(self.bits[i], self.fs, TEXT)

    def _members(self, which):
        n = len(self.bits)
        idx = range(self.split) if which == "vpn" else range(self.split, n)
        mobs = [self.cells[i] for i in idx] + [self.texts[i] for i in idx]
        if which == "vpn":
            mobs += [self.vpn_brace, self.vpn_label]
        else:
            mobs += [self.off_brace, self.off_label]
        return mobs

    def part(self, which):
        """The part's members as a new VGroup (for positions / Indicate targets; don't FadeIn it, use reveal_part)."""
        return VGroup(*self._members(which))

    def hide_part(self, which):
        for m in self._members(which):
            m.set_opacity(0)
        return self

    def show_part(self, which):
        for m in self._members(which):
            m.set_opacity(1)
        return self

    def reveal_part(self, which, run_time=0.6, lo=0.0, hi=1.0):
        mobs = self._members(which)

        def f(m, a):
            k = _ease(a, lo, hi)
            for x in mobs:
                x.set_opacity(k)

        return UpdateFromAlphaFunc(self, f, run_time=run_time)

    def brace_anims(self, which="both", run_time=0.6):
        anims = []
        pairs = []
        if which in ("both", "vpn"):
            pairs.append((self.vpn_brace, self.vpn_label))
        if which in ("both", "offset"):
            pairs.append((self.off_brace, self.off_label))
        for b, l in pairs:
            if b not in self.submobjects:
                # rebuild against the cells' current place (the chip may have moved since construction)
                cells = self.vpn_cells if b is self.vpn_brace else self.offset_cells
                col = b.get_color()
                b.become(Brace(cells, direction=self.label_side, buff=0.06).set_color(col))
                l.next_to(b, self.label_side, buff=0.06)
                self.add(b, l)
            anims += [GrowFromCenter(b), FadeIn(l, shift=self.label_side * 0.1)]
        return AnimationGroup(*anims, run_time=run_time)

    def set_bits(self, bits, run_time=0.6):
        bits = str(bits)
        anims = []
        self.bits = bits
        for i, cont in enumerate(self.texts):
            old = _content(cont)
            new = mono_text(bits[i], self.fs, TEXT).move_to(self.cells[i])
            _swap(cont, new)
            if old is not None:
                anims.append(FadeOut(old, run_time=run_time))
            anims.append(FadeIn(new, run_time=run_time))
        return AnimationGroup(*anims)

    def tint_vpn(self, color, run_time=0.5):
        return _restyle(self, list(self.vpn_cells), fill=mix(color, BG, 0.55), fill_opacity=1, stroke=color, width=2,
                        run_time=run_time)

    def pulse(self, which="vpn", color=GLOW, run_time=0.8):
        cells = self.vpn_cells if which == "vpn" else self.offset_cells
        return _flash(self, list(cells), color, run_time, fill=color)

    def vpn_text_copies(self):
        return VGroup(*[_content(self.texts[i]).copy() for i in range(self.split)])

    def drop_offset_to(self, other, run_time=1.0, copies_out=None):
        """Copies of this chip's offset digits fall onto ``other``'s offset cells; ``other``'s offset part
        (hidden beforehand with ``other.hide_part("offset")``) appears as they land. Pass a list as
        ``copies_out`` to receive the flying copies (e.g. for ``allow_overlap``)."""
        n, m = len(self.bits), len(other.bits)
        k = n - self.split
        anims = []
        for j in range(k):
            src = _content(self.texts[self.split + j])
            dst = other.cells[other.split + j].get_center()
            cp = src.copy()
            start = cp.get_center()

            def f(mob, a, start=start, dst=dst):
                mob.move_to(start + (dst - start) * smooth(min(1.0, a / 0.85)))

            anims.append(UpdateFromAlphaFunc(cp, f, run_time=run_time, remover=True))
            if copies_out is not None:
                copies_out.append(cp)
        anims.append(other.reveal_part("offset", run_time=run_time, lo=0.75, hi=1.0))
        return AnimationGroup(*anims)

    def value(self):
        return int(self.bits, 2)


# --------------------------------------------------------------------------- x86 PTE
_X86 = [("PFN", None), ("avail", 3), ("G", 1), ("PAT", 1), ("D", 1), ("A", 1), ("PCD", 1), ("PWT", 1),
        ("U/S", 1), ("R/W", 1), ("P", 1)]


class X86PTE(VGroup):
    def __init__(self, width=10.6, height=0.9, cell=0.42, **kwargs):
        super().__init__(**kwargs)
        self.cw, self.h = cell, height
        pfn_w = width - 12 * cell
        self.fields = {}
        self.rects, self.labels, self.numbers = VGroup(), VGroup(), VGroup()
        x = -width / 2
        bit = 31
        for name, nb in _X86:
            w = pfn_w if name == "PFN" else nb * cell
            r = Rectangle(width=w, height=height).move_to(_P(x + w / 2, 0)).set_fill(CARD_FILL, 1).set_stroke(DIM, 1.8)
            self.rects.add(r)
            self.fields[name] = r
            if name == "PFN":
                lab = Text("PFN", font_size=22, color=TEXT).move_to(r)
                hi, lo = 31, 12
            elif name == "avail":
                lab = VGroup()
                hz = _hatch(w - 0.04, height - 0.04, spacing=0.12).move_to(r)
                self.rects.add(hz)
                hi, lo = 11, 9
            else:
                lab = Text(name, font_size=14, color=TEXT).rotate(PI / 2).move_to(r)
                if lab.height > height * 0.9:
                    lab.scale_to_fit_height(height * 0.9)
                hi = lo = bit
            self.labels.add(lab)
            if name == "PFN":
                for b, xx in ((hi, r.get_left()[0] + 0.15), (lo, r.get_right()[0] - 0.15)):
                    self.numbers.add(mono_text(str(b), 13, DIM).move_to(_P(xx, height / 2 + 0.16)))
            elif name == "avail":
                self.numbers.add(mono_text("11", 13, DIM).move_to(_P(r.get_left()[0] + cell / 2, height / 2 + 0.16)))
                self.numbers.add(mono_text("9", 13, DIM).move_to(_P(r.get_right()[0] - cell / 2, height / 2 + 0.16)))
            else:
                self.numbers.add(mono_text(str(bit), 13, DIM).move_to(_P(r.get_center()[0], height / 2 + 0.16)))
            bit = (bit - (20 if name == "PFN" else nb))
            x += w
        self.values = VGroup()
        self.add(self.rects, self.labels, self.numbers, self.values)

    def field(self, name):
        return self.fields[name]

    def glow(self, names, color=GLOW, run_time=0.5):
        if isinstance(names, str):
            names = [names]
        return _restyle(self, [self.fields[n] for n in names], fill=mix(color, BG, 0.5), fill_opacity=1, stroke=color,
                        width=2.5, run_time=run_time)

    def unglow(self, names, run_time=0.5):
        if isinstance(names, str):
            names = [names]
        return _restyle(self, [self.fields[n] for n in names], fill=CARD_FILL, fill_opacity=1, stroke=DIM, width=1.8,
                        run_time=run_time)

    def show_value(self, name, v, color=TEXT, run_time=0.4):
        r = self.fields[name]
        t = mono_text(str(v), 18, color).next_to(r, DOWN, buff=0.1)
        self.values.add(t)
        return FadeIn(t, shift=DOWN * 0.1, run_time=run_time)
