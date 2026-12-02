import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s22_recap import recap_group  # noqa: E402


class S23Teaser(Ep20Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", strip=False)
        head, rows = recap_group()
        recap = VGroup(head, *rows)
        self.add(recap)
        tall = VGroup(*[Rectangle(width=0.8, height=0.22).set_fill(mix(CORAL, BG, 0.55), 1).set_stroke(TEXT, 1.5)
                        for _ in range(12)]).arrange(DOWN, buff=0).move_to(P3(-1.0, 1.0))
        tl = label("virtual", 16, DIM).next_to(tall, UP, buff=0.08)
        phys = VGroup(*[Rectangle(width=0.8, height=0.22).set_fill(BG, 1).set_stroke(MEM_COLOR, 2)
                        for _ in range(6)]).arrange(DOWN, buff=0).move_to(P3(0.45, 1.6))
        pl = label("physical", 16, DIM).next_to(phys, UP, buff=0.08)
        disk = Disk(width=1.2, height=1.0).move_to(P3(0.45, 0.1))
        self.solid(disk)
        # S23.1
        with self.narrate("You said page tables can be swapped to disk. Can normal pages go to disk too?"):
            self.play(FadeOut(recap), run_time=0.6)
            self.play(*host_mode_anims(stu, prof, "dialogue", run_time=0.9))
            self.play(stu.change("curious"), FadeIn(VGroup(tall, tl)), run_time=0.7)
        # S23.2
        copies = [c.copy() for c in tall]
        movers = []
        for k, c in enumerate(copies):
            if k < 6:
                movers.append(c.animate.move_to(phys[k]))
            else:
                movers.append(AnimationGroup(c.animate.move_to(disk.top_point() + DOWN * 0.2).scale(0.3).set_opacity(0)))
        self.add(*copies)
        self.say("They can. And then a process can use more memory than the machine physically has.",
                 prof.change("happy"), FadeIn(VGroup(phys, pl, disk)),
                 late(1.4, LaggedStart(*movers, lag_ratio=0.15, run_time=2.6)))
        for c in copies[6:]:
            self.remove(c)
        # S23.3
        self.say("More memory than there is?", stu.change("surprised"), min_time=1.6)
        # S23.4
        end = VGroup(Dot(radius=0.12).set_fill(VIRT, 1).set_stroke(width=0),
                     label("Next: 21 · Swapping: Mechanisms", 36, TEXT)).arrange(RIGHT, buff=0.3)
        with self.narrate("That's the next episode: beyond physical memory. Swapping."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(1.4)
            self.play(FadeOut(VGroup(tall, tl, phys, pl, disk, *copies[:6], stu, prof, self.badge)), run_time=0.8)
            self.play(FadeIn(end), run_time=0.6)
        self.wait(2.0)
