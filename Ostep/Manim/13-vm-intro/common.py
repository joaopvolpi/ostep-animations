"""Episode 13 (The Abstraction: Address Spaces): constants, builders and the scene base."""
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
from ostep_lib.props.p04_queue import Queue  # noqa: E402
from ostep_lib.characters.base import mix  # noqa: E402

COL = {"A": PROCESS_COLORS[0], "B": PROCESS_COLORS[1], "C": PROCESS_COLORS[2]}
GREEN_OK = "#8BE07A"
RED = "#E5534B"
BADGE_TEXT = "13 · Address Spaces"
CRUX_Q = "How do you virtualize memory?"
CRUX_SUB = ("How can the OS build a private, potentially large address space for many running "
            "processes, all sharing one physical memory?")


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def proc(name, expr="ready", scale=1.0):
    p = Process(expr, color=COL[name], label=None)
    if scale != 1.0:
        p.scale(scale)
    return p


def feet_to(mob, point):
    place_on(mob, np.array(point, dtype=float))
    return mob


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def hop_mover(mob, bottom_point, run_time=0.6):
    tgt = np.array(bottom_point, dtype=float) + (mob.get_center() - mob.get_bottom())
    return hop_to(mob, tgt, anchor="center", squash=0, run_time=run_time)


class Ep13Scene(NarratedScene):
    def setup(self):
        super().setup()
        self.terms = TermHighlight(accent=VIRT)

    def world(self, stu="neutral", prof="neutral", mode="corner", badge=True, hosts=True, strip=False):
        if badge:
            self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
            self.add(self.badge)
        if strip:
            self.strip = crux_card().strip()
            self.add(self.strip)
        if hosts:
            self.stu, self.prof = host_pair(mode, stu, prof)
            self.add(self.stu, self.prof)
            return self.stu, self.prof
        return None, None

    def solid(self, *mems):
        """A memory column's cells and labels touch each other by design."""
        for m in mems:
            self.allow_overlap(m, m, "parts of one memory column")


def crux_card():
    return CruxCard(CRUX_Q, CRUX_SUB, accent=VIRT, width=10.0, question_size=34, subtitle_size=24)


# ---------------------------------------------------------------------------
# S01 / S18 terminal
# ---------------------------------------------------------------------------
VA_SRC = """#include <stdio.h>
#include <stdlib.h>
int main(int argc, char *argv[]) {
    printf("location of code : %p\\n", main);
    printf("location of heap : %p\\n", malloc(100e6));
    int x = 3;
    printf("location of stack: %p\\n", &x);
    return x;
}"""
VA_LINES = ("location of code : 0x1095afe50", "location of heap : 0x1096008c0", "location of stack: 0x7fff691aea64")
TERM_AT = P3(0, 0.4)


def build_terminal(at=TERM_AT):
    term = Terminal(width=7.6, height=2.4, font_size=22, prompt="$").move_to(at)
    finish_now(term.type("./va"))
    lines = []
    for t in VA_LINES:
        finish_now(term.print(t))
        lines.append(term.last_line())
    return term, lines


def hex_box(line, text):
    """(left, right) x of the hex number at the end of a terminal line."""
    frac = len(text.split(": ")[1]) / len(text)
    r = line.get_right()[0]
    return r - line.width * frac, r


def crack(line, text):
    x0, x1 = hex_box(line, text)
    y = line.get_y()
    xs = np.linspace(x0 - 0.05, x1 + 0.05, 5)
    pts = [P3(x, y + (0.12 if i % 2 else -0.12)) for i, x in enumerate(xs)]
    return VMobject().set_points_as_corners(pts).set_stroke(KERNEL_COLOR, 4)


def stamp(text, color=KERNEL_COLOR, size=40, angle=-8 * DEGREES):
    t = Text(text, font_size=size, color=color, weight=BOLD)
    box = RoundedRectangle(width=t.width + 0.35, height=t.height + 0.25, corner_radius=0.08).set_fill(BG, 0.85).set_stroke(color, 4)
    g = VGroup(box, t.move_to(box))
    g.rotate(angle)
    return g


def build_s01_end():
    term, lines = build_terminal()
    cracks = VGroup(*[crack(l, t) for l, t in zip(lines, VA_LINES)])
    st = stamp("FICTION").move_to(term.get_right() + LEFT * 1.4 + DOWN * 0.15)
    return term, lines, cracks, st


# ---------------------------------------------------------------------------
# S03 early column
# ---------------------------------------------------------------------------
EARLY_AT = P3(-2.0, 0.2)
A3_FEET = P3(2.2, -0.6)
TAG_AT = P3(2.2, 1.6)


