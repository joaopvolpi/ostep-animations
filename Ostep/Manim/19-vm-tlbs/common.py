"""Episode 19 (Paging: Faster Translations, TLBs): constants, builders and the scene base."""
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

CORAL, MINT, GOLD = PROCESS_COLORS[0], PROCESS_COLORS[1], PROCESS_COLORS[2]
HIT, MISS = TLB_HIT, TLB_MISS
BADGE_TEXT = "19 · TLBs"

CRUX1_Q = "How can we speed up address translation?"
CRUX1_SUB = ("How can we avoid the extra memory reference that paging seems to require? "
             "What hardware support is required? What OS involvement is needed?")
CRUX2_Q = "How to manage TLB contents on a context switch?"
CRUX2_SUB = ("When context-switching between processes, the translations in the TLB for the last process "
             "are not meaningful to the about-to-be-run process. What should the hardware or OS do in order "
             "to solve this problem?")
CRUX3_Q = "How to design TLB replacement policy?"
CRUX3_SUB = ("Which TLB entry should be replaced when we add a new TLB entry? The goal, of course, being to "
             "minimize the miss rate, or increase hit rate, and thus improve performance.")
CRUX = {1: (CRUX1_Q, CRUX1_SUB), 2: (CRUX2_Q, CRUX2_SUB), 3: (CRUX3_Q, CRUX3_SUB)}


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def crux_card(k=1):
    q, sub = CRUX[k]
    return CruxCard(q, sub, accent=VIRT, width=10.4, question_size=30 if k == 1 else 32, subtitle_size=22)


def crux_strip(k=1):
    return crux_card(k).strip()


def finish_strip(scene, card, k):
    scene.remove(*card.get_family())
    s = crux_strip(k)
    scene.add(s)
    scene.strip = s
    return s


def proc(color, expr="ready", scale=0.6, name=None):
    p = Process(expr, color=color, label=name)
    p.scale(scale)
    return p


class Ep19Scene(NarratedScene):
    def setup(self):
        super().setup()
        self.terms = TermHighlight(accent=VIRT)
        self.strip = None

    def world(self, stu="neutral", prof="neutral", mode="corner", badge=True, strip=1):
        if badge:
            self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
            self.add(self.badge)
        if strip:
            self.strip = crux_strip(strip)
            self.add(self.strip)
        self.stu, self.prof = host_pair(mode, stu, prof)
        self.add(self.stu, self.prof)
        return self.stu, self.prof

    def solid(self, *mobs):
        for m in mobs:
            self.allow_overlap(m, m, "parts of one prop touch by design")

    def mover(self, *mobs):
        for m in mobs:
            self.allow_overlap(m, None, "a moving chip/marker passes over the diagram")


# ---------------------------------------------------------------------------
# TLB builders
# ---------------------------------------------------------------------------
TLB4_ROWS = [("6", "3"), ("7", "6"), ("8", "5"), ("9", "2")]


def tlb4(rows=(), font_size=20):
    t = TLBTable(4, ("VPN", "PFN"), col_widths=(0.85, 0.85), row_h=0.34, font_size=font_size)
    for i, r in enumerate(rows):
        t.set_row_now(i, r)
    return t


# S11: the grown TLB
T8_AT = P3(-1.8, 0.6)
T8_COLS = ("VPN", "PFN", "valid", "prot")
T8_W = (1.0, 1.2, 1.0, 1.2)
T8_PROT = ("r-x", "rw-", "rw-", "rw-")


def tlb8(prot=True):
    t = TLBTable(8, T8_COLS, col_widths=T8_W, row_h=0.3, font_size=18)
    for i in range(8):
        if i < 4:
            v, p = TLB4_ROWS[i]
            t.set_row_now(i, [v, p, "1", T8_PROT[i] if prot else None])
        else:
            t.set_row_now(i, [None, None, "0", None], colors={2: DIM})
    t.move_to(T8_AT)
    return t


