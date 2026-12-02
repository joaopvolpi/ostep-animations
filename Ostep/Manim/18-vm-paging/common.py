"""Episode 18 (Paging: Introduction): constants, builders and the scene base."""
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
from ostep_lib.props.core import late, finish_now  # noqa: E402,F401
from ostep_lib.characters.base import mix  # noqa: E402

COL = {"A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2]}
CORAL, MINT, GOLD = COL["A"], COL["B"], COL["C"]
GREEN_OK = "#8BE07A"
RED = "#E5534B"
BADGE_TEXT = "18 · Paging"
CRUX_Q = "How can we virtualize memory with pages, so as to avoid the problems of segmentation?"
CRUX_SUB = ("What are the basic techniques? How do we make those techniques work well, "
            "with minimal space and time overheads?")


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def crux_card():
    return CruxCard(CRUX_Q, CRUX_SUB, accent=VIRT, width=10.0, question_size=30, subtitle_size=24)


def finish_strip(scene, card):
    scene.remove(*card.get_family())
    s = crux_card().strip()
    scene.add(s)
    scene.strip = s
    return s


class Ep18Scene(NarratedScene):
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
# the paging world (S03-S08, S15)
# ---------------------------------------------------------------------------
AS4_AT = P3(-3.2, 0.2)
PHYS_AT = P3(2.6, 0.3)
PLACE = {0: 3, 1: 7, 2: 5, 3: 2}
TABLE_MID = P3(-0.3, 0.3)
TABLE_LEFT = P3(-3.4, 0.0)
VA_AT = P3(-0.6, 1.25)
PA_AT = P3(-0.6, -1.0)
TABLE_TEXT = "page table: 3 7 5 2"


def as4(at=AS4_AT):
    a = PagedAddressSpace(color=CORAL)
    a.shift(at - a.outline.get_center())
    return a


def phys8(placed=True, table=False, at=PHYS_AT, scale=1.0):
    m = PagedPhysMem()
    if placed:
        for vp, pf in PLACE.items():
            m.place_now(pf, f"page {vp}", CORAL)
    if table:
        m.place_now(0, TABLE_TEXT, KERNEL_COLOR)
    if scale != 1.0:
        m.scale(scale)
    m.shift(at - m.cells.get_center())
    return m


def table_a(at=TABLE_LEFT):
    return PageTable([(0, 3), (1, 7), (2, 5), (3, 2)], color=CORAL).move_to(at)


def va_chip(bits=None, braces=True):
    c = BitChip(bits or "010101", bit_names=None if bits else "Va", show_braces=braces)
    c.shift(VA_AT - c.cells.get_center())
    return c


def pa_chip():
    c = BitChip("1110101", split=3, labels=("PFN", "offset"), kind="physical", label_side=DOWN)
    c.shift(PA_AT - c.cells.get_center())
    return c


def eq117():
    return mono_text("= 117", 24, MEM_COLOR).move_to(P3(-0.6, -2.05))


def landing(m, pa):
    tgt = P3(m.byte_point(7, 5)[0], m.cells[7].get_bottom()[1] - 0.02)
    arr = CurvedArrow(pa.cells[-1].get_right() + P3(0.08, -0.1), tgt, angle=1.3, tip_length=0.14)
    arr.set_stroke(MEM_COLOR, 3)
    arr.tip.set_fill(MEM_COLOR, 1).set_stroke(MEM_COLOR)
    bp = m.byte_point(7, 5)
    tick = Line(bp + UP * 0.2, bp + DOWN * 0.2).set_stroke(YELLOW, 4)
    return arr, tick


def s07_end():
    """S07's end state (= S08's start): phys8, table at left, VA chip 010101, PA chip, = 117, arrow + tick."""
    m = phys8()
    t = table_a()
    va = va_chip("010101")
    pa = pa_chip()
    e = eq117()
    arr, tick = landing(m, pa)
    return m, t, va, pa, e, arr, tick


# ---------------------------------------------------------------------------
# S09-S11: the growing page table
# ---------------------------------------------------------------------------
AS8_AT = P3(-4.3, 0.3)
T8_AT = P3(-0.4, 0.1)
T10_AT = P3(-1.6, 0.1)
VALID_ROWS = (0, 1, 6, 7)
PFN8 = {0: 3, 1: 7, 6: 5, 7: 2}
PROT8 = {0: "r-x", 1: "rw-", 6: "rw-", 7: "rw-"}
ROW_H8 = 0.38


def as8(invalid=False):
    a = PagedAddressSpace(n_pages=8, color=CORAL, page_h=ROW_H8, width=1.4, numbers=True,
                          regions={0: "code", 1: "heap", 6: "stack", 7: "stack"}, font_size=16)
    a.shift(AS8_AT - a.outline.get_center())
    if invalid:
        for i in range(2, 6):
            finish_now(a.mark_invalid(i))
    return a


def table4_mid():
    return PageTable([(0, 3), (1, 7), (2, 5), (3, 2)], color=CORAL).move_to(T8_AT)


def table8(invalid=False, prot=False):
    rows = []
    for v in range(8):
        if v in VALID_ROWS:
            rows.append((v, PFN8[v], 1, PROT8[v] if prot else ""))
        elif invalid:
            rows.append((v, None, 0, ""))
        else:
            rows.append((v, "", "", ""))
    return PageTable(rows, columns=("VPN", "PFN", "valid", "prot"), color=CORAL, row_h=ROW_H8).move_to(T8_AT)


def pda_values(a_rows=(), d_rows=()):
    vals = {"P": [], "D": [], "A": []}
    for v in range(8):
        ok = v in VALID_ROWS
        vals["P"].append(1 if ok else None)
        vals["D"].append((1 if v in d_rows else 0) if ok else None)
        vals["A"].append((1 if v in a_rows else 0) if ok else None)
    return vals


def table10_end():
    """S10's end table, built directly (= what slide + add_columns produce)."""
    ref = table8(invalid=True, prot=True)
    ref.shift(T10_AT - T8_AT)
    v = pda_values(a_rows=(0, 1, 6), d_rows=(1,))
    rows = []
    for r in range(8):
        base = list(ref.rows_data[r])
        rows.append(tuple(base + [v["P"][r], v["D"][r], v["A"][r]]))
    t = PageTable(rows, columns=("VPN", "PFN", "valid", "prot", "P", "D", "A"), color=CORAL, row_h=ROW_H8)
    t.shift(ref.header_band.get_left() - t.header_band.get_left())
    return t


# ---------------------------------------------------------------------------
# S12
# ---------------------------------------------------------------------------
FIG186 = """VPN = (VirtualAddress & VPN_MASK) >> SHIFT
PTEAddr = PTBR + (VPN * sizeof(PTE))
PTE = AccessMemory(PTEAddr)
if (PTE.Valid == False)
    RaiseException(SEGMENTATION_FAULT)
else if (CanAccess(PTE.ProtectBits) == False)
    RaiseException(PROTECTION_FAULT)
else
    offset   = VirtualAddress & OFFSET_MASK
    PhysAddr = (PTE.PFN << PFN_SHIFT) | offset
    Register = AccessMemory(PhysAddr)"""


# ---------------------------------------------------------------------------
# Recap (S16 -> S17)
# ---------------------------------------------------------------------------
RECAP = ("1. Paging: pages and frames, one size",
         "2. Page table: VPN → PFN, per process",
         "3. Swap the VPN, keep the offset",
         "4. PTE bits: V, prot, P, D, A",
         "5. Cost: big tables, 2× accesses")
RECAP_Y = (1.4, 0.6, -0.2, -1.0, -1.8)


def mini_tower(h=0.55, w=0.22):
    r = Rectangle(width=w, height=h).set_fill(mix(CORAL, BG, 0.4), 1).set_stroke(CORAL, 1.5)
    lines = VGroup(*[Line(r.get_left() + UP * (h / 2 - k * h / 6), r.get_right() + UP * (h / 2 - k * h / 6)).set_stroke(BG, 1)
                     for k in range(1, 6)])
    return VGroup(r, lines)


def recap_icons():
    grid = VGroup(*[Square(0.22).set_fill(mix(CORAL, BG, 0.3), 1).set_stroke(CORAL, 1.5) for _ in range(4)]).arrange(RIGHT, buff=0.04)
    tab = PageTable([(1, 7), (2, 5)], color=CORAL, row_h=0.22, col_widths=(0.45, 0.45), font_size=12)
    tab.header_names.set_opacity(0)
    chip = VGroup(*[Square(0.2).set_fill(mix(CORAL if i < 2 else OFFSET_TINT, BG, 0.5), 1).set_stroke(CORAL if i < 2 else OFFSET_TINT, 1.5)
                    for i in range(6)]).arrange(RIGHT, buff=0)
    bits = VGroup(*[Square(0.2).set_fill(CARD_FILL, 1).set_stroke(YELLOW, 1.5) for _ in range(5)]).arrange(RIGHT, buff=0.03)
    cost = VGroup(mini_tower(), Text("× 2", font_size=22, color=KERNEL_COLOR)).arrange(RIGHT, buff=0.15)
    icons = VGroup(grid, tab, chip, bits, cost)
    for ic, y in zip(icons, RECAP_Y):
        ic.move_to(P3(4.0, y))
    return icons


def build_recap():
    head = Text("Recap", font_size=34, color=VIRT).move_to(P3(-3.6, 2.2))
    lines = VGroup(*[Text(t, font_size=24) for t in RECAP])
    for l, y in zip(lines, RECAP_Y):
        l.move_to(P3(-5.0, y), aligned_edge=LEFT)
    return head, lines, recap_icons()
