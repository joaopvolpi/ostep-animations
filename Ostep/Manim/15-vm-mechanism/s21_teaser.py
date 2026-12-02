import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S21Teaser(Ep15Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", strip=False)
        head, lines, icons = build_recap()
        self.add(head, lines, icons)
        a = address_space_16kb(owner_color=CORAL, addresses=False).scale(0.6).move_to(P3(-0.9, 1.0))
        mem = Memory(cells=8, width=1.0, height=2.4, addresses=False).move_to(P3(0.6, 1.3))  # clear of the Professor in dialogue mode
        self.solid(a, mem)
        # S21.1
        with self.narrate("The stack and the heap are tiny. Why give them a whole sixteen-kilobyte slot?"):
            self.play(FadeOut(VGroup(head, lines, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), FadeIn(a), run_time=0.7)
        # S21.2
        pieces = VGroup(*[VGroup(a.cells[i].copy(), a.texts[i].copy()) for i in (0, 1, 3)])
        targets = (mem.cells[1], mem.cells[4], mem.cells[6])
        tags = VGroup(*[label("base/bounds", 12, KERNEL_COLOR).next_to(t, RIGHT, buff=0.08) for t in targets])
        self.allow_overlap(pieces, mem, "segments land in physical memory")
        with self.narrate("What if we didn't? What if the code, the heap and the stack each got their own base and bounds?"):
            self.play(prof.change("happy"), FadeIn(mem), run_time=0.6)
            self.wait(1.0)
            self.add(pieces)
            self.play(*[p.animate.move_to(t.get_center()) for p, t in zip(pieces, targets)], run_time=1.2)
            self.play(FadeIn(tags), run_time=0.5)
        # S21.3
        self.say("Three pairs of registers, three little slots!", stu.change("excited"))
        # S21.4
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 16 · Segmentation", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("That's the next episode: segmentation."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(0.6)
            self.play(FadeOut(VGroup(pieces, tags, a, mem, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
