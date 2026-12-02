"""Episode 20 (Paging: Smaller Tables): constants, builders and the scene base."""
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_ROOT = _HERE.parents[2]
for _p in (str(_ROOT), str(_HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import numpy as np  # noqa: E402
from manim import *  # noqa: E402,F401,F403
from ostep_lib import *  # noqa: E402,F401,F403
from ostep_lib.props.p04_icons import *  # noqa: E402,F401,F403
from ostep_lib.props.p05_icons import bolt_glyph  # noqa: E402,F401
from ostep_lib.props.p06_icons import magnifier_icon  # noqa: E402,F401
from ostep_lib.props.ov_icons import tick_mark, x_mark  # noqa: E402,F401
from ostep_lib.props.p16_segments import seg_shade  # noqa: E402,F401
from ostep_lib.characters.base import mix  # noqa: E402

CORAL, MINT, GOLD = PROCESS_COLORS[0], PROCESS_COLORS[1], PROCESS_COLORS[2]
GREEN_OK = "#8BE07A"
RED = "#E5534B"
GREY = "#5A5A5A"
BADGE_TEXT = "20 · Smaller Page Tables"
CRUX_Q = "How to make page tables smaller?"
CRUX_SUB = "Simple array-based page tables are too big. What are the key ideas? What inefficiencies arise as a result?"
BILL_AT = np.array([5.0, 2.1, 0.0])       # top-center of the bill card

BILL_LINES = ["bigger pages → internal frag.", "hybrid → rigid segments", "hybrid → external frag.",
              "multi-level → +1 load per miss", "multi-level → complexity"]


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def mono(text, size=20, color=TEXT):
    return mono_text(text, size, color)


def crux_card():
    return CruxCard(CRUX_Q, CRUX_SUB, accent=VIRT, width=10.0, question_size=34, subtitle_size=24)


def finish_strip(scene, card):
    scene.remove(*card.get_family())
    s = crux_card().strip()
    scene.add(s)
    scene.strip = s
    return s


def bill(n_lines, old=None):
    b = BillCard(BILL_LINES[:n_lines], old=n_lines if old is None else old, width=2.6)
    b.move_to(BILL_AT, aligned_edge=UP)
    return b


class Ep20Scene(NarratedScene):
    def setup(self):
        super().setup()
        self.terms = TermHighlight(accent=VIRT)

    def world(self, stu="neutral", prof="neutral", mode="corner", badge=True, strip=True):
        if badge:
            self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
            self.add(self.badge)
        if strip:
            self.strip = crux_card().strip()
            self.add(self.strip)
        self.stu, self.prof = host_pair(mode, stu, prof)
        self.add(self.stu, self.prof)
        return self.stu, self.prof

    def solid(self, *mobs):
        for m in mobs:
            self.allow_overlap(m, m, "parts of one prop touch by design")


# ---------------------------------------------------------------------------
# S06 / S07: Figure 20.1 address space (16 pages) + Figure 20.2 page table
# ---------------------------------------------------------------------------
AS6_AT = P3(-3.6, 0.15)
PT6_AT = P3(2.6, 0.1)
FIG201 = {0: (10, "r-x"), 4: (23, "rw-"), 14: (28, "rw-"), 15: (4, "rw-")}
SEGS6 = {0: "code", 4: "heap", 14: "stack", 15: "stack"}


def as16_pages():
    a = PagedAddressSpace(n_pages=16, page_bytes=1024, color=MEM_COLOR, width=0.9, page_h=0.25, addresses=False,
                          page_labels=False, numbers=True, font_size=14)
    a.move_to(AS6_AT)
    return a


def as16_fill_now(a):
    """Color the used pages (code/heap/stack) and return the region labels."""
    for i in range(16):
        if i in SEGS6:
            a.cells[i].set_fill(seg_shade(SEGS6[i]), 1)
    labs = VGroup()
    for name, rows in (("code", (0,)), ("heap", (4,)), ("stack", (14, 15))):
        y = np.mean([a.page_center(r)[1] for r in rows])
        labs.add(label(name, 18, TEXT).move_to(P3(AS6_AT[0] - 1.3, y)))
    return labs


def as16_end():
    """S06's end state of the address space: used pages coloured, the rest hatched, region labels."""
    a = as16_pages()
    labs = as16_fill_now(a)
    for i in range(16):
        if i not in SEGS6:
            finish_now(a.mark_invalid(i))
    return a, labs


SEG_GROUPS = (("code", (0,)), ("heap", (4,)), ("stack", (14, 15)))


def seg_frames(a):
    """Segment-coloured frames around the used pages (built at the pages' current place)."""
    fr = VGroup()
    for name, rows in SEG_GROUPS:
        cells = VGroup(*[a.cells[r] for r in rows])
        fr.add(SurroundingRectangle(cells, buff=0.02).set_stroke(seg_outline(name), 3.5))
    return fr


def used_cells(a):
    return VGroup(*[a.cells[r] for _, rows in SEG_GROUPS for r in rows])


def as16_s07_end():
    a, labs = as16_end()
    used_cells(a).shift(LEFT * 0.3)
    labs.shift(LEFT * 0.3)
    fr = seg_frames(a)
    return a, labs, fr


def table6(valid_only=False):
    rows = []
    for v in range(16):
        if v in FIG201:
            pfn, prot = FIG201[v]
            rows.append((pfn, 1, prot))
        else:
            rows.append((None, 0, "-"))
    t = PageTable(rows, columns=("PFN", "valid", "prot"), row_h=0.25, font_size=14, col_widths=[0.8, 0.8, 0.9])
    t.move_to(PT6_AT)
    vl = VGroup(*[mono(str(v), 13, DIM).next_to(t.row_left(v), LEFT, buff=0.12) for v in range(16)])
    return t, vl


# ---------------------------------------------------------------------------
# S07-S09: per-segment tables
# ---------------------------------------------------------------------------
SEG_X7 = 2.6
SEG_X8 = 2.9


def seg_table(name, rows, x, y, title_side=LEFT):
    t = PageTable(rows, columns=("PFN", "valid", "prot"), row_h=0.25, font_size=14, col_widths=[0.8, 0.8, 0.9])
    ft = FramedTable(t, title=None, color=seg_outline(name))
    ft.move_to(P3(x, y), aligned_edge=UP)
    lab = label(f"{name} PT", 18, TEXT).next_to(ft.frame, title_side, buff=0.15)
    g = VGroup(ft, lab)
    g.ft, g.lab, g.name = ft, lab, name
    return g


def seg_outline(name):
    return {"code": mix(MEM_COLOR, TEXT, 0.25), "heap": mix(MEM_COLOR, "#FFFFFF", 0.55),
            "stack": mix(MEM_COLOR, BG, 0.15)}[name]


def seg_tables7():
    return [seg_table("code", [(10, 1, "r-x")], SEG_X7, 1.7),
            seg_table("heap", [(23, 1, "rw-")], SEG_X7, 0.6),
            seg_table("stack", [(28, 1, "rw-"), (4, 1, "rw-")], SEG_X7, -0.7)]


SEG8_SPEC = [("code", [(10, 1, "r-x"), (11, 1, "r-x"), (12, 1, "r-x")], 1.9),
             ("heap", [(23, 1, "rw-"), (24, 1, "rw-")], 0.55),
             ("stack", [(28, 1, "rw-"), (4, 1, "rw-")], -0.6)]


def seg_tables8(x=SEG_X8):
    return [seg_table(n, r, x, y, title_side=RIGHT) for n, r, y in SEG8_SPEC]


# ---------------------------------------------------------------------------
# S10-S12: Figure 20.3 tree
# ---------------------------------------------------------------------------
LIN10 = [(1, "rx", 12), (1, "rx", 13), (0, "-", None), (1, "rw", 100)] + [(0, "-", None)] * 10 + \
        [(1, "rw", 86), (1, "rw", 15)]
DIR10_AT = P3(0.4, 0.9)
P201_AT = P3(3.6, 1.25)
P204_AT = P3(3.6, -1.15)
NA_Y = (0.28, -0.05)


def linear10():
    t = PageTable(LIN10, columns=("valid", "prot", "PFN"), row_h=0.25, font_size=14, col_widths=[0.6, 0.6, 0.8])
    t.move_to(P3(-3.8, -0.15))
    return t


def piece(k, at):
    rows = LIN10[4 * k:4 * k + 4]
    p = pte_page(rows, title=f"PT @ PFN {201 + k}", columns=("valid", "prot", "PFN"), row_h=0.25, font_size=14,
                 widths=[0.6, 0.6, 0.8])
    p.move_to(at)
    return p


def directory10():
    d = page_directory([201, None, None, 204], row_h=0.3, font_size=16, pdbr=200)
    d.move_to(DIR10_AT)
    return d


def dir_arrows(d, p1, p2):
    a1 = Arrow(d.row_right(0), p1.frame.get_left() + UP * 0.1, buff=0.08, stroke_width=3,
               max_tip_length_to_length_ratio=0.12).set_color(TEXT)
    a2 = Arrow(d.row_right(3), p2.frame.get_left() + UP * 0.1, buff=0.08, stroke_width=3,
               max_tip_length_to_length_ratio=0.12).set_color(TEXT)
    return VGroup(a1, a2)


def na_tags():
    return VGroup(*[label("[not allocated]", 18, DIM).move_to(P3(3.6, y)) for y in NA_Y])


def tree10():
    d = directory10()
    p1, p2 = piece(0, P201_AT), piece(3, P204_AT)
    ar = dir_arrows(d, p1, p2)
    return d, p1, p2, ar, na_tags()


# ---------------------------------------------------------------------------
# S14-S16: 14-bit address bar
# ---------------------------------------------------------------------------
BAR14_AT = P3(0, 1.6)


def bar14():
    b = AddressBits(14, cell=0.4, numbers=True, number_size=12, bit_size=18)
    b.move_to(BAR14_AT)
    vpn = index_brace(b.cells_for(13, 6), "VPN", TEXT, direction=UP, font_size=20, tint=False)
    off = index_brace(b.cells_for(5, 0), "offset", DIM, direction=UP, font_size=20, tint=False)
    return b, vpn, off


def pd_brace14(b):
    return index_brace(b.cells_for(13, 10), "PD index", DIR_COLOR, direction=DOWN, font_size=15, buff=0.22)


def pt_brace14(b):
    return index_brace(b.cells_for(9, 6), "PT index", PTI_COLOR, direction=DOWN, font_size=15, buff=0.22)


def bar14_full():
    b, vpn, off = bar14()
    pd, pt = pd_brace14(b), pt_brace14(b)
    return b, vpn, off, pd, pt


def recolor_label_baseline(a, b):
    """Align two labels' baselines (PD / PT labels)."""
    y = min(a.get_bottom()[1], b.get_bottom()[1])
    a.shift(UP * (y - a.get_bottom()[1]))
    b.shift(UP * (y - b.get_bottom()[1]))


FIG204 = [("0000 0000", "code"), ("0000 0001", "code"), ("0000 0010", "free"), ("0000 0011", "free"),
          ("0000 0100", "heap"), ("0000 0101", "heap"), ("0000 0110", "free"), ("0000 0111", "free"),
          ("", "dots"), ("1111 1100", "free"), ("1111 1101", "free"), ("1111 1110", "stack"), ("1111 1111", "stack")]


def fig204(filled=False):
    rows, labs, names = VGroup(), VGroup(), VGroup()
    for k, (b, kind) in enumerate(FIG204):
        r = Rectangle(width=1.7, height=0.24).set_fill(BG, 1).set_stroke(TEXT, 1.4)
        r.move_to(P3(-3.4, 1.15 - 0.24 * (k + 0.5)))
        rows.add(r)
        labs.add(mono(b, 13, DIM).next_to(r, LEFT, buff=0.12) if b else VGroup().move_to(r))
        txt = "… all free …" if kind == "dots" else ("(free)" if kind == "free" else kind)
        names.add(label(txt, 14, DIM if kind in ("free", "dots") else TEXT).move_to(r))
    g = VGroup(rows, labs, names)
    g.rows, g.labs, g.names = rows, labs, names
    if filled:
        fig204_fill_now(g)
    return g


def fig204_fill_now(g):
    for r, (_, kind) in zip(g.rows, FIG204):
        if kind in ("code", "heap", "stack"):
            r.set_fill(seg_shade(kind), 1)
        elif kind == "free":
            r.set_fill(mix(GREY, BG, 0.5), 1)
        else:
            r.set_stroke(opacity=0)


def tile_grid():
    tiles = VGroup(*[Rectangle(width=0.62, height=0.5).set_fill(mix(CORAL, BG, 0.8), 1).set_stroke(CORAL, 2)
                     for _ in range(16)]).arrange_in_grid(4, 4, buff=0.08)
    tiles.move_to(P3(2.6, -0.3))
    cap = label("16 pages × 16 PTEs", 20, TEXT).next_to(tiles, DOWN, buff=0.2)
    return tiles, cap
