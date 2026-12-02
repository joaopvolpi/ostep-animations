"""Episode 15 (Mechanism: Address Translation): constants, builders and the scene base."""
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
from ostep_lib.characters.base import mix  # noqa: E402

COL = {"A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2]}
CORAL, MINT, GOLD = COL["A"], COL["B"], COL["C"]
GREEN_OK = "#8BE07A"
RED = "#E5534B"
BADGE_TEXT = "15 · Address Translation"
CRUX_Q = "How can we efficiently and flexibly virtualize memory?"
CRUX_SUB = ("How do we keep control over which memory locations an application can access, "
            "and do all of this efficiently?")


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def proc(name, expr="ready", scale=1.0):
    p = Process(expr, color=COL[name], label=None)
    if scale != 1.0:
        p.scale(scale)
    return p


def crux_card():
    return CruxCard(CRUX_Q, CRUX_SUB, accent=VIRT, width=10.0, question_size=32, subtitle_size=24)


def finish_strip(scene, card):
    scene.remove(*card.get_family())
    s = crux_card().strip()
    scene.add(s)
    scene.strip = s
    scene.wait(0.3)
    return s


class Ep15Scene(NarratedScene):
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
# AS16 + tags (S05-S07)
# ---------------------------------------------------------------------------
AS_AT = P3(-5.0, 0.45)


def as_a():
    return address_space_16kb(owner_color=CORAL).scale(0.75).move_to(AS_AT)


def as_tags(a):
    t1 = label("128–135: code", 18, DIM).next_to(a.code, RIGHT, buff=0.35)
    t2 = label("15KB: x = 3000", 18, DIM).next_to(a.stack, RIGHT, buff=0.35)
    return t1, t2


def phys():
    return physical_64kb().move_to(P3(4.7, 0.5))


def stage(show_bounds=True, label_on=False, base="32 KB", bounds="16 KB"):
    st = TranslationStage(base=base, bounds=bounds if show_bounds else "", show_bounds=show_bounds, label=label_on)
    return st


def chip_path(st, slot, frac):
    return st.chip_start(), st.phys_point(slot, frac)


# ---------------------------------------------------------------------------
# S12 checklist stage
# ---------------------------------------------------------------------------
CPU12_AT = P3(1.4, 1.5)
MMU12_AT = P3(4.1, 0.95)
TT_AT = P3(-1.0, -0.6)   # left of the CPU/MMU, clear of both
TT_W = 5.2               # wide enough that "illegal instr." / arrow / "handler" do not touch


def s12_end():
    st = stage(label_on=True)
    cpu, pr, mmu = st.cpu, st.proc, st.mmu
    VGroup(cpu, pr).shift(CPU12_AT - cpu.get_center())
    mmu.move_to(MMU12_AT)
    lock = Padlock(size=0.35).move_to(VGroup(mmu.bounds_cell, mmu.base_cell).get_center() + UP * 0.05)
    tt = TrapTable(("syscall", "timer", "bad address", "illegal instr."), width=TT_W, height=2.0, filled=4).move_to(TT_AT)
    return cpu, pr, mmu, lock, tt


# ---------------------------------------------------------------------------
# S13 / S14
# ---------------------------------------------------------------------------
def fill_slot(ph, i, name):
    """``ph.fill_slot`` with the slot's name kept above its cell (the fill re-layers the cell on top)."""
    anim = ph.fill_slot(i, name)
    ph.texts[i].set_z_index(1)
    return anim


def free_card(entries=("16–32 KB", "48–64 KB")):
    head = label("FREE LIST", 20, DIM, weight=BOLD)
    rows = VGroup(*[mono_text(e, 20) for e in entries]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    body = VGroup(head, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    box = RoundedRectangle(width=2.6, height=body.height + 0.4, corner_radius=0.12).set_fill(CARD_FILL, 1).set_stroke(DIM, 2.5)
    g = VGroup(box, body.move_to(box)).move_to(P3(0.6, 0.8))
    g.rows = rows
    return g


# ---------------------------------------------------------------------------
# S15-S17 charts
# ---------------------------------------------------------------------------
BOOT_ROWS = [(0, "initialize trap table"), (1, "remember handlers:"), (1, "syscall, timer,"),
             (1, "illegal mem-access,"), (1, "illegal instruction"), (0, "start interrupt timer"),
             (1, "start timer; interrupt after X ms"), (0, "initialize process table, free list")]


def boot_chart():
    ch = ProtocolChart(["OS @ boot (kernel mode)", "Hardware"], col_x=(-2.6, 2.4), top=2.3, bottom=-1.4,
                       col_width=4.6, font_size=20, header_size=22)
    note = label("(no program yet)", 18, DIM).next_to(ch.headers[1], RIGHT, buff=0.25)
    return ch, note


def run_chart():
    return ProtocolChart(["OS @ run (kernel mode)", "Hardware", "Program (user mode)"], col_x=(-4.0, 0.0, 4.0),
                         top=2.3, bottom=-1.3, col_width=3.9, font_size=17, header_size=20)


RUN_ROWS_A = [(0, "allocate process-table entry"), (0, "allocate memory"), (0, "set base/bounds"),
              (0, "return-from-trap (into A)"), (1, "restore registers of A"), (1, "move to user mode"),
              (1, "jump to A's initial PC"), (2, "Process A runs"), (1, "translate VA, perform fetch"),
              (1, "load/store: check, translate")]


def readout(base="32 KB", bounds="16 KB"):
    rb = RegisterBank([("base", base), ("bounds", bounds)], cols=2, box_width=1.6, box_height=0.38, font_size=18)
    for v in rb.value_texts.values():
        v.set_z_index(1)  # highlight()/unhighlight() re-layer the box over its value
    return rb.move_to(P3(0, -2.35))


def build_s16_end(scene=None):
    ch = run_chart()
    finish_now(ch.draw())
    for col, t in RUN_ROWS_A:
        finish_now(ch.write_row(col, t))
    return ch, readout()


# ---------------------------------------------------------------------------
# S20 recap
# ---------------------------------------------------------------------------
RECAP = ("1. Address translation, on every reference", "2. Base and bounds: add, check",
         "3. Hardware support + OS jobs", "4. Protection: only its own space", "5. Cost: internal fragmentation")
RECAP_Y = (1.4, 0.6, -0.2, -1.0, -1.8)


def recap_icons():
    i1 = AddressChip("128")
    plus = VGroup(*[VGroup(Circle(radius=0.16).set_stroke(CPU_COLOR, 3), Text(s, font_size=20, color=CPU_COLOR, weight=BOLD))
                    for s in "+<"]).arrange(RIGHT, buff=0.15)
    for g in plus:
        g[1].move_to(g[0])
    mm = RoundedRectangle(width=0.8, height=0.5, corner_radius=0.08).set_stroke(DIM, 2)
    mm = VGroup(mm, label("MMU", 14, TEXT).move_to(mm))
    lock = Padlock(size=0.3)
    h = hatch_rect(0.5, 0.5, color=DIM, spacing=0.1, fill=BG)
    hs = VGroup(h, Rectangle(width=0.5, height=0.5).set_stroke(CORAL, 2))
    icons = VGroup(i1, plus, mm, lock, hs)
    for ic, y in zip(icons, RECAP_Y):
        ic.move_to(P3(4.0, y))
    return icons


def build_recap():
    head = Text("Recap", font_size=34, color=VIRT).move_to(P3(-3.6, 2.2))
    lines = VGroup(*[Text(t, font_size=24) for t in RECAP])
    for l, y in zip(lines, RECAP_Y):
        l.move_to(P3(-5.0, y), aligned_edge=LEFT)
    return head, lines, recap_icons()
