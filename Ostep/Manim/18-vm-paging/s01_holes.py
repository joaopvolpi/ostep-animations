import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

KB = 0.125
STRIP_Y = 1.2
SEGS = [(8, "OS"), (4, None), (10, "A"), (6, None), (12, "B"), (3, None), (14, "C"), (7, None)]
SEG_COL = {"OS": KERNEL_COLOR, "A": CORAL, "B": MINT, "C": GOLD}


def piece(w, name, h=0.8):
    if name is None:
        g = hatch_rect(w, h, color=DIM, spacing=0.14, stroke_width=1.2, fill=BG)
        g[1].set_stroke(opacity=0.5)
        frame = Rectangle(width=w, height=h).set_stroke(MEM_COLOR, 2)
        return VGroup(g, frame)
    r = Rectangle(width=w, height=h).set_fill(SEG_COL[name], 0.85).set_stroke(MEM_COLOR, 2)
    t = Text(name, font_size=18, color=WHITE if name == "OS" else BG, weight=BOLD).move_to(r)
    return VGroup(r, t)


def var_strip():
    parts = VGroup(*[piece(s * KB, n) for s, n in SEGS]).arrange(RIGHT, buff=0).move_to(P3(0, STRIP_Y))
    return parts


def grid_strip():
    names = ["OS", None, "A", "B", None, "C", None, "A"]
    return VGroup(*[piece(1.0, n) for n in names]).arrange(RIGHT, buff=0).move_to(P3(0, STRIP_Y))


class S01Holes(Ep18Scene):
    def construct(self):
        stu, prof = host_pair("dialogue", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        self.badge = badge
        strip = var_strip()
        cap = label("64 KB physical memory", 18, DIM).move_to(P3(0, 0.6))
        self.solid(strip)
        # S01.1
        self.say("I've got a problem. After segmentation, my physical memory looks like Swiss cheese.",
                 Write(badge), FadeIn(stu), FadeIn(prof), late(0.5, stu.change("frustrated")),
                 late(0.8, FadeIn(strip)), late(1.0, FadeIn(cap)))
        # S01.2
        holes = [strip[i] for i in (1, 3, 5, 7)]
        tags = VGroup(*[mono_text(str(s), 16, DIM).next_to(h, UP, buff=0.08) for h, s in zip(holes, (4, 6, 3, 7))])
        req = VGroup(Rectangle(width=15 * KB, height=0.5).set_fill(CARD_FILL, 1).set_stroke(USER_COLOR, 2.5))
        req.add(Text("15 KB", font_size=18, color=USER_COLOR).move_to(req[0]))
        req.move_to(P3(-3.0, 2.2))
        self.solid(req)
        with self.narrate("Twenty kilobytes free in total, in little holes, and a request for fifteen still fails."):
            self.play(LaggedStart(*[Indicate(h, color=YELLOW, scale_factor=1.0) for h in holes], lag_ratio=0.3),
                      LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.3), FadeIn(req), run_time=1.4)
            for h in holes:
                x = h.get_center()[0]
                self.play(req.animate.move_to(P3(x, 2.2)), run_time=0.35)
                self.play(Indicate(h, color=RED, scale_factor=1.0), req.animate.shift(UP * 0.05), run_time=0.3)
        # S01.3
        self.say("That's fragmentation, and it comes from one choice: chopping memory into pieces of different sizes. "
                 "Variable-sized pieces leave variable-sized holes.",
                 prof.change("explaining"), FadeOut(tags), FadeOut(req),
                 late(1.5, LaggedStart(*[Indicate(strip[i], color=YELLOW, scale_factor=1.0) for i in (0, 2, 4, 6)], lag_ratio=0.4, run_time=2.4)))
        # S01.4
        self.say("Is there another choice?", stu.change("curious"), min_time=1.5)
        # S01.5
        grid = grid_strip()
        self.solid(grid)
        block = piece(1.0, "A").move_to(P3(0, 2.2))
        self.allow_overlap(block, grid, "the block drops into the free slot")
        with self.narrate("The other classic one. They say the OS solves almost every space problem in one of two ways. "
                          "Variable-sized pieces, like segments. Or fixed-sized pieces. Every piece the same size, "
                          "so every hole is exactly the size of a piece."):
            self.play(prof.change("happy"), run_time=0.6)
            self.wait(5.0)
            self.play(ReplacementTransform(strip, grid), run_time=1.2)
            self.play(FadeIn(block, shift=DOWN * 0.2), run_time=0.5)
            self.play(block.animate.move_to(grid[4].get_center()), run_time=0.8)
        # S01.6
        with self.narrate("In virtual memory, that second idea is called paging. It goes back to an early and important machine, "
                          "the Atlas, from the early nineteen-sixties."):
            self.wait(1.4)
            self.play(self.terms.show("paging"))
            self.play(FadeOut(VGroup(grid, block, cap)), run_time=0.6)
