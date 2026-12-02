import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def general_pool():
    box = RoundedRectangle(width=3.2, height=2.6, corner_radius=0.15).set_fill(CARD_FILL, 1).set_stroke(MEM_COLOR, 3)
    box.move_to(P3(-2.8, 0.2))
    title = label("general allocator", 20).move_to(box.get_top() + DOWN * 0.3)
    blocks = VGroup()
    spec = [(0.5, 1), (0.9, 0), (0.35, 1), (0.7, 0), (0.6, 1)]
    for w, used in spec:
        if used:
            blocks.add(Rectangle(width=w, height=0.4).set_fill(CORAL, 0.75).set_stroke(outline_of(CORAL), 2))
        else:
            h = hatch_rect(w - 0.04, 0.36, color=DIM, spacing=0.1, stroke_width=1.0, fill=BG)
            blocks.add(VGroup(h, Rectangle(width=w, height=0.4).set_stroke(MEM_COLOR, 2)))
    blocks.arrange(RIGHT, buff=0).move_to(box.get_center() + DOWN * 0.15)
    g = VGroup(box, title, blocks)
    g.box, g.title, g.blocks = box, title, blocks
    return g


class S15Slab(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        pool = general_pool()
        self.solid(pool)
        # S15.1
        self.say("Beyond these basics, people have tried many other ideas. Here are two.", FadeIn(pool))
        # S15.2
        c1 = FsCacheRow(5, "32-byte objects").move_to(P3(2.4, 1.2))
        self.solid(c1)
        r1 = chip("malloc(32)").move_to(P3(-0.2, 2.0))
        r2 = chip("malloc(200)").move_to(P3(-0.2, 2.0))
        o0 = c1.object_in(0)
        self.allow_overlap(VGroup(r1, r2), None, "requests travel to their list")
        self.allow_overlap(o0, c1, "object in its cell")
        with self.narrate("First: segregated lists. If a program makes one or two popular-sized requests over and over, keep a "
                          "separate list just for objects of that size. Everything else goes to a general allocator."):
            self.play(self.terms.note("segregated lists"), run_time=0.7)
            self.play(FadeIn(c1), run_time=0.6)
            self.wait(2.4)
            self.play(FadeIn(r1), run_time=0.3)
            self.play(r1.animate.move_to(c1.cell_center(0)).scale(0.4), run_time=0.6)
            self.play(FadeOut(r1), FadeIn(o0), run_time=0.3)
            self.wait(1.2)
            self.play(FadeIn(r2), run_time=0.3)
            self.play(r2.animate.move_to(pool.box.get_center() + DOWN * 0.8).scale(0.6), run_time=0.6)
            self.play(FadeOut(r2), run_time=0.3)
        # S15.3
        o1, o2 = c1.object_in(1), c1.object_in(2)
        self.allow_overlap(VGroup(o1, o2), c1, "objects in their cells")
        tk = tick_mark(0.3).next_to(c1.cells, RIGHT, buff=0.25)
        self.say("Fragmentation is much less of a concern, and requests of the right size are fast: no search at all.",
                 late(1.0, FadeIn(o1, scale=0.5)), late(1.4, FadeIn(o2, scale=0.5)), late(3.2, FadeIn(tk, scale=1.3)))
        # S15.4
        q = question_mark(0.45).move_to(P3(0.2, 0.9))
        self.say("But how much memory do you give each list?", stu.change("curious"), FadeOut(tk), late(0.4, FadeIn(q)),
                 min_time=2.2)
        # S15.5
        self.say("The right question. One famous answer is the slab allocator, by Jeff Bonwick, for the Solaris kernel.",
                 prof.change("proud"), FadeOut(q), late(1.6, self.terms.note("slab allocator")))
        # S15.6
        c2 = FsCacheRow(5, "inode cache").move_to(P3(2.4, -0.6))
        self.solid(c2)
        slab = fs_slab_strip(6).move_to(pool.box.get_center() + DOWN * 0.75)
        slab_dock = c2.cells.get_bottom() + DOWN * 0.35
        self.allow_overlap(slab, pool, "the slab comes from and returns to the general pool")
        with self.narrate("When the kernel boots, it creates a few object caches, one per kind of kernel object that gets "
                          "requested often: locks, file-system inodes, and so on. Each one is a segregated free list. When a "
                          "cache runs low, it asks the general allocator for some slabs of memory."):
            self.wait(1.4)
            self.play(c1.relabel("lock cache"), run_time=0.6)
            self.wait(1.4)
            self.play(FadeIn(c2), run_time=0.6)
            self.wait(3.6)
            self.play(FadeIn(slab), run_time=0.4)
            self.play(slab.animate.move_to(slab_dock), run_time=1.0)
        # S15.7
        dots = VGroup(*[Dot(c1.cell_center(i), radius=0.05, color=GREEN_OK) for i in (3, 4)])
        self.allow_overlap(dots, c1, "ready marks in free cells")
        with self.narrate("When all the objects in a slab are free, the general allocator can take it back, for example when the "
                          "VM system needs memory. And one more trick: freed objects stay initialized, so the kernel skips the "
                          "costly setup next time."):
            self.wait(1.6)
            self.play(slab.animate.set_fill(opacity=0.0), run_time=0.4)
            self.play(slab.animate.move_to(pool.box.get_center() + DOWN * 0.75), run_time=1.0)
            self.wait(2.6)
            self.play(FadeIn(dots, scale=1.5), run_time=0.5)
            self.wait(2.4)
            self.play(FadeOut(VGroup(pool, c1, c2, slab, dots, o0, o1, o2)), run_time=0.7)