def dots_column(t):
    """A dashed empty column right of the table: 'more bits to come'."""
    h = t.frame.height
    r = DashedVMobject(Rectangle(width=0.6, height=h), num_dashes=30).set_stroke(DIM, 1.5)
    r.next_to(t.frame, RIGHT, buff=0)
    d = label("…", 22, DIM).move_to(r)
    return VGroup(r, d)


# S12 / S13: the book's table
BOOK_AT = P3(0.6, 0.8)
BOOK_COLS = ("VPN", "PFN", "valid", "prot")
BOOK_W = (1.0, 1.2, 1.0, 1.2)
ASID_W = BOOK_W + (0.9,)


def book_tlb(asid=False):
    cols = BOOK_COLS + (("ASID",) if asid else ())
    w = ASID_W if asid else BOOK_W
    t = TLBTable(4, cols, col_widths=w, row_h=0.42, font_size=20)
    for i in range(4):
        t.set_row_now(i, ["—", "—", "0", "—"] + (["—"] if asid else []), colors={0: DIM, 1: DIM, 2: DIM, 3: DIM, 4: DIM})
    left = BOOK_AT[0] - sum(BOOK_W) / 2
    t.move_to(P3(left + sum(w) / 2, BOOK_AT[1]))
    return t


def book_rows_conflict(t):
    t.set_row_now(0, ["10", "100", "1", "rwx"], tint=CORAL)
    t.set_row_now(2, ["10", "170", "1", "rwx"], tint=MINT)
    return t


P1_AT, P2_AT = P3(-4.4, 1.3), P3(-4.4, -0.4)


def s12_end():
    t = book_rows_conflict(book_tlb())
    finish_now(t.flush())
    p1 = proc(CORAL, "ready", name="P1").move_to(P1_AT)
    p2 = proc(MINT, "running", name="P2").move_to(P2_AT)
    strip = HitMissStrip(6, indices=False).move_to(P3(0.6, -1.1))
    strip.stamp_all([False] * 6)
    return t, p1, p2, strip


def recap_items():
    lines = ["1. TLB: a cache of translations",
             "2. Hit: one trip. Miss: walk, insert, retry",
             "3. Spatial + temporal locality",
             "4. Miss handled by hardware or OS",
             "5. Flush or ASIDs; LRU or random"]
    ys = (1.45, 0.75, 0.05, -0.65, -1.35)
    head = label("Recap", 34, VIRT, weight=BOLD).move_to(P3(-3.6, 2.15))
    texts = VGroup(*[label(s, 22).move_to(P3(-4.6, y), aligned_edge=LEFT) for s, y in zip(lines, ys)])
    for tx, y in zip(texts, ys):
        tx.set_y(y)
    # icons
    mini = tlb4([("6", "3"), ("7", "6")], font_size=12)
    mini.remove(mini.title)
    mini.scale(0.45)
    pair = VGroup(Square(0.26).set_fill(HIT, 0.9).set_stroke(width=0), Square(0.26).set_fill(MISS, 0.9).set_stroke(width=0)).arrange(RIGHT, buff=0.08)
    grid = VGroup(*[Rectangle(width=0.7, height=0.1).set_stroke(DIM, 1) for _ in range(4)]).arrange(DOWN, buff=0)
    for k in (1, 2):
        grid[k].set_fill(GOLD, 0.7)
    flag = exception_flag(height=0.45)
    tags = VGroup(*[VGroup(RoundedRectangle(width=0.32, height=0.28, corner_radius=0.06).set_fill(c, 1).set_stroke(width=0),
                           label(n, 16, BG, weight=BOLD)) for c, n in ((CORAL, "1"), (MINT, "2"))])
    for tg in tags:
        tg[1].move_to(tg[0])
    tags.arrange(RIGHT, buff=0.1)
    icons = VGroup(mini, pair, grid, flag, tags)
    for ic, y in zip(icons, ys):
        ic.move_to(P3(4.0, y))
    return head, texts, icons


# ---------------------------------------------------------------------------
# The translation stage (CPU -> MMU with TLB -> paged physical memory)
# ---------------------------------------------------------------------------
CPU_AT = P3(-4.6, 1.1)
BOX_AT = P3(-0.7, 1.0)
MEM_AT = P3(4.2, 0.3)
COUNTER_AT = P3(-0.7, -1.45)
DATA_FRAMES = (2, 3, 5, 6)


