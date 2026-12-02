import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S12Switch(Ep19Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        t8 = tlb8()
        dots = dots_column(t8)
        self.add(t8, dots)
        tb = book_tlb()
        self.solid(tb)
        p1 = proc(CORAL, "running", name="P1").move_to(P1_AT)
        p2 = proc(MINT, "running", name="P2").move_to(P2_AT)
        # S12.1
        self.say("That valid bit is about to be useful, because there's a new problem. The TLB holds translations "
                 "that only make sense for the process that is running right now.",
                 FadeOut(dots), late(0.4, ReplacementTransform(t8, tb, run_time=1.3)), late(2.0, FadeIn(p1, shift=UP * 0.2)))
        # S12.2
        self.say("Say process one is running, and its virtual page ten lives in physical frame one hundred.",
                 late(1.2, tb.set_row(0, ["10", "100", "1", "rwx"], tint=CORAL, run_time=0.8)))
        # S12.3
        self.say("The OS switches to process two, whose virtual page ten lives in frame one hundred seventy.",
                 p1.change("ready"), late(0.8, FadeIn(p2, shift=UP * 0.2)),
                 late(2.0, tb.set_row(2, ["10", "170", "1", "rwx"], tint=MINT, run_time=0.8)))
        # S12.4
        chip = AddressChip("VPN 10", color=GOLD).next_to(tb.frame, LEFT, buff=0.25).shift(DOWN * 0.0)
        chip.set_x(-2.1)
        q = question_mark(0.5).next_to(tb.frame, RIGHT, buff=0.3)
        self.mover(chip)
        with self.narrate("If both entries sit in the TLB, VPN ten points to frame one hundred and to frame one hundred "
                          "seventy, and the hardware cannot tell which entry belongs to whom."):
            self.play(FadeIn(chip, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.4)
            self.play(tb.flash_row(0, CPU_COLOR, run_time=0.8), tb.flash_row(2, CPU_COLOR, run_time=0.8))
            self.wait(1.0)
            self.play(FadeIn(q, scale=0.5), tb.flash_row(0, CPU_COLOR, run_time=0.8), tb.flash_row(2, CPU_COLOR, run_time=0.8))
        # S12.5 / S12.6
        world = VGroup(tb, p1, p2)
        self.play(FadeOut(chip), FadeOut(q), FadeOut(world), FadeOut(self.strip), run_time=0.7)
        card = crux_card(2).move_to(P3(0, 0.4))
        self.say_crux(card, lead="Which gives us our second crux: {q}", dock=True, hold=0.3)
        finish_strip(self, card, 2)
        # S12.7
        self.say("Easy. Empty the TLB on every switch.", stu.change("excited"), FadeIn(world))
        # S12.8
        with self.narrate("That works, and it's called a flush: set every valid bit to zero. A software-managed system has "
                          "a privileged instruction for it; a hardware-managed one can flush whenever the page-table base "
                          "register changes. No process ever sees a wrong translation."):
            self.play(prof.change("thinking"), run_time=0.6)
            self.play(self.terms.note("flush"))
            self.play(tb.flush(run_time=1.4))
        # S12.9
        strip = HitMissStrip(6, indices=False).move_to(P3(0.6, -1.1))
        self.solid(strip)
        with self.narrate("But each time a process runs, it starts cold, and misses on every page it touches. "
                          "Switch often, and that adds up."):
            self.play(prof.change("worried"), FadeIn(strip), run_time=0.6)
            for i in range(6):
                self.play(strip.stamp(i, False, run_time=0.3), Indicate(p2, scale_factor=1.05, run_time=0.3))
