import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def small_node():
    return Circle(radius=0.2).set_fill(CARD_FILL, 1).set_stroke(MEM_COLOR, 3)


def tree_at(center):
    cx, cy = center[0], center[1]
    pos = [(0, 0.9), (-1.0, 0.1), (1.0, 0.1), (-1.5, -0.7), (-0.5, -0.7), (0.5, -0.7), (1.5, -0.7)]
    nodes = VGroup(*[small_node().move_to(P3(cx + x, cy + y)) for x, y in pos])
    edges = VGroup(*[Line(nodes[p].get_center(), nodes[c].get_center()).set_stroke(DIM, 2)
                     for p, c in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6))])
    return VGroup(edges, nodes)


class S17Scaling(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        # S17.1
        nodes = VGroup(*[small_node() for _ in range(7)]).arrange(RIGHT, buff=0.35).move_to(P3(-3.0, 1.0))
        links = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.03, stroke_width=2.5, tip_length=0.1).set_color(DIM)
                         for a, b in zip(nodes, nodes[1:])])
        lst = VGroup(links, nodes)
        dot = Dot(nodes[0].get_center(), radius=0.07, color=CPU_COLOR)
        with self.narrate("A big problem with many of these approaches is scaling. Searching a list is slow."):
            self.play(self.terms.note("scaling"), FadeIn(links), FadeIn(nodes), run_time=0.8)
            self.add(dot)
            self.play(dot.animate.move_to(nodes[-1].get_center()), run_time=2.0, rate_func=linear)
            self.play(FadeOut(dot), run_time=0.2)
        # S17.2
        tree = tree_at(P3(-3.0, 0.6))
        self.say("So advanced allocators use fancier data structures: balanced binary trees, splay trees, partially-ordered trees.",
                 ReplacementTransform(nodes, tree[1]), ReplacementTransform(links, tree[0]), run_time=1.2)
        # S17.3
        cpus = VGroup(*[CPU(size=0.6) for _ in range(3)])
        for cp, x in zip(cpus, (1.0, 2.5, 4.0)):
            cp.move_to(P3(x, 1.4))
        pools = VGroup(*[RoundedRectangle(width=0.9, height=0.4, corner_radius=0.08).set_stroke(MEM_COLOR, 2.5)
                         .move_to(P3(cp.get_x(), 0.5)) for cp in cpus])
        t1 = mono_text("Hoard", 20).move_to(P3(1.75, -0.3))
        t2 = mono_text("jemalloc", 20).move_to(P3(3.6, -0.3))
        self.say("And with many processors running many threads, a lot of work has gone into allocators that scale on "
                 "multiprocessors. The book points to two: Hoard, and jemalloc.",
                 LaggedStart(*[FadeIn(VGroup(c, p)) for c, p in zip(cpus, pools)], lag_ratio=0.3, run_time=1.4),
                 late(5.6, Write(t1)), late(6.4, Write(t2)))
        # S17.4
        t3 = mono_text("glibc", 20).move_to(P3(-3.0, -0.9))
        with self.narrate("If you're curious about the real world, read how the glibc allocator works."):
            self.play(Write(t3), run_time=0.6)
            self.wait(2.6)
            self.play(FadeOut(VGroup(tree, cpus, pools, t1, t2, t3)), run_time=0.6)