def phys_mem(width=1.5, frame_h=0.42):
    m = PagedPhysMem(n_frames=8, frame_bytes=16, width=width, frame_h=frame_h, reserved={0: "page table"},
                     addresses=False, frame_labels=True)
    for i in DATA_FRAMES:
        m.place_now(i, "", CORAL)
    return m


def stage(rows=(), cpu_label="CPU"):
    cpu = CPU(size=0.9, label=cpu_label).move_to(CPU_AT)
    tlb = tlb4(rows)
    box = TLBBox(tlb).move_to(BOX_AT)
    mem = phys_mem().move_to(MEM_AT)
    return cpu, box, mem


def cpu_out(cpu):
    return cpu.get_right() + RIGHT * 0.55


def counter(n=0):
    c = TripCounter(n)
    c.move_to(COUNTER_AT + LEFT * 1.0, aligned_edge=LEFT)
    return c


def frame_flash(mem, i, color=MEM_COLOR, run_time=0.5):
    """Flash a frame's border (no z-order change, so its text stays on top)."""
    cell = mem.frame(i)
    c0, w0 = cell.get_stroke_color(), cell.get_stroke_width()

    def f(m, a):
        k = there_and_back(a)
        m.set_stroke(interpolate_color(ManimColor(c0), ManimColor(color), k), w0 + 4 * k)

    return UpdateFromAlphaFunc(mem, lambda m, a: f(cell, a), run_time=run_time)


def pte_pill(text):
    """A page-table entry copied out of the page-table frame."""
    t = mono_text(text, 18, TEXT)
    r = RoundedRectangle(width=t.width + 0.3, height=0.34, corner_radius=0.08).set_fill(mix(KERNEL_COLOR, BG, 0.6), 1).set_stroke(KERNEL_COLOR, 2)
    return VGroup(r, t.move_to(r))


def trip(scene, chip, box, mem, row, vpn, pfn, off="4", hit=True, rt=1.0, cnt=None):
    """A chip VPN|off goes CPU -> TLB; on a hit, the row flashes green, the chip becomes PFN|off
    and lands in frame ``pfn``.  (Misses are scripted in the scenes.)"""
    tlb = box.tlb
    scene.play(chip.animate.move_to(box.entry_point() + LEFT * 0.55), run_time=0.35 * rt)
    scene.play(tlb.flash_row(row, HIT, run_time=0.4 * rt), chip.retext(f"{pfn} | {off}", "physical", run_time=0.4 * rt))
    scene.play(chip.animate.move_to(box.exit_point() + RIGHT * 0.55), run_time=0.35 * rt)
    extra = [cnt.set(cnt.n + 1)] if cnt is not None else []
    scene.play(chip.animate.move_to(mem.frame_center(int(pfn))), *extra, run_time=0.4 * rt)
    scene.play(FadeOut(chip), frame_flash(mem, int(pfn), YELLOW), run_time=0.3 * rt)


# ---------------------------------------------------------------------------
# Figure 19.2: the array on 16-byte pages (S06-S08)
# ---------------------------------------------------------------------------
GRID_AT = P3(-2.2, 0.45)
GRID_W, GRID_H = 2.8, 0.23
TLB_RIGHT_AT = P3(2.6, 1.4)
STRIP_AT = P3(2.6, -0.5)


def array_grid():
    g = PagedAddressSpace(n_pages=16, page_bytes=16, color=CORAL, width=GRID_W, page_h=GRID_H, addresses=False,
                          numbers=True, page_labels=False)
    g.move_to(GRID_AT + LEFT * (g.get_center()[0] - g.outline.get_center()[0]))
    g.shift(GRID_AT - g.outline.get_center())
    head = label("VPN", 15, DIM).next_to(g.numbers_col, UP, buff=0.1)
    x0 = g.outline.get_left()[0]
    offs = VGroup(*[mono_text(str(o), 14, DIM).move_to(P3(x0 + GRID_W * o / 16, g.outline.get_bottom()[1] - 0.17))
                    for o in (0, 4, 8, 12, 16)])
    olab = label("offset", 15, DIM).next_to(offs, DOWN, buff=0.06)
    ticks = VGroup(*[DashedLine(P3(x0 + GRID_W * o / 16, g.outline.get_top()[1]), P3(x0 + GRID_W * o / 16, g.outline.get_bottom()[1]),
                                dash_length=0.05).set_stroke(DIM, 1, opacity=0.6) for o in (4, 8, 12)])
    return VGroup(g, ticks, head, offs, olab), g


