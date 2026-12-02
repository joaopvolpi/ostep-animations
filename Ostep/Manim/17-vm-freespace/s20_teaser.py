import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S20Teaser(Ep17Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", strip=False)
        head, lines, icons = build_recap()
        self.add(head, lines, icons)
        widths = (0.6, 1.4, 0.5, 1.2, 0.9, 1.4)
        odd = VGroup()
        for i, w in enumerate(widths):
            r = Rectangle(width=w, height=0.6).set_stroke(MEM_COLOR, 2.5)
            r.set_fill(CORAL if i % 2 else BG, 0.7 if i % 2 else 1)
            odd.add(r)
        odd.arrange(RIGHT, buff=0).move_to(P3(0, 1.5))
        tiles = VGroup(*[Square(0.7).set_stroke(MEM_COLOR, 2.5).set_fill(BG, 1) for _ in range(8)]).arrange(RIGHT, buff=0)
        tiles.move_to(P3(0, 1.5))
        nums = VGroup(*[Text(str(i), font_size=16, color=DIM).next_to(t, UP, buff=0.06) for i, t in enumerate(tiles)])
        lst = mono_text("free → 2 → 5 → 7", 22).move_to(P3(0, 0.6))
        self.solid(odd, tiles)
        # S20.1
        with self.narrate("All this pain comes from chunks of different sizes, right?"):
            self.play(FadeOut(VGroup(head, lines, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), FadeIn(odd), run_time=0.7)
        # S20.2
        with self.narrate("Right. So what if every chunk were the same size? Chop memory into small, fixed-size pieces, keep a "
                          "list of the free ones, and hand out the first."):
            self.play(prof.change("happy"), run_time=0.5)
            self.wait(1.6)
            self.play(ReplacementTransform(odd, tiles), FadeIn(nums), run_time=1.0)
            self.wait(1.2)
            self.play(Write(lst), run_time=0.9)
            self.wait(0.8)
            self.play(tiles[2].animate.set_fill(CORAL, 0.75), Indicate(lst, color=CPU_COLOR, scale_factor=1.05), run_time=0.6)
        # S20.3
        self.say("No holes, no fitting, no coalescing!", stu.change("excited"), min_time=2.0)
        # S20.4
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 18 · Introduction to Paging", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("That's the next episode: paging."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(0.6)
            self.play(FadeOut(VGroup(tiles, nums, lst, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
