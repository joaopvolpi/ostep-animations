import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

KEYS = ("code", "heap", "stack")


def pcb(name, color, vals=None):
    f = [(k, f"{b}/{s}" if vals else "") for k, (b, s) in zip(KEYS, vals or [("", "")] * 3)]
    return PCBCard(name, color, f, width=2.2, height=1.2, cols=1, font_size=16, header_width=0.45, title_font=24)


class S12OS(Ep16Scene):
    def construct(self):
        stu, prof = self.world("excited", "explaining")
        p = phys(with26=True)
        self.add(p)
        self.solid(p)
        t = table(4)
        lab = label("segment registers (MMU)", 16, DIM).next_to(t.cell(0, ""), UP, buff=0.12, aligned_edge=LEFT)
        pa = pcb("A", CORAL).move_to(P3(-4.4, 1.45))
        pb = pcb("B", MINT, VALS_B).move_to(P3(-2.0, 1.45))
        self.solid(t, pa, pb)
        # S12.1
        self.say("So that's the hardware. What new work falls on the OS? First, an old friend: the context switch.",
                 late(0.5, FadeIn(VGroup(t, lab))), late(1.5, FadeIn(pa)), late(1.9, FadeIn(pb)))
        # S12.2: save A
        with self.narrate("Each process has its own segment registers, so the OS saves them in the process structure when it stops a process,"):
            self.wait(1.2)
            cps = []
            for r, k in enumerate(KEYS, start=1):
                c = VGroup(t.value(r, "Base").copy(), t.value(r, "Size").copy())
                self.mover(c)
                cps.append((c, k))
            self.add(*[c for c, _ in cps])
            self.play(*[c.animate.scale(0.7).move_to(pa.field(k)) for c, k in cps], run_time=1.0)
            self.play(*[FadeOut(c) for c, _ in cps], *[pa.set_field(k, f"{b}/{s}") for k, (b, s) in zip(KEYS, VALS_A)], run_time=0.5)
        # S12.3: restore B, then A again
        blocks = VGroup(p.block_in("free", 0.12, 0.38, MINT, nth=0), p.block_in("free", 0.55, 0.9, MINT, nth=0),
                        p.block_in("free", 0.7, 0.88, MINT, nth=2))
        self.allow_overlap(blocks, p, "B's segments sit in free physical memory")
        a_regions = VGroup(*[VGroup(p.region(n), p.text_of(n)) for n in KEYS])

        def load(src_card, vals):
            cps = []
            for r, k in enumerate(KEYS, start=1):
                c = src_card.field(k).copy()
                self.mover(c)
                cps.append((c, r))
            self.add(*[c for c, _ in cps])
            self.play(*[c.animate.move_to(t.cell(r, "Base").get_right()) for c, r in cps], run_time=0.9)
            anims = [FadeOut(c) for c, _ in cps]
            for r, (b, s) in enumerate(vals, start=1):
                anims += [t.set_cell(r, "Base", b), t.set_cell(r, "Size", s)]
            self.play(*anims, run_time=0.5)

        with self.narrate("and restores them before it runs again."):
            load(pb, VALS_B)
            self.play(a_regions.animate.set_opacity(0.35), FadeIn(blocks), run_time=0.6)
            self.wait(0.6)
            load(pa, VALS_A)
            self.play(a_regions.animate.set_opacity(1), FadeOut(blocks), run_time=0.6)
        # S12.4: malloc -> sbrk
        mal = AddressChip("malloc()", color=CORAL).move_to(P3(0.9, 1.95))
        sb = AddressChip("sbrk(1K)", color=KERNEL_COLOR).move_to(P3(0.9, 0.95))
        arr = Arrow(mal.get_bottom(), sb.get_top(), buff=0.08, stroke_width=3, tip_length=0.14).set_color(DIM)
        self.mover(sb)
        with self.narrate("Second, segments can grow. A program calls malloc. Usually the heap has room. If not, the allocation library "
                          "makes a system call to grow the heap, the traditional UNIX sbrk."):
            self.wait(1.4)
            self.play(FadeIn(mal, scale=0.7), run_time=0.4)
            self.wait(4.0)
            self.play(GrowArrow(arr), FadeIn(sb, scale=0.7), run_time=0.6)
            self.wait(0.8)
            self.play(sb.animate.move_to(p.region("OS").get_center()), run_time=0.8)
            self.play(FadeOut(sb), Indicate(VGroup(p.region("OS"), p.text_of("OS")), color=TEXT, scale_factor=1.05), run_time=0.6)
        # S12.5
        tk = tick_mark(0.3).next_to(mal, RIGHT, buff=0.15)
        no = VGroup(label("or: no", 15, DIM), x_mark(0.22)).arrange(RIGHT, buff=0.1).next_to(arr, RIGHT, buff=0.3)
        with self.narrate("The OS updates the segment's size register, and the library carries on. Or the OS says no: there's no "
                          "physical memory left, or this process already has too much."):
            self.play(t.set_cell(2, "Size", "4K"), p.grow_region("heap", HEAP_GROW), run_time=0.9)
            self.play(FadeIn(tk, scale=0.6), run_time=0.3)
            self.wait(1.6)
            self.play(FadeIn(no), run_time=0.4)
            self.wait(2.2)
            self.play(FadeOut(no), run_time=0.4)
        # S12.6
        self.say("sbrk! The thing you told me never to call myself.", stu.change("curious"))
        # S12.7
        with self.narrate("The very same. Now you see what it really does: it moves a segment's bounds."):
            self.play(prof.change("happy"), run_time=0.6)
            self.play(Indicate(t.value(2, "Size"), color=CPU_COLOR, scale_factor=1.4), run_time=0.8)
            self.wait(1.6)
            self.play(FadeOut(VGroup(t, lab, pa, pb, mal, arr, tk)), run_time=0.6)