def early_column(filled=True):
    m = Memory(regions=[("OS", 1), ("Current program", 5)], width=2.2, height=4.0,
               addresses=["0KB", "64KB"], font_size=22).move_to(EARLY_AT)
    mx = Text("max", font=MONO_FONT, font_size=18, color=DIM)
    mx.next_to(m.cells[1].get_corner(DL), LEFT, buff=0.1).align_to(m.cells[1], DOWN).shift(UP * 0.04)
    m.addresses.add(mx)
    m.add(mx)
    m.max_label = mx
    if filled:
        m.cells[0].set_fill(KERNEL_COLOR, 0.85)
        m.cells[1].set_fill(COL["A"], 0.45)
    return m


def price_tag():
    t = Text("$$$$$$", font_size=30, color=BG, weight=BOLD)
    box = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.25, corner_radius=0.1).set_fill(CPU_COLOR, 1).set_stroke(outline_of(CPU_COLOR), 3)
    hole = Circle(radius=0.06).set_fill(BG, 1).set_stroke(width=0).move_to(box.get_left() + RIGHT * 0.15)
    return VGroup(box, t.move_to(box).shift(RIGHT * 0.08), hole).move_to(TAG_AT)


def build_s03_end():
    col = early_column()
    a = proc("A", "blocked", 0.8)
    feet_to(a, A3_FEET)
    arrow = Arrow(a.get_left() + LEFT * 0.05, col.cells[1].get_right() + RIGHT * 0.05, buff=0.05,
                  stroke_width=5, tip_length=0.2).set_color(COL["A"])
    return col, a, arrow, price_tag()


# ---------------------------------------------------------------------------
# S04 multiprogramming
# ---------------------------------------------------------------------------
CPU4_AT = P3(-1.0, 1.0)
Q4_AT = P3(-1.0, -1.1)
BLOCK_FEET = P3(2.6, 0.0)
CLOCK4_AT = P3(2.6, 1.3)


def cpu4():
    return CPU(size=1.2).move_to(CPU4_AT)


def queue4():
    return Queue(label="Ready", center=tuple(Q4_AT), slots=2, spacing=1.0, mover=hop_mover)


def blocked_tray():
    clk = ClockIcon(radius=0.3).move_to(CLOCK4_AT)
    lab = label("blocked", 20, DIM).next_to(clk, RIGHT, buff=0.15)
    return VGroup(clk, lab)


def mini_memory():
    m = Memory(cells=3, width=0.6, height=1.2, addresses=False).move_to(P3(-4.0, 1.0))
    bang = Text("!", font_size=48, color=RED, weight=BOLD).next_to(m, RIGHT, buff=0.15)
    return VGroup(m, bang)


def build_s04_end():
    cpu = cpu4()
    q = queue4()
    b = proc("B", "running", 0.6)
    feet_to(b, cpu.slot_point())
    c = proc("C", "ready", 0.6)
    q.place(c)
    a = proc("A", "blocked", 0.6)
    feet_to(a, BLOCK_FEET)
    return cpu, q, b, c, a, blocked_tray(), mini_memory()


# ---------------------------------------------------------------------------
# S05 desktops
# ---------------------------------------------------------------------------
DESK_X = (-2.6, 0.0, 2.6)


def desk(x):
    d = desktop_icon(1.2).move_to(P3(x, 0.4))
    t = tick_mark(0.3, GREEN_OK, 6).next_to(d, DOWN, buff=0.15)
    return VGroup(d, t)


def build_s05_end():
    return VGroup(*[desk(x) for x in DESK_X])


# ---------------------------------------------------------------------------
# S06 swap
# ---------------------------------------------------------------------------
MEM6_AT = P3(-3.0, 0.8)
CPU6_AT = P3(0.4, 1.3)
DISK6_AT = P3(3.4, -0.2)


def mem6():
    return Memory(cells=6, width=1.8, height=3.0, addresses=False).move_to(MEM6_AT)


def cpu6():
    return CPU(size=1.0).move_to(CPU6_AT)


def disk6():
    return Disk(label="disk").move_to(DISK6_AT)


def idle_clock(cpu):
    return ClockIcon(radius=0.25).next_to(cpu, RIGHT, buff=0.3)