def a_pos(g, i):
    b = 100 + 4 * i
    page, off = b // 16, b % 16
    x0 = g.outline.get_left()[0]
    return P3(x0 + GRID_W * (off + 2) / 16, g.page_center(page)[1]), page


def a_cell(i):
    r = Rectangle(width=GRID_W / 4 - 0.06, height=GRID_H - 0.05).set_fill(mix(GOLD, BG, 0.25), 1).set_stroke(GOLD, 1.5)
    t = mono_text(f"a[{i}]", 12, BG)
    return VGroup(r, t.move_to(r))


def array_cells(g):
    return VGroup(*[a_cell(i).move_to(a_pos(g, i)[0]) for i in range(10)])


def tlb_right(rows=()):
    return tlb4(rows).move_to(TLB_RIGHT_AT)


PATTERN = [False, True, True, False, True, True, True, False, True, True]
WALK_ROWS = {6: (0, ("6", "3")), 7: (1, ("7", "6")), 8: (2, ("8", "5"))}


def hm_strip():
    return HitMissStrip(10, cell=0.32).move_to(STRIP_AT)


def readout70():
    return MathTex(r"\frac{7}{10} = 70\%", font_size=34, color=TEXT).move_to(P3(2.6, -1.45))


def walked_state():
    fig, g = array_grid()
    cells = array_cells(g)
    tlb = tlb_right([("6", "3"), ("7", "6"), ("8", "5")])
    strip = hm_strip().stamp_all(PATTERN)
    return fig, g, cells, tlb, strip


# ---------------------------------------------------------------------------
# S09 / S10: who handles the miss
# ---------------------------------------------------------------------------
def cr3_cell(box, mem):
    r = Rectangle(width=1.3, height=0.4).set_fill(mix(KERNEL_COLOR, BG, 0.85), 1).set_stroke(KERNEL_COLOR, 2)
    t = mono_text("CR3", 18).move_to(r)
    cell = VGroup(r, t).move_to(P3(-0.7, -0.5))
    arrow = Arrow(r.get_right(), mem.frame(0).get_left() + DOWN * 0.05, buff=0.08, stroke_width=3,
                  max_tip_length_to_length_ratio=0.06).set_color(KERNEL_COLOR)
    return cell, arrow


def fixed_format_lock(mem):
    lock = Padlock(size=0.26).next_to(mem.frame(0), UP, buff=0.12).shift(LEFT * 0.35)
    t = label("fixed format", 15, DIM).next_to(lock, RIGHT, buff=0.08)
    return VGroup(lock, t)


def isa_tag(cpu, text="CISC"):
    return label(text, 20, CPU_COLOR).next_to(cpu, DOWN, buff=0.2)


def s09_end():
    cpu, box, mem = stage([("6", "3"), ("7", "6"), ("8", "5")], cpu_label="x86")
    tag = isa_tag(cpu)
    cell, arrow = cr3_cell(box, mem)
    lock = fixed_format_lock(mem)
    return cpu, box, mem, tag, cell, arrow, lock


def pulse_rect(owner, rect, color, peak=0.9, run_time=0.6):
    """Fill pulse of a part of a prop, animated on the prop so z-order is kept."""
    c0, o0 = rect.get_fill_color(), rect.get_fill_opacity()

    def f(m, a):
        k = there_and_back(a)
        rect.set_fill(interpolate_color(ManimColor(c0), ManimColor(color), k), o0 + (peak - o0) * k)

    return UpdateFromAlphaFunc(owner, f, run_time=run_time)
