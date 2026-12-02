import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

ROWS_Y = (1.9, 1.0, 0.1, -0.8)


def bar(width, text, cx, row):
    return BuddyBar(width, text).move_to(P3(cx, ROWS_Y[row]))


def link(parent, child):
    a = parent.get_bottom() + DOWN * 0.02
    a[0] = child.get_x()
    return Arrow(a, child.get_top() + UP * 0.02, buff=0, stroke_width=2.5, tip_length=0.1,
                 max_tip_length_to_length_ratio=0.5).set_color(DIM)


def bits(prefix, b, hi):
    parts = VGroup(mono_text(prefix, 22, TEXT))
    for i, ch in enumerate(b):
        parts.add(mono_text(ch, 22, CPU_COLOR if i == hi else TEXT))
    parts.arrange(RIGHT, buff=0.04)
    parts[1].shift(RIGHT * 0.12)
    for p in parts[2:]:
        p.shift(RIGHT * 0.12)
    return parts


class S16Buddy(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        # S16.1
        with self.narrate("The second idea starts from what we saw with the thirty-byte heap: coalescing is critical. So why not "
                          "design the allocator around making coalescing simple? That's the binary buddy allocator."):
            self.wait(6.6)
            self.play(self.terms.show("binary buddy allocator", size=46))
        # S16.2
        b64 = bar(8.0, "64KB", 0, 0)
        self.solid(b64)
        self.say("Think of free memory as one big space of size two to the N. Here, sixty-four kilobytes.", late(2.0, Create(b64)))
        # S16.3
        c = chip("malloc(7KB)").move_to(P3(2.6, -0.8))
        self.say("A request comes for seven kilobytes.", FadeIn(c, shift=LEFT * 0.2), min_time=2.0)
        # S16.4
        b32 = [bar(4.0, "32KB", -2, 1), bar(4.0, "32KB", 2, 1)]
        b16 = [bar(2.0, "16KB", -3, 2), bar(2.0, "16KB", -1, 2)]
        b8 = [bar(1.0, "8KB", -3.5, 3), bar(1.0, "8KB", -2.5, 3)]
        for g in b32 + b16 + b8:
            self.solid(g)
        l32 = VGroup(*[link(b64, b) for b in b32])
        l16 = VGroup(*[link(b32[0], b) for b in b16])
        l8 = VGroup(*[link(b16[0], b) for b in b8])
        used = b8[0].used_overlay(7 / 8)
        self.allow_overlap(used, b8[0], "allocated part of the block")
        self.allow_overlap(c, None, "the request flies into its block")

        def split(parent, kids, links):
            return AnimationGroup(Indicate(parent.frame, color=CPU_COLOR, scale_factor=1.0),
                                  *[FadeIn(k, shift=DOWN * 0.4) for k in kids], *[GrowArrow(l) for l in links],
                                  run_time=0.9)

        with self.narrate("The allocator divides free space by two, again and again, until a block is just big enough. "
                          "Sixty-four becomes two thirty-twos. Thirty-two becomes two sixteens. Sixteen becomes two eights. One "
                          "more split would be too small. So the leftmost eight-kilobyte block goes to the user."):
            self.wait(4.4)
            self.play(split(b64, b32, l32))
            self.wait(0.9)
            self.play(split(b32[0], b16, l16))
            self.wait(0.9)
            self.play(split(b16[0], b8, l8))
            self.wait(2.6)
            self.play(c.animate.move_to(b8[0]).scale(0.3).set_opacity(0), FadeIn(used), run_time=0.8)
            self.remove(c)
        # S16.5
        sliver = SurroundingRectangle(VGroup(b8[0].frame), buff=0.0).set_stroke(opacity=0)
        sliver_pt = b8[0].frame.get_right() + LEFT * (b8[0].w / 16)
        ring = Circle(radius=0.2).set_stroke(KERNEL_COLOR, 3).move_to(sliver_pt)
        self.allow_overlap(ring, None, "marks the wasted kilobyte")
        self.say("It asked for seven and got eight.", stu.change("curious"), late(0.5, Create(ring)), min_time=2.0)
        # S16.6
        self.say("Internal fragmentation. You can only hand out power-of-two blocks.", prof.change("explaining"),
                 late(2.5, FadeOut(ring)))
        # S16.7
        with self.narrate("The beauty is in free. When the eight-kilobyte block comes back, the allocator checks its buddy, the "
                          "other eight. Free? Merge into sixteen. Is that sixteen's buddy free? Merge into thirty-two. And so "
                          "on, up the tree, until the whole space is restored or a buddy is in use."):
            self.wait(1.2)
            self.play(FadeOut(used), run_time=0.5)
            self.wait(1.0)
            self.play(Indicate(b8[1].frame, color=CPU_COLOR, scale_factor=1.0), run_time=0.7)
            self.wait(0.6)
            self.play(*[FadeOut(b, shift=UP * 0.5) for b in b8], FadeOut(l8), Indicate(b16[0].frame, color=GREEN_OK, scale_factor=1.0),
                      run_time=0.8)
            self.wait(1.0)
            self.play(Indicate(b16[1].frame, color=CPU_COLOR, scale_factor=1.0), run_time=0.6)
            self.play(*[FadeOut(b, shift=UP * 0.5) for b in b16], FadeOut(l16), Indicate(b32[0].frame, color=GREEN_OK, scale_factor=1.0),
                      run_time=0.8)
            self.wait(1.4)
            self.play(*[FadeOut(b, shift=UP * 0.5) for b in b32], FadeOut(l32), Indicate(b64.frame, color=GREEN_OK, scale_factor=1.0),
                      run_time=0.8)
        # S16.8
        l1 = bits("0KB =", "000000", 2).move_to(P3(2.4, -0.55))
        l2 = bits("8KB =", "001000", 2).move_to(P3(2.4, -1.15))
        l2.align_to(l1, LEFT)
        with self.narrate("And finding a buddy is cheap. The addresses of two buddies differ by a single bit, and which bit depends "
                          "on the level in the tree."):
            self.play(FadeIn(l1), run_time=0.5)
            self.play(FadeIn(l2), run_time=0.5)
            self.play(Indicate(VGroup(l1[3], l2[3]), color=CPU_COLOR, scale_factor=1.4), run_time=0.8)
            self.wait(3.2)
            self.play(FadeOut(VGroup(b64, l1, l2)), run_time=0.7)