def build_s06_end(stu):
    m = mem6()
    for i in range(3):
        m.cells[i].set_fill(COL["B"], 0.6)
    cpu = cpu6()
    b = proc("B", "blocked", 0.5)
    feet_to(b, cpu.slot_point())
    VGroup(cpu, b).set_opacity(0.35)
    clk = idle_clock(cpu)
    d = disk6()
    bubble = stu.get_bubble("Just leave them there!", kind="speech")
    return m, cpu, b, clk, d, bubble


# ---------------------------------------------------------------------------
# S07 / S08 PHYS512 + CPU + queue
# ---------------------------------------------------------------------------
PHYS_AT = P3(-2.6, 0.1)
CPU7_AT = P3(2.4, 1.3)
Q7_AT = P3(2.4, -0.8)


def phys7(filled=True):
    return physical_512kb(filled=filled).move_to(PHYS_AT)


def build_s07_stage():
    cpu = CPU(size=1.0).move_to(CPU7_AT)
    q = Queue(label="Ready", center=tuple(Q7_AT), slots=3, spacing=0.9, mover=hop_mover)
    a = proc("A", "running", 0.55)
    feet_to(a, cpu.slot_point())
    b, c = proc("B", "ready", 0.55), proc("C", "ready", 0.55)
    q.place(b, c)
    return cpu, q, a, b, c


def slice_locks(phys):
    """Padlocks on the right edge at the borders around A, B, C (and the OS)."""
    x = phys.cells[0].get_right()[0] + 0.25
    ys = []
    for i in (2, 3, 4, 5, 6):          # tops of C, B, free, A, last free
        ys.append(phys.cells[i].get_top()[1])
    locks = VGroup(*[Padlock(size=0.26).move_to(P3(x, y)) for y in ys])
    os_lock = Padlock(size=0.26).move_to(P3(x, phys.cells[1].get_top()[1]))
    return locks, os_lock


# ---------------------------------------------------------------------------
# AS16 reveal states (S09-S11)
# ---------------------------------------------------------------------------
AS_AT = P3(0, 0.1)


def as16(stage=2, at=AS_AT, owner=True):
    """stage 0: outline only; 1: S09 end (code + 0KB/1KB/16KB); 2: complete."""
    a = address_space_16kb(owner_color=COL["A"] if owner else None).move_to(at)
    a.orig_fill = [(c.get_fill_color(), c.get_fill_opacity()) for c in a.cells]
    if stage >= 2:
        return a
    for i, c in enumerate(a.cells):
        if not (stage >= 1 and i == 0):
            c.set_fill(BG, 1)
    for i, t in enumerate(a.texts):
        if not (stage >= 1 and i == 0):
            t.set_opacity(0)
    for i, ad in enumerate(a.addresses):
        if not (stage >= 1 and i in (0, 1, 4)):
            ad.set_opacity(0)
    a.hatch.set_opacity(0)
    a.brk.set_opacity(0)
    a.free_plate.set_opacity(0)
    return a


def reveal_region(a, i):
    col, op = a.orig_fill[i]
    return AnimationGroup(a.cells[i].animate.set_fill(col, op), a.texts[i].animate.set_opacity(1))


def reveal_free(a):
    return AnimationGroup(a.hatch[0].animate.set_fill(opacity=1), a.hatch[1].animate.set_stroke(opacity=0.45),
                          a.brk[0].animate.set_fill(opacity=1), *[l.animate.set_stroke(opacity=1) for l in a.brk[1:]],
                          a.free_plate.animate.set_fill(opacity=1), a.texts[2].animate.set_opacity(1))


def glow(col, i, color=TEXT, **kw):
    """Flash one region/slice of a column without moving its cell above its own label."""
    i = col.index_of(i) if isinstance(i, str) else i
    parts = [col.cells[i], col.texts[i]]
    if isinstance(col, AddressSpace) and i == 2:
        parts += [col.hatch, col.brk, col.free_plate]
    return Indicate(VGroup(*parts), color=color, scale_factor=1.0, **kw)


def ring_around(col, color=TEXT, **kw):
    return Circumscribe(col.cells, color=color, buff=0.08, **kw)


def fixed_bracket(a):
    br = Brace(a.code, RIGHT, buff=0.08).set_color(DIM)
    t = label("fixed", 18, DIM).next_to(br, RIGHT, buff=0.08)
    return VGroup(br, t)


def build_s09_end():
    a = as16(1)
    p = proc("A", "ready", 0.7)
    feet_to(p, P3(-2.6, -0.8))
    return a, p, fixed_bracket(a)


CODE10_AT = P3(2.6, 0.9)
SRC10 = "int main() {\n  int x = 3;\n  int *p = malloc(4);\n}"


def code10():
    return CodeWalker(SRC10, font_size=18).move_to(CODE10_AT)


