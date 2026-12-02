"""Episode 16 (Segmentation): constants, builders and the scene base."""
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
from ostep_lib.props.p13_addrspace import address_space_16kb  # noqa: E402,F401
from ostep_lib.props.p15_mmu import MMU, AddressChip, physical_64kb  # noqa: E402,F401
from ostep_lib.props.p16_segments import (SegAddressSpace, SegPhys64, SegmentTable, SegAddressBits,  # noqa: E402,F401
                                          FragColumn, seg_shade)
from ostep_lib.characters.base import mix  # noqa: E402

COL = {"A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2], "D": PROCESS_COLORS[3]}
CORAL, MINT, GOLD, VIOLET = COL["A"], COL["B"], COL["C"], COL["D"]
GREEN_OK = "#8BE07A"
RED = "#E5534B"
BADGE_TEXT = "16 · Segmentation"
CRUX_Q = "How do we support a large address space with (potentially) a lot of free space between the stack and the heap?"
CRUX_SUB = "Tiny pretend address spaces hide the waste. Imagine a 32-bit address space: 4 GB, while a typical program uses megabytes."


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def crux_card():
    return CruxCard(CRUX_Q, CRUX_SUB, accent=VIRT, width=10.0, question_size=30, subtitle_size=22)


def finish_strip(scene, card):
    scene.remove(*card.get_family())
    s = crux_card().strip()
    scene.add(s)
    scene.strip = s
    return s


class Ep16Scene(NarratedScene):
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

    def mover(self, *mobs):
        for m in mobs:
            self.allow_overlap(m, None, "moving / pointing element passes over the stage")


# ---------------------------------------------------------------------------
# The segmentation stage
# ---------------------------------------------------------------------------
VSEG_AT = P3(-4.9, 0.5)
PHYS_AT = P3(4.0, 0.35)
CPU_AT = P3(-2.8, 1.45)
MMU_AT = P3(0.0, 1.35)
TABLE_TOP = (-0.6, -0.1)
WORK_AT = P3(-0.4, 0.2)
BITS_AT = P3(-0.6, 1.55)

VALS_A = [("32K", "2K"), ("34K", "3K"), ("28K", "2K")]
VALS_B = [("16K", "2K"), ("20K", "3K"), ("60K", "2K")]
CODES = ["00", "01", "11"]
GROWS = ["1", "1", "0"]
PROT = ["Read-Execute", "Read-Write", "Read-Write"]


def vseg(owner=None, scale=1.0, addresses=True):
    v = SegAddressSpace(owner_color=owner or CORAL, addresses=addresses)
    if scale != 1.0:
        v.scale(scale)
    return v.move_to(VSEG_AT)


def phys(filled=True, with26=False, heap_grown=False):
    p = SegPhys64(filled=filled).move_to(PHYS_AT)
    if with26:
        finish_now(p.add_address(26))
    if heap_grown:
        finish_now(p.grow_region("heap", HEAP_GROW))
    return p


HEAP_GROW = 0.16


def cpu_a():
    cpu = CPU(size=0.8).move_to(CPU_AT)
    pr = Process("running", color=CORAL, label=None).scale(0.35)
    place_on(pr, cpu.slot_point())
    return cpu, pr


def mmu(bounds="", base=""):
    m = MMU(width=2.6, height=1.6, base=base, bounds=bounds).move_to(MMU_AT)
    m.label = Text("MMU", font_size=18, color=TEXT, weight=BOLD)
    m.label.move_to(m.box.get_corner(UL) + P3(0.12, -0.1), aligned_edge=UL)
    m.add(m.label)
    return m


def chip_start(cpu):
    return cpu.get_right() + P3(0.35, -0.35)


def table(stage=1):
    """0: empty 3 columns; 1: filled (A); 2: + codes; 3: + Grows; 4: + Protection."""
    t = SegmentTable(values=VALS_A if stage >= 1 else None, top=TABLE_TOP)
    if stage >= 2:
        finish_now(t.add_column("", CODES, 0.5, at=0))
    if stage >= 3:
        finish_now(t.add_column("Grows +?", GROWS, 1.1))
    if stage >= 4:
        finish_now(t.add_column("Protection", PROT, 1.5))
    return t


def bits_strip(digits=None, brackets=True):
    b = SegAddressBits().move_to(BITS_AT)
    if brackets:
        b.brackets_now()
    if digits:
        for a in b.write_groups(digits, [len(digits.replace(" ", ""))]):
            finish_now(a)
        b.adopt_digits()
    return b


def work(text, color=TEXT, size=22):
    return mono_text(text, size, color).move_to(WORK_AT)


def vmark(v, region, text, frac=0.5):
    """A small address mark right of the virtual column."""
    c = v.region(region)
    y = c.get_top()[1] - c.height * frac
    tick = Line(P3(c.get_right()[0] + 0.06, y), P3(c.get_right()[0] + 0.22, y)).set_stroke(CORAL, 3)
    t = mono_text(text, 15, CORAL).next_to(tick, RIGHT, buff=0.06)
    return VGroup(tick, t)


# ---------------------------------------------------------------------------
# Fragmentation (S13-S14, S17)
# ---------------------------------------------------------------------------
FRAG_AT = P3(-1.4, 0.2)
FRAG_BLOCKS = [("OS", 0, 8, KERNEL_COLOR), ("A", 16, 32, CORAL), ("B", 40, 48, MINT), ("C", 56, 64, GOLD)]
FRAG_COMPACT = [("OS", 0, 8), ("A", 8, 24), ("B", 24, 32), ("C", 32, 40)]
FRAG_ORIG = [("OS", 0, 8), ("A", 16, 32), ("B", 40, 48), ("C", 56, 64)]


def frag(addresses=True):
    return FragColumn(FRAG_BLOCKS, addresses=addresses).move_to(FRAG_AT)


def request_d():
    h = 4.4 * 20 / 64
    r = Rectangle(width=1.4, height=h).set_fill(VIOLET, 0.85).set_stroke(outline_of(VIOLET), 3)
    t = Text("20KB", font_size=18, color=BG, weight=BOLD).move_to(r)
    return VGroup(r, t).move_to(P3(2.4, 0.9))


# ---------------------------------------------------------------------------
# Recap
# ---------------------------------------------------------------------------
RECAP = ("1. One base/bounds per segment", "2. Top bits: segment · rest: offset",
         "3. Grows +? and protection bits", "4. OS: switch, sbrk, free space")
RECAP_Y = (1.3, 0.4, -0.5, -1.4)


def recap_icons():
    blocks = VGroup(*[Rectangle(width=0.35, height=h).set_fill(seg_shade(n), 1).set_stroke(MEM_COLOR, 2)
                      for n, h in (("code", 0.3), ("heap", 0.4), ("stack", 0.3))]).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
    strip = SegAddressBits(cell_w=0.12, cell_h=0.25)
    strip.remove(strip.nums)
    lock = Padlock(size=0.35)
    fc = FragColumn(FRAG_BLOCKS, width=0.4, height=0.75, addresses=False)
    for b in fc.blocks.values():
        b.remove(b[1])
    icons = VGroup(blocks, strip, lock, fc)
    for ic, y in zip(icons, RECAP_Y):
        ic.move_to(P3(4.0, y))
    return icons


def build_recap():
    head = Text("Recap", font_size=34, color=VIRT).move_to(P3(-3.6, 2.2))
    lines = VGroup(*[Text(t, font_size=24) for t in RECAP])
    for l, y in zip(lines, RECAP_Y):
        l.move_to(P3(-5.0, y), aligned_edge=LEFT)
    return head, lines, recap_icons()
