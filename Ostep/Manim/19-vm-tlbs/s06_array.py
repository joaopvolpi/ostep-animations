import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S06Array(Ep19Scene):
    def construct(self):
        stu, prof = self.world("surprised", "explaining")
        cpu, box, mem = stage([("6", "3"), ("7", "6"), ("8", "5")])
        tlb = box.tlb
        self.add(cpu, box, mem)
        self.solid(box, mem)
        fig, g = array_grid()
        self.solid(fig)
        # S06.1
        with self.narrate("A miss costs a trip; a hit costs almost nothing. So is the TLB worth it? That depends on how often "
                          "we hit. Let's count, on a tiny example."):
            self.play(stu.change("curious"), FadeOut(cpu), FadeOut(mem), FadeOut(box.box), FadeOut(box.label), run_time=0.8)
            self.play(tlb.animate.move_to(TLB_RIGHT_AT), run_time=1.0)
            self.play(tlb.clear_rows(), run_time=0.6)
        # S06.2
        self.say("A toy machine with an eight-bit virtual address space, and sixteen-byte pages.",
                 late(0.4, Create(g, lag_ratio=0.05, run_time=2.0)), late(1.6, FadeIn(VGroup(*fig[1:]))))
        # S06.3
        bits = BitChip("01100100", split=4, cell=0.3, label_side=DOWN, font_size=18).move_to(P3(2.6, -0.5))
        self.say("That makes sixteen virtual pages: four bits of VPN, four bits of offset.",
                 FadeIn(bits, shift=UP * 0.2), late(1.5, Indicate(g.numbers_col, color=CORAL, scale_factor=1.1)))
        # S06.4
        cells = array_cells(g)
        bar = cells.copy().arrange(RIGHT, buff=0.04).move_to(P3(2.6, -1.55))
        self.mover(*bar)
        bar_lab = label("int a[10]", 16, GOLD).next_to(bar, UP, buff=0.08)
        self.say("In it, an array of ten four-byte integers, starting at virtual address one hundred.",
                 late(1.0, FadeIn(bar, lag_ratio=0.1)), late(1.4, FadeIn(bar_lab)))
        # S06.5
        moves1 = [bar[i].animate.move_to(cells[i]) for i in range(3)]
        with self.narrate("One hundred is on page six, offset four. Only three integers fit on that page: a zero, a one, a two."):
            self.wait(0.8)
            self.play(Indicate(bits.vpn_cells, color=CORAL), run_time=0.9)
            self.play(FadeOut(bits), run_time=0.4)
            self.play(AnimationGroup(*moves1, lag_ratio=0.3), run_time=1.8)
        # S06.6
        moves2 = [bar[i].animate.move_to(cells[i]) for i in range(3, 10)]
        with self.narrate("The next four, a three to a six, sit on page seven. The last three are on page eight."):
            self.play(AnimationGroup(*moves2, lag_ratio=0.25), run_time=3.2)
            self.play(FadeOut(bar_lab), run_time=0.4)
