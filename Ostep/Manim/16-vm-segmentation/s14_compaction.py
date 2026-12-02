import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s13_external import counter_parts  # noqa: E402


class S14Compaction(Ep16Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "neutral")
        self.add(self.terms.docked_now("external fragmentation"))
        f = frag()
        cnt = counter_parts()
        d = request_d()
        self.add(f, cnt, d)
        self.solid(f, d)
        # S14.1
        names = ("A", "B", "C")
        old = ("16K", "40K", "56K")
        new = ("8K", "24K", "32K")
        tags = VGroup(*[mono_text(s, 14, DIM).next_to(f.block(n), RIGHT, buff=0.12) for n, s in zip(names, old)])
        comp = label("compacted", 16, DIM).next_to(f, DOWN, buff=0.12)
        with self.narrate("One fix is compaction. Stop the processes, copy their segments into one contiguous region, update their "
                          "segment registers. Now there's one big free extent."):
            self.play(prof.change("explaining"), FadeOut(cnt), run_time=0.6)
            self.play(self.terms.note("compaction"))
            self.play(FadeIn(tags), run_time=0.4)
            self.wait(1.0)
            self.play(f.relayout(FRAG_COMPACT, run_time=1.6),
                      *[tg.animate.move_to(P3(tg.get_x(), (f.kb_y(a) + f.kb_y(b)) / 2))
                        for tg, (_, a, b) in zip(tags, FRAG_COMPACT[1:])], run_time=1.6)
            newt = VGroup(*[mono_text(s, 14, DIM).move_to(tg) for tg, s in zip(tags, new)])
            self.play(*[Transform(a, b) for a, b in zip(tags, newt)], run_time=0.5)
            self.wait(0.6)
            self.play(FadeIn(comp), run_time=0.4)
        # S14.2
        sw = stopwatch_icon(0.4).move_to(P3(2.4, -0.8))
        self.say("But copying is memory-intensive and burns processor time.", prof.change("worried"), FadeOut(tags, run_time=0.4),
                 late(0.6, FadeIn(sw)), late(1.2, Rotate(sw, angle=-TAU, run_time=1.4)))
        # S14.3
        bb = f.block("B")
        seam = Line(bb.get_corner(DL), bb.get_corner(DR)).set_stroke(RED, 6)
        with self.narrate("And, ironically, packed segments have no room to grow."):
            self.play(FadeOut(sw), run_time=0.4)
            self.play(bb.animate.shift(DOWN * 0.12), run_time=0.4)
            self.play(FadeIn(seam), run_time=0.15)
            self.play(bb.animate.shift(UP * 0.12), FadeOut(seam), run_time=0.4)
        # S14.4
        chips = VGroup(*[label(s, 22) for s in ("best-fit", "worst-fit", "first-fit", "buddy")])
        for c, y in zip(chips, (1.2, 0.5, -0.2, -0.9)):
            c.move_to(P3(2.6, y))
        drop = P3(f.outline.get_x(), (f.kb_y(40) + f.kb_y(60)) / 2)
        self.mover(d)
        with self.narrate("The other fix is a smarter free-list algorithm: best-fit, worst-fit, first-fit, the buddy algorithm, "
                          "literally hundreds of them."):
            self.play(d.animate.move_to(drop), run_time=0.8)
            self.wait(0.5)
            self.play(FadeOut(d), FadeOut(comp), run_time=0.4)
            self.play(f.relayout(FRAG_ORIG, run_time=1.0))
            for c in chips:
                self.play(FadeIn(c, shift=LEFT * 0.1), run_time=0.35)
        # S14.5
        tip = TipCard("If 1000 solutions exist, no great one does.", width=4.8, font_size=22).move_to(P3(2.2, 0.3))
        with self.narrate("No matter how smart, external fragmentation still exists. A good algorithm only minimizes it. "
                          "As the book puts it: if a thousand solutions exist, no great one does."):
            self.wait(3.0)
            self.play(FadeOut(chips), run_time=0.4)
            self.wait(1.4)
            self.play(tip.slide_in(), run_time=0.8)
        # S14.6
        self.beat(0.6)
        self.play(tip.slide_out(), run_time=0.6)