def var_box(text):
    sq = Square(0.36).set_fill(CPU_COLOR, 1).set_stroke(outline_of(CPU_COLOR), 2)
    return VGroup(sq, mono_text(text, 22, BG).move_to(sq))


def x_spot(a):
    return a.stack.get_center() + RIGHT * 0.58


def p_spot(a):
    return a.heap.get_center() + RIGHT * 0.58


def build_s10_end():
    a = as16(2, at=P3(-1.6, 0.1))
    cw = code10()
    bar = cw.add_bar(CPU_COLOR, line=3)
    x = var_box("x").move_to(x_spot(a))
    p = var_box("p").move_to(p_spot(a))
    return a, cw, bar, x, p


GROW = 0.35


def build_s11_end():
    a = as16(2)
    finish_now(a.grow_heap(GROW))
    finish_now(a.grow_stack(GROW))
    return a, a.region_arrows()


# ---------------------------------------------------------------------------
# S13 translation
# ---------------------------------------------------------------------------
AS13_AT = P3(-3.6, -0.1)
PH13_AT = P3(3.4, -0.1)
CPU13_AT = P3(0, 1.3)
GEAR13_AT = P3(0, -0.6)


def as13():
    a = as16(2)
    finish_now(a.grow_heap(GROW))
    finish_now(a.grow_stack(GROW))
    return a.scale(0.8).move_to(AS13_AT)


def build_s13_stage():
    a = as13()
    ph = physical_512kb(scale=0.8).move_to(PH13_AT)
    cpu = CPU(size=0.8).move_to(CPU13_AT)
    pa = proc("A", "running", 0.4)
    feet_to(pa, cpu.slot_point())
    ld = mono_text("load 0", 22, TEXT).next_to(cpu, DOWN, buff=0.2)
    return a, ph, cpu, pa, ld


def load_arrow(ld, a):
    return Arrow(ld.get_left() + LEFT * 0.05, a.code.get_right() + RIGHT * 0.05 + UP * 0.1, buff=0.05,
                 stroke_width=4, tip_length=0.18).set_color(COL["A"])


def translation_arrow(a, ph, gears):
    s1 = Line(a.code.get_right() + RIGHT * 0.05 + DOWN * 0.1, gears.get_left() + LEFT * 0.02).set_stroke(COL["A"], 4)
    s2 = Arrow(gears.get_right() + RIGHT * 0.02, ph.slice_of("A").get_left() + LEFT * 0.05, buff=0,
               stroke_width=4, tip_length=0.18).set_color(COL["A"])
    return VGroup(s1, s2)


def build_s13_end():
    a, ph, cpu, pa, ld = build_s13_stage()
    la = load_arrow(ld, a)
    gears = GearPair(radius=0.6).scale(0.5).move_to(GEAR13_AT)
    tr = translation_arrow(a, ph, gears)
    return a, ph, cpu, pa, ld, la, gears, tr


# ---------------------------------------------------------------------------
# S15-S17 goal rings
# ---------------------------------------------------------------------------
RING_X = (-1.6, 0.0, 1.6)
RING_Y = -2.0
GOALS = ("transparency", "efficiency", "protection")


def ring(i):
    return Circle(radius=0.32).set_stroke(DIM, 3).set_fill(BG, 1).move_to(P3(RING_X[i], RING_Y))


def ring_icon(i):
    at = P3(RING_X[i], RING_Y)
    if i == 0:
        return EyeIcon(0.36, opened=False).move_to(at)
    if i == 1:
        g = SpeedGauge(value=0.9, width=0.4, height=0.1, font_size=1)
        g.remove(g.label)
        return VGroup(g.track, g.bar).move_to(at)
    return Padlock(size=0.26).move_to(at)


def ring_label(i):
    return label(GOALS[i], 18, DIM).move_to(P3(RING_X[i], RING_Y - 0.6))


def ring_tick(i):
    return tick_mark(0.22, GREEN_OK, 5).move_to(P3(RING_X[i] + 0.3, RING_Y + 0.28))


def build_rings(done):
    """Rings with goals 0..done-1 complete (icon, label, tick)."""
    g = VGroup(*[ring(i) for i in range(3)])
    extra = VGroup()
    for i in range(done):
        extra.add(ring_icon(i), ring_label(i), ring_tick(i))
    return g, extra


A15_FEET = P3(-2.6, -0.6)
PANE_AT = P3(-1.2, 0.3)
PH15_AT = P3(2.4, 0.4)


