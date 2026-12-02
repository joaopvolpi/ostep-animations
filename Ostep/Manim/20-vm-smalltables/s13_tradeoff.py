import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def token(text):
    t = label(text, 18, TEXT)
    r = RoundedRectangle(width=1.35, height=0.45, corner_radius=0.08).set_fill(mix(MEM_COLOR, BG, 0.85), 1).set_stroke(MEM_COLOR, 2)
    t.move_to(r)
    return VGroup(r, t)


class S13Tradeoff(Ep20Scene):
    def construct(self):
        stu, prof = self.world("excited", "proud")
        b = bill(3)
        self.allow_overlap(b, None, "the bill card sits alone at the right; its paper redraws under its own lines")
        # S13.1
        self.say("So what does it cost? There's always a bill.", stu.change("curious"), b.slide_in())
        # S13.2
        l1 = label("linear:", 20, DIM)
        l2 = label("multi-level:", 20, DIM)
        t1 = token("load PTE")
        t2a, t2b = token("load PDE"), token("load PTE")
        row1 = VGroup(l1, t1)
        row2 = VGroup(l2, t2a, t2b)
        l1.move_to(P3(-3.6, 1.7), aligned_edge=RIGHT)
        l2.move_to(P3(-3.6, 0.95), aligned_edge=RIGHT)
        t1.next_to(l1, RIGHT, buff=0.25)
        t2a.next_to(l2, RIGHT, buff=0.25)
        t2b.next_to(t2a, RIGHT, buff=0.15)
        self.say("Time. On a TLB miss, a linear table needs one memory load to fetch the entry. A two-level table needs two: one for the page directory entry, one for the page table entry itself.",
                 prof.change("explaining"), late(1.2, FadeIn(row1)), late(5.0, FadeIn(l2)),
                 late(6.5, FadeIn(t2a, scale=1.2)), late(8.5, FadeIn(t2b, scale=1.2)))
        # S13.3
        saw = Seesaw(width=3.4, left="space", right="time").move_to(P3(-1.6, -0.9))
        self.say("This is a small example of a time-space trade-off.",
                 FadeIn(saw), late(1.0, saw.tilt(-14)), late(0.6, b.add_line(BILL_LINES[3])))
        self.say("", self.terms.show("time-space trade-off"))
        self.say("We wanted smaller tables and we got them, but not for free.")
        # S13.4
        self.say("If the TLB hits, nothing changes. When it misses, the miss costs more.",
                 late(2.2, Indicate(t2a, color=RED, scale_factor=1.12, run_time=1.0)))
        # S13.5
        self.say("The other cost is complexity. Whether hardware or OS handles the lookup, it is more involved than a simple array index. We accept more complexity to save valuable memory.",
                 late(0.8, b.add_line(BILL_LINES[4])))
        # S13.6
        tip = TipCard("Perfection is attained not when there is no longer anything to add, but when there is no longer anything to take away. (Saint-Exupéry)",
                      title="TIP: BE WARY OF COMPLEXITY", width=8.0, font_size=24).move_to(P3(0, 0.4))
        with self.narrate("But be wary of complexity you don't need: perfection is reached not when there's nothing left to add, but when there's nothing left to take away."):
            self.play(FadeOut(VGroup(row1, row2, saw)), b.slide_out(), run_time=0.6)
            self.play(tip.slide_in(), run_time=0.7)
            self.wait(5.2)
            self.play(tip.slide_out(), run_time=0.6)
