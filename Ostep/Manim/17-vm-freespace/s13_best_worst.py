import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S13BestWorst(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        # S13.1
        gears = GearPair(radius=0.5).move_to(P3(-3.0, 1.0))
        spot = Spotlight(height=1.4, spread=0.45).move_beam_to(P3(3.0, 0.3))
        with self.narrate("That's the machinery. Now the decisions: when several free chunks could serve a request, which one "
                          "should we pick? That's policy."):
            self.play(FadeIn(gears), run_time=0.5)
            self.play(gears.spin(run_time=1.6))
            self.wait(1.4)
            self.play(FadeIn(spot), run_time=0.6)
        # S13.2
        self.say("The ideal allocator is fast and minimizes fragmentation. But the stream of malloc and free calls is decided by "
                 "the program, and it can be anything. Any strategy can do badly given the wrong inputs. So there's no \"best\" "
                 "approach, only trade-offs.", late(1.0, FadeOut(VGroup(gears, spot))))
        # S13.3
        pl = policy_list()
        c = chip("malloc(15)").move_to(P3(0, 1.75))
        self.say("Take a free list with three chunks: ten, thirty, and twenty. Headers ignored. A request comes for fifteen.",
                 FadeIn(pl), late(3.4, FadeIn(c, shift=DOWN * 0.1)))
        # S13.4
        ring = fs_scan_ring(0.52).move_to(pl.node(0))
        tag = search_tag()
        sizes = {0: 10, 1: 30, 2: 20}

        def visit(i):
            return Succession(ring.animate(run_time=0.4).move_to(pl.node(i)),
                              pl.flash(i, GREEN_OK if sizes[i] >= 15 else RED, run_time=0.35))

        with self.narrate("Best fit: search the entire list, and among the chunks big enough, return the smallest. Here, twenty."):
            self.play(self.terms.note("best fit"), FadeIn(ring), run_time=0.6)
            self.wait(0.6)
            self.play(visit(0))
            self.play(visit(1))
            self.play(visit(2), FadeIn(tag))
            self.wait(0.6)
            self.play(pl.flash(2, CPU_COLOR, run_time=0.6))
        # S13.5
        piece = mono_text("15", 22, MINT).move_to(pl.node(2))
        with self.narrate("The list becomes ten, thirty, five. The idea is to waste as little as possible. But notice that "
                          "leftover five: best fit tends to leave tiny chunks behind. And a naive search through the whole list is "
                          "slow."):
            self.allow_overlap(piece, None, "a value flying to the request")
            self.add(piece)
            self.play(piece.animate.move_to(c.get_center()).set_opacity(0), pl.node(2).retext("5"), run_time=0.8)
            self.remove(piece)
            self.wait(2.6)
            self.play(Indicate(pl.node(2).label, color=KERNEL_COLOR, scale_factor=1.4), run_time=0.8)
        # S13.6
        with self.narrate("Worst fit is the opposite: find the largest chunk, return fifteen bytes of it, keep the rest. Here, "
                          "thirty."):
            self.play(pl.node(2).retext("20"), FadeOut(ring), run_time=0.5)
            self.play(self.terms.note("worst fit"), run_time=0.6)
            ring2 = fs_scan_ring(0.52).move_to(pl.node(0))
            ring = ring2
            self.play(FadeIn(ring2), run_time=0.3)
            self.play(visit(0))
            self.play(visit(1))
            self.play(visit(2))
            self.play(ring2.animate.move_to(pl.node(1)), run_time=0.4)
        # S13.7
        xm = x_mark(0.3).next_to(tag, RIGHT, buff=0.25)
        piece2 = mono_text("15", 22, MINT).move_to(pl.node(1))
        with self.narrate("The list becomes ten, fifteen, twenty. The hope is to leave big chunks free instead of lots of small "
                          "ones. But it also searches the whole list, and most studies show it does badly: more fragmentation, "
                          "still high overheads."):
            self.allow_overlap(piece2, None, "a value flying to the request")
            self.add(piece2)
            self.play(piece2.animate.move_to(c.get_center()).set_opacity(0), pl.node(1).retext("15"), run_time=0.8)
            self.remove(piece2)
            self.wait(3.0)
            self.play(Indicate(tag, color=CPU_COLOR), run_time=0.7)
            self.wait(1.4)
            self.play(FadeIn(xm, scale=1.3), FadeOut(ring2), stu.change("bored"), run_time=0.6)