def pane15(level=1.0):
    p = glass_pane(width=0.3, height=2.2)
    for m in p.family_members_with_points():
        m.set_fill(opacity=m.get_fill_opacity() * level).set_stroke(opacity=m.get_stroke_opacity() * level)
    return p.move_to(PANE_AT)


def phys15(filled=False):
    ph = physical_512kb(filled=True, addresses=False, scale=0.55).move_to(PH15_AT)
    if not filled:
        for n in "ABC":
            i = ph.names.index(n)
            ph.cells[i].set_fill(mix(MEM_COLOR, BG, 1 - 0.18), 1)
            ph.texts[i].set_opacity(0)
    return ph


def build_s15_end():
    a = proc("A", "running", 0.9)
    feet_to(a, A15_FEET)
    pane = pane15(0.05)
    return a, pane, phys15(True)


COCOON_X = (-2.4, 0.0, 2.4)


def cocoon(name, x):
    fr = RoundedRectangle(width=1.4, height=1.9, corner_radius=0.3).set_fill(COL[name], 0.08).set_stroke(COL[name], 4).move_to(P3(x, 0.7))
    p = proc(name, "ready", 0.55)
    feet_to(p, P3(x, 0.05))
    g = VGroup(fr, p)
    g.frame, g.proc = fr, p
    return g


def os_block():
    r = Rectangle(width=6.2, height=0.4).set_fill(KERNEL_COLOR, 0.85).set_stroke(outline_of(KERNEL_COLOR), 2).move_to(P3(0, -0.75))
    return VGroup(r, label("OS", 20, WHITE).move_to(r))


def build_s17_end():
    cs = VGroup(*[cocoon(n, x) for n, x in zip("ABC", COCOON_X)])
    for c in cs:
        c.frame.set_stroke(width=7)
    cs[0].proc.set_expression("zombie")
    return cs, os_block()


# ---------------------------------------------------------------------------
# S18 / S19
# ---------------------------------------------------------------------------
TERM18_AT = P3(-2.6, 0.6)
AS18_AT = P3(3.2, 0.0)


def build_s18_stage():
    term, lines = build_terminal()
    grp = VGroup(term)
    grp.scale(0.7).move_to(TERM18_AT)
    a = address_space_16kb(addresses=False).scale(0.85).move_to(AS18_AT)
    arrows = VGroup()
    for line, reg in zip(lines, (a.code, a.heap, a.stack)):
        arrows.add(Arrow(line.get_right() + RIGHT * 0.1, reg.get_left() + LEFT * 0.05, buff=0.05,
                         stroke_width=3, tip_length=0.15).set_color(TEXT))
    stamps = VGroup()
    for line, t in zip(lines, VA_LINES):
        x0, x1 = hex_box(line, t)
        stamps.add(stamp("virtual", USER_COLOR, 18, angle=-6 * DEGREES).move_to(P3((x0 + x1) / 2, line.get_y())))
    return term, lines, a, arrows, stamps


RECAP_LINES = ("1. Early: one program, nothing hidden", "2. Sharing → protection problem",
               "3. Address space: code, heap, stack", "4. Virtual 0 → physical 320KB",
               "5. Goals: transparent, efficient, protected")
RECAP_Y = (1.4, 0.6, -0.2, -1.0, -1.8)


def recap_icons():
    ec = early_column().scale(0.14)
    ec.remove(ec.addresses)
    for t in ec.texts:
        t.set_opacity(0)
    lock = Padlock(size=0.3)
    mini = address_space_16kb(addresses=False, width=1.6, height=4.4).scale(0.15)
    for t in mini.texts:
        t.set_opacity(0)
    arr = VGroup(mono_text("0", 18), Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, stroke_width=3, tip_length=0.12).set_color(COL["A"]),
                 mono_text("320KB", 18)).arrange(RIGHT, buff=0.08)
    rings = VGroup(*[Circle(radius=0.12).set_stroke(GREEN_OK, 3) for _ in range(3)]).arrange(RIGHT, buff=0.1)
    icons = VGroup(ec, lock, mini, arr, rings)
    for ic, y in zip(icons, RECAP_Y):
        ic.move_to(P3(3.9, y))
    return icons


def build_recap():
    head = Text("Takeaways", font_size=34, color=VIRT).move_to(P3(-3.2, 2.2))
    lines = VGroup(*[Text(t, font_size=26, color=TEXT) for t in RECAP_LINES])
    for l, y in zip(lines, RECAP_Y):
        l.move_to(P3(-4.6, y), aligned_edge=LEFT)
    return head, lines, recap_icons()
