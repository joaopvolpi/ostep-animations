import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s17_recap import build_recap  # noqa: E402


class S18Teaser(Ep14Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", strip=False, desk=False)
        head, lines, icons = build_recap()
        self.add(head, lines, icons)
        term = Terminal(width=4.4, height=0.8, font_size=18, prompt="").move_to(P3(0, 1.95))
        # S18.1
        with self.narrate("One more thing. When I print the pointer x from malloc(), I get an address. A real address in memory?"):
            self.play(FadeOut(VGroup(head, lines, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), FadeIn(term), run_time=0.6)
            self.play(term.print("x = 0x1096008c0"), run_time=0.4)
        # S18.2
        div = DashedLine(P3(0, 1.4), P3(0, -0.3), dash_length=0.12).set_stroke(DIM, 2)
        a = address_space_16kb(owner_color=CORAL, addresses=False).scale(0.35).move_to(P3(-1.0, 0.55))
        ph = physical_512kb(addresses=False).scale(0.35).move_to(P3(1.0, 0.55))
        ar = Arrow(term.get_bottom() + LEFT * 0.6, a.heap.get_right() + RIGHT * 0.05, buff=0.05, stroke_width=3,
                   tip_length=0.12).set_color(CPU_COLOR)
        self.allow_overlap(a, a, "column parts")
        self.allow_overlap(ph, ph, "column parts")
        self.say("Great question. Remember va.c from episode 13, the program that printed the addresses of its code, heap and stack? "
                 "Every address your program prints is a virtual address.", prof.change("thinking"),
                 late(2.0, AnimationGroup(Create(div), FadeIn(a))), late(4.0, GrowArrow(ar)))
        # S18.3
        q = DashedLine(a.heap.get_right() + RIGHT * 0.1, ph.get_left() + LEFT * 0.05 + DOWN * 0.3, dash_length=0.08).set_stroke(CPU_COLOR, 3)
        q.add_tip(tip_length=0.12)
        q.set_color(CPU_COLOR)
        qa, qb = a.heap.get_right() + RIGHT * 0.1, ph.get_left() + LEFT * 0.05 + DOWN * 0.3
        qm = question_mark(0.3).move_to(qa + 0.75 * (qb - qa) + UP * 0.25)
        self.say("The program thinks the heap lives right there. The hardware knows better.",
                 FadeIn(ph), late(1.2, Create(q)), late(1.6, FadeIn(qm)))
        # S18.4
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 15 · Address Translation", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("Next time: how does the hardware turn a virtual address into a real one? Address translation."):
            self.play(prof.change("happy"), run_time=0.6)
            self.wait(1.6)
            self.play(FadeOut(VGroup(term, div, a, ph, ar, q, qm, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
