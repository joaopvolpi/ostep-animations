import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

GX = -3.0


class S11Grain(Ep16Scene):
    def construct(self):
        stu, prof = self.world("excited", "happy")
        v, p = vseg(), phys(with26=True)
        t = table(4)
        self.add(v, p, t)
        self.solid(v, p, t)
        # coarse blocks
        hs = (("code", 0.8), ("heap", 1.0), ("stack", 0.8))
        coarse = VGroup(*[Rectangle(width=1.2, height=h).set_fill(seg_shade(n), 1).set_stroke(MEM_COLOR, 2.5) for n, h in hs])
        coarse.arrange(DOWN, buff=0).move_to(P3(GX, 0.6))
        names = VGroup(*[label(n, 16).move_to(r) for (n, _), r in zip(hs, coarse)])
        cap = label("coarse", 18, DIM).next_to(coarse, DOWN, buff=0.15)
        self.solid(coarse)
        # S11.1
        self.say("So far we have three big segments: code, heap, stack. That's coarse-grained segmentation.",
                 FadeOut(VGroup(v, t), run_time=0.6), late(0.6, FadeIn(VGroup(coarse, names))), late(1.2, FadeIn(cap)))
        # S11.2
        kinds = ("code", "heap", "stack")
        slices = VGroup(*[Rectangle(width=1.2, height=0.17).set_fill(seg_shade(kinds[i % 3]), 1).set_stroke(MEM_COLOR, 1.5)
                          for i in range(12)]).arrange(DOWN, buff=0.05).move_to(coarse)
        cap2 = label("fine: Multics", 18, DIM).move_to(cap)
        self.say("Some early systems, like Multics, went fine-grained: lots of small segments.",
                 late(1.0, AnimationGroup(ReplacementTransform(coarse, slices), FadeOut(names), Transform(cap, cap2), run_time=1.2)),
                 late(2.6, self.terms.note("fine-grained")))
        # S11.3
        head = label("SEGMENT TABLE", 15, DIM, weight=BOLD)
        rows = VGroup(*[mono_text(s, 14) for s in ("seg 0 · base · size", "seg 1 · base · size", "seg 2 · base · size", "...",
                                                    "seg 999 · base · size")]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        body = VGroup(head, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        box = RoundedRectangle(width=body.width + 0.4, height=body.height + 0.35, corner_radius=0.12).set_fill(CARD_FILL, 1)
        box.set_stroke(DIM, 2.5)
        card = VGroup(box, body.move_to(box)).move_to(P3(0.2, 0.6))
        fr = p.region("free", 2)
        blk_r = Rectangle(width=fr.width - 0.2, height=fr.height * 0.45).set_fill(CARD_FILL, 1).set_stroke(DIM, 2)
        blk_r.move_to(fr)
        blk_t = label("seg table", 12, TEXT).move_to(blk_r)
        blk = VGroup(blk_r, blk_t)
        self.allow_overlap(blk, p, "the segment table lives inside physical memory")
        self.mover(card)
        with self.narrate("That needs a segment table stored in memory."):
            self.play(FadeIn(card, shift=UP * 0.15), run_time=0.6)
            self.wait(0.6)
            self.play(ReplacementTransform(card, blk), run_time=1.0)
        # S11.4
        tag = label("B5000: thousands of segments", 18).move_to(P3(GX, -1.35))
        self.say("The Burroughs B5000 supported thousands of segments, and expected the compiler to chop code and data into them.",
                 late(1.0, FadeIn(tag, shift=UP * 0.1)))
        # S11.5
        used = (0, 2, 5, 7, 10)
        self.say("The hope was that with fine-grained segments the OS could learn which ones are in use, and use main memory "
                 "more effectively.",
                 prof.change("explaining"),
                 late(1.5, AnimationGroup(*[s.animate.set_opacity(1 if i in used else 0.25) for i, s in enumerate(slices)],
                                          run_time=1.0)))
        # S11.6
        self.beat(0.3)
        self.play(FadeOut(VGroup(slices, cap, tag, blk)), run_time=0.6)
