import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def bar32():
    w = 3.4
    vw, ow = w * 20 / 32, w * 12 / 32
    v = Rectangle(width=vw, height=0.45).set_fill(mix(CORAL, BG, 0.55), 1).set_stroke(CORAL, 2)
    o = Rectangle(width=ow, height=0.45).set_fill(mix(OFFSET_TINT, BG, 0.65), 1).set_stroke(OFFSET_TINT, 2)
    VGroup(v, o).arrange(RIGHT, buff=0)
    vt = Text("20-bit VPN", font_size=16, color=TEXT).move_to(v)
    ot = Text("12-bit offset", font_size=15, color=TEXT).move_to(o)
    if ot.width > ow * 0.92:
        ot.scale_to_fit_width(ow * 0.92)
    g = VGroup(v, o, vt, ot).move_to(P3(-0.6, 1.8))
    return g


def tower(h=2.7, w=0.7):
    r = Rectangle(width=w, height=h).set_fill(mix(CORAL, BG, 0.45), 1).set_stroke(CORAL, 2)
    lines = VGroup()
    for k in range(1, 15):
        y = -h / 2 + k * h / 15
        lines.add(Line(P3(-w / 2, y), P3(w / 2, y)).set_stroke(BG, 1.2, opacity=max(0.15, 1 - k / 15)))
    return VGroup(r, lines)


class S08WhereTables(Ep18Scene):
    def construct(self):
        stu, prof = self.world("surprised", "explaining")
        m, t, va, pa, e, arr, tick = s07_end()
        self.solid(m, t, va, pa)
        self.allow_overlap(arr, m, "the arrow lands on frame 7")
        self.allow_overlap(tick, m, "the tick marks a byte inside frame 7")
        self.add(m, t, va, pa, e, arr, tick)
        # S08.1
        self.say("Our tiny table had four entries. Real ones are a different story.",
                 FadeOut(VGroup(va, pa, e, arr, tick)), late(1.2, Indicate(t, color=CORAL, scale_factor=1.04)))
        # S08.2
        bar = bar32()
        self.solid(bar)
        cap = label("32-bit address", 16, DIM).move_to(P3(-0.6, 1.3))
        with self.narrate("Take a typical thirty-two-bit address space with four-kilobyte pages. The offset needs twelve bits, "
                          "since four kilobytes is two to the twelve. That leaves twenty bits of VPN."):
            self.wait(1.4)
            self.play(FadeIn(cap), Create(bar[0]), Create(bar[1]), run_time=0.8)
            self.wait(1.6)
            self.play(FadeIn(bar[3]), Indicate(bar[1], color=YELLOW, scale_factor=1.0), run_time=0.8)
            self.wait(1.6)
            self.play(FadeIn(bar[2]), Indicate(bar[0], color=YELLOW, scale_factor=1.0), run_time=0.8)
        # S08.3
        tw = tower().move_to(P3(-1.6, -0.35))
        self.solid(tw)
        tl = label("about a million PTEs", 16, TEXT)
        tl.move_to(P3(-1.6 + 0.35 + 0.15 + tl.width / 2, 0.4))
        self.say("Twenty bits means two to the twenty translations: roughly a million, for each process.",
                 FadeOut(cap), GrowFromEdge(tw, DOWN, run_time=1.6), late(1.4, FadeIn(tl)))
        # S08.4
        zoom = VGroup(*[Square(0.3).set_fill(CARD_FILL, 1).set_stroke(CORAL, 1.5) for _ in range(4)]).arrange(RIGHT, buff=0)
        zlab = label("4 bytes", 14, DIM).next_to(zoom, DOWN, buff=0.06)
        zg = VGroup(zoom, zlab).move_to(P3(-0.15, -0.6))
        self.solid(zg)
        tl2 = label("× 4 bytes = 4 MB", 20, TEXT)
        tl2.move_to(P3(-1.6 + 0.35 + 0.15 + tl2.width / 2, 0.4))
        with self.narrate("Each page-table entry, or PTE, needs about four bytes for the frame number plus some useful extras. "
                          "A million times four bytes: four megabytes per page table."):
            self.play(self.terms.note("page-table entry"), run_time=0.8)
            src = tw[0].get_center() + DOWN * 0.9
            self.play(FadeIn(zg, scale=0.3, target_position=src), run_time=0.8)
            self.wait(2.2)
            self.play(FadeOut(zg, scale=0.3, target_position=src), run_time=0.6)
            self.play(ReplacementTransform(tl, tl2), run_time=0.8)
        # S08.5
        self.say("Per process?", stu.change("surprised"), min_time=1.2)
        # S08.6
        minis = VGroup(*[tower(1.2, 0.25) for _ in range(5)]).arrange(RIGHT, buff=0.25).move_to(P3(-0.9, -0.2))
        lab100 = label("× 100 = 400 MB", 22, KERNEL_COLOR).move_to(P3(-0.9, -1.6))
        self.solid(minis)
        tag64 = label("64-bit?", 20, DIM).move_to(P3(-0.6, 1.8))
        with self.narrate("Per process. Run a hundred processes and that's four hundred megabytes just for translations. "
                          "And we won't even think about a sixty-four-bit address space. Too gruesome."):
            self.play(prof.change("worried"), run_time=0.5)
            self.wait(0.8)
            self.play(ReplacementTransform(tw, minis), ReplacementTransform(tl2, lab100), run_time=1.2)
            self.wait(1.6)
            self.play(FadeOut(bar), run_time=0.5)
            self.play(FadeIn(tag64), run_time=0.4)
            self.play(Wiggle(tag64), run_time=0.8)
            self.play(FadeOut(tag64), run_time=0.4)
        # S08.7
        mmu = MMU(show_bounds=False).scale(0.55).move_to(P3(-0.6, 0.6))
        self.solid(mmu)
        big = tower(1.3, 0.45).move_to(P3(-0.6, -1.2))
        self.solid(big)
        with self.narrate("So page tables are far too big for special on-chip hardware in the MMU, the way base and bounds were."):
            self.play(FadeOut(minis), FadeOut(lab100), run_time=0.5)
            self.play(FadeIn(mmu), FadeIn(big), run_time=0.6)
            self.wait(1.2)
            self.play(big.animate.shift(UP * 0.35), run_time=0.5)
            self.play(big.animate.shift(DOWN * 0.35), Indicate(mmu.box, color=RED, scale_factor=1.05), run_time=0.5)
            self.play(FadeOut(big), run_time=0.4)
        # S08.8
        self.say("Instead, each process's page table lives in memory. For now, assume it sits in physical memory that the OS manages.",
                 FadeOut(mmu), late(1.6, m.highlight_frame(range(8), color=MEM_COLOR)))
        # S08.9
        self.allow_overlap(t, m, "the table shrinks into frame 0")
        self.say("In our tiny example, the OS keeps the table in its own frame zero: three, seven, five, two.",
                 late(1.0, m.store_table(0, t, TABLE_TEXT, run_time=1.6)))
