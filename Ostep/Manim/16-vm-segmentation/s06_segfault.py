import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S06Segfault(Ep16Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        v, p = vseg(), phys()
        cpu, pr = cpu_a()
        m = mmu(bounds="3K", base="34K")
        t = table(1)
        self.add(v, p, cpu, pr, m, t)
        self.solid(v, p, m, t)
        start = chip_start(cpu)
        # S06.1
        mk = vmark(v, "heap", "7K", frac=1.0)
        self.say("So the heap translates. And what if the program refers to virtual address seven kilobytes, just past the end of the heap?",
                 late(1.5, t.highlight_row(2)), late(3.5, FadeIn(mk, shift=LEFT * 0.1)))
        # S06.2
        w = work("offset 3K is not < 3K", color=RED)
        c = AddressChip("7K")
        self.mover(c)
        bolt = bolt_glyph(0.55, color=RED).move_to(P3(2.2, 1.95))
        self.mover(bolt)
        with self.narrate("The offset is three kilobytes, and the heap is only three kilobytes big. The bounds check fails. "
                          "The hardware traps into the OS, which will likely terminate the process."):
            self.play(FadeIn(w), run_time=0.5)
            self.wait(2.0)
            self.play(m.translate(c, start, start, "", ok=False, run_time=2.4))
            self.play(FadeIn(bolt, scale=0.5), Indicate(p.region("OS"), color=RED, scale_factor=1.05), run_time=0.6)
            self.play(Wiggle(pr), FadeOut(bolt), run_time=0.8)
            self.play(t.unhighlight(), FadeOut(mk), run_time=0.4)
        # S06.3
        term = Terminal(width=4.4, height=1.3, font_size=18, prompt="$").move_to(P3(-0.6, -1.0))
        with self.narrate("Wait. Segment... violation. Segmentation fault!"):
            self.play(stu.change("surprised"), FadeOut(w), FadeOut(t), run_time=0.6)
            self.play(FadeIn(term), run_time=0.4)
            self.play(term.type("./prog"), run_time=0.6)
            self.play(term.print("Segmentation fault", color=RED), run_time=0.3)
            self.play(self.terms.note("segmentation fault"))
        # S06.4
        aside = AsideCard("An illegal access on a segmented machine. The name stuck, even without segments.",
                          title="ASIDE: THE SEGMENTATION FAULT", width=4.6, font_size=20).move_to(P3(-0.6, -1.0))
        with self.narrate("Now you know where the name comes from. An access to an illegal address on a segmented machine. "
                          "And, humorously, the name stuck, even on machines with no segmentation at all."):
            self.play(prof.change("happy"), FadeOut(term), run_time=0.6)
            self.play(aside.slide_in(), run_time=0.8)
        # S06.5
        self.say("Less humorous when it's my code.", stu.change("frustrated"), late(0.8, aside.slide_out()))
        # S06.6
        self.beat(0.3)
        self.play(FadeIn(t), run_time=0.5)
