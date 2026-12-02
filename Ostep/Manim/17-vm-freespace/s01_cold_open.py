import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S01ColdOpen(Ep17Scene):
    def construct(self):
        stu, prof = host_pair("dialogue", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        self.badge = badge
        # S01.1
        self.say("I asked for fifteen bytes. Fifteen! And malloc said no.", Write(badge), FadeIn(stu), FadeIn(prof),
                 late(0.6, stu.change("frustrated")))
        # S01.2
        self.say("How much memory was free?", prof.change("thinking"), min_time=1.5)
        # S01.3
        counter = label("20 bytes free", 24).move_to(P3(0, 0.15))
        self.say("Twenty bytes. I counted.", FadeIn(counter, shift=UP * 0.1), min_time=1.6)
        # S01.4
        s = strip30()
        labs = region_labels(s)
        self.solid(s, s.used)
        with self.narrate("Let's look at your heap. Thirty bytes in total. The first ten are free. The middle ten are in use. "
                          "The last ten are free."):
            self.play(prof.change("explaining"), Create(s.row), FadeIn(s.ticks), run_time=1.2)
            self.wait(0.8)
            self.play(Write(labs[0]), run_time=0.6)
            self.wait(0.6)
            self.play(FadeIn(s.used, lag_ratio=0.1), Write(labs[1]), run_time=0.8)
            self.wait(0.6)
            self.play(Write(labs[2]), run_time=0.6)
        # S01.5
        req = VGroup(*[Square(s.row.cw - 0.05).set_fill(MINT, 0.85).set_stroke(outline_of(MINT), 2) for _ in range(15)])
        req.arrange(RIGHT, buff=0.05)
        hover_y = 2.05
        left_x = (s.row.cell_center(0)[0] + s.row.cell_center(14)[0]) / 2
        right_x = (s.row.cell_center(20)[0] + s.row.cell_center(34 - 5)[0]) / 2 + 2.5 * s.row.cw
        req.move_to(P3(0, hover_y))
        low = s.row.cells[0].get_y()
        self.allow_overlap(req, VGroup(s, s.used, labs), "the request is tried against the holes")
        with self.narrate("Twenty free bytes, yes. But where would you put fifteen of them in a row?"):
            self.play(FadeIn(req, shift=DOWN * 0.1), run_time=0.5)
            self.play(req.animate.move_to(P3(left_x, hover_y)), run_time=0.4)
            self.play(req.animate.move_to(P3(left_x, low)), run_time=0.4)
            self.play(Indicate(s.used, color=RED, scale_factor=1.0), req.animate.set_fill(RED, 0.6), run_time=0.5)
            self.play(req.animate.move_to(P3(right_x, hover_y)).set_fill(MINT, 0.85), run_time=0.6)
            self.play(req.animate.move_to(P3(right_x, low)), run_time=0.4)
            self.play(req.animate.set_fill(RED, 0.6), run_time=0.4)
            self.play(req.animate.move_to(P3(0, hover_y)).set_fill(MINT, 0.85), run_time=0.5)
        # S01.6
        self.say("Oh. Nowhere. Each hole is only ten.", stu.change("surprised"), counter.animate.set_color(KERNEL_COLOR))
        # S01.7
        with self.narrate("That's the problem we met last episode, when segmentation left physical memory full of holes: "
                          "external fragmentation. The free space gets chopped into little pieces of different sizes, and a "
                          "request fails even though the total free space is bigger than the request. Today we open up the code "
                          "that has to fight it."):
            self.wait(4.6)
            self.play(self.terms.note("external fragmentation"))
            self.wait(9.0)
            self.play(FadeOut(VGroup(s, s.used, labs, req, counter)), run_time=0.8)
