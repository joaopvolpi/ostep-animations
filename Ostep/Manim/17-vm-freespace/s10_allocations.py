import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10Allocations(Ep17Scene):
    def construct(self):
        stu, prof = self.world("sad", "explaining")
        col, fh, hd, tag = build_s09_end()
        self.add(col, fh, hd, tag)
        self.solid(col)
        self.allow_overlap(VGroup(col, fh), None, "chunks live inside the heap column")

        def alloc(i, size_after):
            h, b = used_chunk(col, i)
            self.allow_overlap(VGroup(h, b), None, "chunk inside the column; header sits on its body")
            anims = [VGroup(fh).animate.shift(DOWN * CHUNK), hd.animate.shift(DOWN * CHUNK),
                     late(0.3, FadeIn(VGroup(h, b), shift=DOWN * 0.2))]
            return h, b, AnimationGroup(*anims, run_time=0.9)

        # S10.1
        c = chip("malloc(100)").move_to(P3(-3.9, 1.2))
        self.say("Now the program asks for a hundred bytes. There's only one free chunk, so it's chosen, and split.",
                 stu.change("curious"), FadeIn(c), late(2.0, Indicate(fh, color=CPU_COLOR, scale_factor=1.03)))
        # S10.2
        h1, b1, a1 = alloc(0, 3980)
        br = Brace(VGroup(h1, b1), RIGHT, buff=0.1, color=CPU_COLOR)
        bt = label("108", 20, CPU_COLOR).next_to(br, RIGHT, buff=0.1)
        ptr = ptr_to(col, "ptr", b1.get_top()[1] - 0.05)
        ptr.shift(DOWN * 0.0)
        with self.narrate("The first part gets an eight-byte header plus the hundred bytes, so one hundred and eight bytes in "
                          "all. The library returns a pointer just past the header."):
            self.play(a1)
            self.play(FadeIn(br), FadeIn(bt), run_time=0.5)
            self.wait(2.6)
            self.play(FadeOut(br), FadeOut(bt), run_time=0.4)
            self.play(FadeIn(ptr), run_time=0.5)
        # S10.3
        an1 = ann("100 bytes allocated", b1.get_y())
        self.say("The rest stays free, and the single node shrinks: 4088 minus 108, that's 3980.",
                 late(1.6, fh.retext(0, "size: 3980")), late(2.6, FadeIn(an1)))
        # S10.4
        h2, b2, a2 = alloc(1, 3872)
        with self.narrate("Two more requests of a hundred bytes each."):
            self.play(FadeOut(ptr), FadeOut(c), run_time=0.4)
            self.play(a2)
            an2 = ann("100 bytes allocated", b2.get_y())
            self.play(fh.retext(0, "size: 3872"), FadeIn(an2), run_time=0.5)
            h3, b3, a3 = alloc(2, 3764)
            self.play(a3)
            an3 = ann("100 bytes allocated", b3.get_y())
            self.play(fh.retext(0, "size: 3764"), FadeIn(an3), run_time=0.5)
        # S10.5
        grp = VGroup(h1, b1, h2, b2, h3, b3)
        br2 = Brace(grp, LEFT, buff=0.08, color=CPU_COLOR)
        bt2 = label("324 bytes", 18, CPU_COLOR).next_to(br2, LEFT, buff=0.1)
        self.say("Now the first three hundred and twenty-four bytes of the heap are allocated: three headers, three "
                 "hundred-byte regions.", late(1.0, FadeIn(br2)), late(1.0, FadeIn(bt2)))
        # S10.6
        tail = ann("free 3764-byte chunk", (fh.get_bottom()[1] + COL_BOT) / 2)
        with self.narrate("The free list is still dull: one node, pointed to by head, now 3764 bytes."):
            self.play(FadeOut(br2), FadeOut(bt2), run_time=0.4)
            self.play(Indicate(hd, color=CPU_COLOR), FadeIn(tail), run_time=0.9)
