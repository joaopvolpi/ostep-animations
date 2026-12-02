import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S15BigPicture(Ep16Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "worried")
        f = frag()
        self.add(f)
        self.solid(f)
        split = IllusionSplit("what the process sees", "what really happens", at=0.0)
        v = SegAddressSpace(owner_color=CORAL).move_to(P3(-3.4, -0.25))
        p = SegPhys64().move_to(P3(3.0, -0.25))
        self.solid(v, p)
        arrows = VGroup(*[DashedLine(v.region(n).get_right() + RIGHT * 0.05, p.region(n).get_left() + LEFT * 0.75,
                                     dash_length=0.1).set_stroke(seg_shade(n) if n != "code" else MEM_COLOR, 2.5)
                          for n in ("code", "heap", "stack")])
        for a in arrows:
            a.set_stroke(interpolate_color(ManimColor(MEM_COLOR), ManimColor(WHITE), 0.25))
        self.mover(arrows)
        # S15.1
        self.say("Step back. Segmentation generalizes base and bounds. It supports sparse address spaces, because the gap between "
                 "the segments never touches physical memory.",
                 FadeOut(f, run_time=0.6), late(0.6, split.draw()), late(1.4, FadeIn(VGroup(v, p))),
                 late(3.0, LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.3, run_time=1.5)))
        # S15.2
        plus = VGroup(Circle(radius=0.2).set_fill(BG, 1).set_stroke(CPU_COLOR, 3),
                      Text("+", font_size=26, color=CPU_COLOR, weight=BOLD))
        plus[1].move_to(plus[0])
        plus.move_to(P3(0, -0.9))
        lock = Padlock(size=0.35, opened=True).move_to(P3(0, -1.7))
        self.allow_overlap(plus, split, "glyphs sit on the divider")
        self.allow_overlap(lock, split, "glyphs sit on the divider")
        self.say("It's fast: the arithmetic is easy and well suited to hardware. And it brings a fringe benefit: code sharing.",
                 late(0.4, FadeIn(plus, scale=0.6)), late(3.2, FadeIn(lock, scale=0.6)))
        # S15.3
        mini = FragColumn(FRAG_BLOCKS, width=0.8, height=2.4, addresses=False).move_to(P3(-2.6, 0.5))
        cap1 = label("external fragmentation", 20).next_to(mini, DOWN, buff=0.2)
        self.solid(mini)
        self.say("But two problems remain. First, external fragmentation: variable-sized segments chop free memory into odd-sized pieces.",
                 FadeOut(VGroup(split, arrows, plus, lock, v, p), run_time=0.6), late(0.8, FadeIn(VGroup(mini, cap1))))
        # S15.4
        heap = VGroup()
        cells = VGroup(*[Rectangle(width=0.9, height=0.2) for _ in range(12)]).arrange(DOWN, buff=0).move_to(P3(2.6, 0.5))
        lit = (1, 6, 10)
        hatches = VGroup()
        for i, c in enumerate(cells):
            c.set_stroke(MEM_COLOR, 1.5)
            if i in lit:
                c.set_fill(seg_shade("heap"), 1)
            else:
                c.set_fill(BG, 1)
                hatches.add(hatch_rect(0.86, 0.16, color=DIM, spacing=0.12, stroke_width=1.0, fill=BG).move_to(c))
        frame = SurroundingRectangle(cells, buff=0).set_stroke(MEM_COLOR, 3)
        heap.add(cells, hatches, frame)
        hl = label("heap", 16, DIM).next_to(frame, UP, buff=0.1)
        cap2 = label("sparse heap: all of it in memory", 20).next_to(frame, DOWN, buff=0.2)
        self.solid(heap)
        self.say("Second, and maybe worse, it still isn't flexible enough. A big heap that's only sparsely used is still one segment, "
                 "and the whole segment must be in memory.",
                 late(0.8, FadeIn(VGroup(heap, hl, cap2))), late(5.0, Indicate(hatches, color=CPU_COLOR, scale_factor=1.0)))
        # S15.5
        self.say("So we fixed the hole between the segments, but not the holes inside them.", stu.change("sad"))
        # S15.6
        with self.narrate("Exactly. If the program doesn't use memory the way the segments expect, segmentation doesn't work very well."):
            self.play(prof.change("thinking"), run_time=0.6)
            self.wait(3.6)
            self.play(FadeOut(VGroup(mini, cap1, heap, hl, cap2)), run_time=0.6)
