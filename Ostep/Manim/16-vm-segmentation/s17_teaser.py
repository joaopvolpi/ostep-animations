import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S17Teaser(Ep16Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", strip=False)
        head, lines, icons = build_recap()
        self.add(head, lines, icons)
        f = FragColumn(FRAG_BLOCKS, width=1.0, height=2.4, addresses=False).move_to(P3(0, 1.3))
        self.solid(f)
        # S17.1
        with self.narrate("Those little holes. Best-fit, first-fit, buddy... how do they actually decide where a segment goes?"):
            self.play(FadeOut(VGroup(head, lines, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), FadeIn(f), run_time=0.7)
        # S17.2
        headdot = Dot(radius=0.07, color=CPU_COLOR).move_to(P3(-1.2, f.hole_rect(0).get_y()))
        hl = label("head", 14, CPU_COLOR).next_to(headdot, LEFT, buff=0.1)
        pts = [headdot.get_center()] + [f.hole_rect(i).get_center() for i in range(3)]
        chain = VGroup()
        for a, b in zip(pts[:-1], pts[1:]):
            if a is pts[0]:
                ar = Arrow(a, b + LEFT * 0.25, buff=0.05, stroke_width=3, tip_length=0.12)
            else:
                ar = CurvedArrow(a + RIGHT * 0.35, b + RIGHT * 0.35, angle=-1.2, stroke_width=3, tip_length=0.12)
            chain.add(ar.set_color(CPU_COLOR))
        self.mover(chain)
        self.say("That's a problem the OS shares with every malloc library. Keeping track of free space, splitting it, merging it back.",
                 prof.change("happy"), late(1.0, FadeIn(VGroup(headdot, hl))),
                 late(1.4, LaggedStart(*[Create(c) for c in chain], lag_ratio=0.6, run_time=2.0)))
        # S17.3
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 17 · Free-Space Management", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("Next time: free-space management."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(0.5)
            self.play(FadeOut(VGroup(f, chain, headdot, hl, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
