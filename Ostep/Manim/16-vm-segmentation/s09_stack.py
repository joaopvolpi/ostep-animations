import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

W9 = P3(-0.4, 0.35)


def w9(text, color=TEXT):
    return mono_text(text, 22, color).move_to(W9)


class S09Stack(Ep16Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        v, p = vseg(), phys()
        t = table(2)
        b = bits_strip()
        self.add(v, p, t, b)
        self.solid(v, p, t, b)
        # S09.1
        vs, ps = v.region("stack"), p.region("stack")
        a1 = Arrow(vs.get_right() + RIGHT * 0.12 + DOWN * 0.18, vs.get_right() + RIGHT * 0.12 + UP * 0.25, buff=0,
                   stroke_width=4, tip_length=0.12, max_tip_length_to_length_ratio=0.5).set_color(TEXT)
        a2 = Arrow(ps.get_right() + RIGHT * 0.15 + DOWN * 0.18, ps.get_right() + RIGHT * 0.15 + UP * 0.25, buff=0,
                   stroke_width=4, tip_length=0.12, max_tip_length_to_length_ratio=0.5).set_color(TEXT)
        self.say("So far the stack has just sat there, and it's special: it grows backward, toward lower addresses.",
                 Indicate(v.segment("stack"), color=CPU_COLOR, scale_factor=1.06),
                 Indicate(VGroup(ps, p.text_of("stack")), color=CPU_COLOR, scale_factor=1.06),
                 late(2.2, GrowArrow(a1)), late(2.4, GrowArrow(a2)))
        # S09.2
        with self.narrate("In physical memory it starts at twenty-eight kilobytes and grows back down to twenty-six, which corresponds "
                          "to virtual addresses sixteen down to fourteen kilobytes."):
            self.wait(1.0)
            self.play(Indicate(p.addr[28], color=CPU_COLOR, scale_factor=1.3), run_time=0.7)
            self.play(p.add_address(26), run_time=0.5)
            self.play(Indicate(p.addr[26], color=CPU_COLOR, scale_factor=1.3), run_time=0.7)
            self.wait(0.8)
            self.play(Indicate(VGroup(v.addr[16], v.addr[14]), color=CPU_COLOR, scale_factor=1.3), run_time=0.9)
        # S09.3
        self.say("So the hardware needs one more bit per segment: does it grow positive? One for code and heap, zero for the stack.",
                 t.add_column("Grows +?", GROWS, 1.1), late(1.8, self.terms.note("grows positive")))
        # S09.4
        mk = vmark(v, "stack", "15K", frac=0.5)
        groups = b.write_groups("11110000000000", [2, 2, 10], run_time=0.5)
        with self.narrate("Let's translate virtual address fifteen kilobytes, which should land at twenty-seven. "
                          "In binary it's one-one, then one-one, followed by zeros."):
            self.play(FadeIn(mk, shift=LEFT * 0.1), run_time=0.5)
            self.wait(3.2)
            for g in groups:
                self.play(g)
                self.wait(0.3)
        # S09.5
        wa = w9("offset = 3K")
        self.say("Top bits one-one: the stack. The offset in the bottom twelve bits is three kilobytes.",
                 Indicate(b.seg_cells, color=VIRT, scale_factor=1.1), late(0.6, t.highlight_row(3)),
                 late(2.2, Indicate(b.off_cells, color=MEM_COLOR, scale_factor=1.05)), late(2.8, FadeIn(wa)))
        # S09.6
        wb = w9("28K + 3K = 31K ?", RED)
        self.say("Three kilobytes plus twenty-eight is thirty-one. That's not twenty-seven.",
                 stu.change("confused"), late(0.6, Transform(wa, wb)))
        # S09.7
        wc = w9("3K − 4K = −1K")
        wd = w9("28K + (−1K) = 27K")
        chip = AddressChip("27K", "physical")
        self.mover(chip)
        with self.narrate("Right, a backward segment needs a negative offset. Subtract the maximum segment size, four kilobytes, from the "
                          "offset: three minus four is minus one kilobyte. Add that to the base: twenty-eight minus one is "
                          "twenty-seven kilobytes."):
            self.wait(3.0)
            self.play(Transform(wa, wc), run_time=0.6)
            self.wait(3.2)
            self.play(Transform(wa, wd), run_time=0.6)
            self.wait(1.4)
            chip.move_to(wa.get_right() + RIGHT * 0.8)
            self.play(FadeIn(chip, scale=0.6), run_time=0.3)
            self.play(chip.animate(path_arc=-0.6).move_to(p.point_in("stack", 0.5)), run_time=1.0)
        # S09.8
        tk = tick_mark(0.3).next_to(wa, RIGHT, buff=0.2)
        self.say("And the bounds check: the size of the negative offset, one kilobyte, must be at most the segment's current size, "
                 "two kilobytes. It is.",
                 late(2.5, Indicate(t.value(3, "Size"), color=CPU_COLOR, scale_factor=1.4)), late(4.5, FadeIn(tk, scale=0.6)),
                 late(5.0, FadeOut(VGroup(a1, a2))))
        # S09.9
        with self.narrate("A small simplification: we say the stack 'starts' at twenty-eight kilobytes, but the first valid byte is "
                          "really just below it. That keeps the math to base plus offset."):
            self.play(prof.change("thinking"), run_time=0.6)
            self.wait(1.6)
            self.play(Indicate(p.addr[28], color=CPU_COLOR, scale_factor=1.3), run_time=0.8)
            self.wait(3.5)
            self.play(FadeOut(VGroup(mk, wa, tk, chip)), t.unhighlight(), FadeOut(b), FadeOut(b.digits), run_time=0.6)
