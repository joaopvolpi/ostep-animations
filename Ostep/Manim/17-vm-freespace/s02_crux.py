import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Crux(Ep17Scene):
    def construct(self):
        stu, prof = self.world("surprised", "explaining", mode="dialogue", strip=False)
        # S02.1
        boxes = VGroup(*[Square(0.5) for _ in range(6)]).arrange(RIGHT, buff=0.08).move_to(P3(-3.3, 1.0))
        hatches = VGroup()
        for i, b in enumerate(boxes):
            b.set_stroke(MEM_COLOR, 2.5).set_fill(opacity=0)
            if i in (1, 4, 5):
                h = hatch_rect(0.46, 0.46, color=DIM, spacing=0.12, stroke_width=1.0, fill=BG).move_to(b)
                hatches.add(h)
        left = VGroup(hatches, boxes)
        nums = VGroup(*[Text(str(i), font_size=16, color=DIM).next_to(b, UP, buff=0.06) for i, b in enumerate(boxes)])
        glyph = mono_text("free → 1 → 4 → 5", 18, TEXT).move_to(P3(-3.3, 0.3))
        self.solid(left)
        with self.narrate("If every request were the same size, this would be easy. Chop memory into equal pieces, keep a list "
                          "of the free ones, and hand out the first."):
            self.play(*host_mode_anims(stu, prof, "corner", run_time=0.9))
            self.play(FadeIn(left), FadeIn(nums), run_time=0.8)
            self.play(Write(glyph), run_time=1.0)
            self.wait(1.4)
            fill1 = Square(0.42).set_fill(CORAL, 0.85).set_stroke(outline_of(CORAL), 2).move_to(boxes[1])
            self.allow_overlap(fill1, left, "the handed-out piece covers its box")
            self.play(FadeIn(fill1, scale=0.6), run_time=0.6)
        # S02.2
        tk = tick_mark(0.3).move_to(P3(-4.1, -0.35))
        tag = ep_tag("→ Ep. 18").next_to(tk, RIGHT, buff=0.3)
        self.say("We'll do exactly that soon, and it has a name: paging.", FadeIn(tk), late(0.6, FadeIn(tag)))
        # S02.3
        widths = (0.3, 1.2, 0.5, 0.9, 0.35, 0.75)
        kinds = (1, 0, 1, 0, 1, 0)
        blocks = VGroup()
        for w, k in zip(widths, kinds):
            if k:
                r = Rectangle(width=w, height=0.5).set_fill(CORAL, 0.75).set_stroke(outline_of(CORAL), 2)
                blocks.add(r)
            else:
                h = hatch_rect(w - 0.04, 0.46, color=DIM, spacing=0.12, stroke_width=1.0, fill=BG)
                fr = Rectangle(width=w, height=0.5).set_stroke(MEM_COLOR, 2.5)
                blocks.add(VGroup(h, fr))
        blocks.arrange(RIGHT, buff=0.0).move_to(P3(3.3, 1.0))
        self.solid(blocks)
        self.say("The hard and interesting case is when requests come in every size.", stu.change("curious"),
                 LaggedStart(*[FadeIn(b, shift=DOWN * 0.1) for b in blocks], lag_ratio=0.25, run_time=1.6))
        # S02.4
        l1 = label("malloc library (heap)", 20).move_to(P3(3.3, 0.25))
        l2 = label("OS (segments)", 20).move_to(P3(3.3, -0.2))
        with self.narrate("And that happens in two places we already know: inside a malloc library, which manages a process's "
                          "heap, and inside an OS that uses segmentation to place segments in physical memory."):
            self.wait(2.6)
            self.play(Write(l1), run_time=0.7)
            self.wait(2.4)
            self.play(Write(l2), run_time=0.6)
            self.wait(1.6)
            self.play(FadeOut(VGroup(left, nums, glyph, fill1, tk, tag, blocks, l1, l2)), run_time=0.6)
        # S02.5 / S02.6
        card = crux_card().move_to(P3(0, 0.3))
        self.say_crux(card, lead="So here's what we need to figure out: {q}", dock=True, hold=0.6)
        finish_strip(self, card)
