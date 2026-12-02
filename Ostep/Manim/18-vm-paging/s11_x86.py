import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S11X86(Ep18Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        t = table10_end()
        self.solid(t)
        self.add(t)
        bar = X86PTE().move_to(P3(0, 0.9))
        self.solid(bar)
        # S11.1
        row = VGroup(*[c.copy() for c in t.cells[1]], *[x.copy() for x in t.texts[1]])
        with self.narrate("Here's a real one: a PTE from the x86."):
            self.add(row)
            self.play(row.animate.shift(UP * 0.5), FadeOut(t), run_time=0.7)
            self.play(ReplacementTransform(row, bar), run_time=1.0)
        # S11.2
        with self.narrate("A present bit, P. A read/write bit. A user/supervisor bit, so user-mode code can be kept out of a page."):
            self.play(bar.glow("P", MEM_COLOR), run_time=0.5)
            self.wait(1.0)
            self.play(bar.glow("R/W", MEM_COLOR), run_time=0.5)
            self.wait(0.8)
            self.play(bar.glow("U/S", MEM_COLOR), run_time=0.5)
        # S11.3
        self.say("A few bits for how the hardware caches the page.", late(0.6, bar.glow(["PWT", "PCD", "PAT", "G"], DIM)))
        # S11.4
        with self.narrate("The accessed bit, A, and the dirty bit, D. And the frame number itself."):
            self.play(bar.glow(["A", "D"], YELLOW), run_time=0.5)
            self.wait(1.2)
            self.play(bar.glow("PFN", CORAL), run_time=0.5)
        # S11.5
        q = question_mark(0.45).move_to(P3(5.1, 1.85))
        self.say("Wait. Where's the valid bit?", stu.change("confused"), late(0.5, GrowFromCenter(q)), min_time=1.6)
        # S11.6
        p = bar.field("P")
        top = p.get_bottom() + DOWN * 0.42
        l1 = label("on disk", 16, TEXT).move_to(P3(4.0, -0.55))
        l2 = label("invalid", 16, TEXT).move_to(P3(5.6, -0.55))
        a1 = Arrow(top, l1.get_top() + UP * 0.05, buff=0.02, stroke_width=3, tip_length=0.12, color=DIM)
        a2 = Arrow(top, l2.get_top() + UP * 0.05, buff=0.02, stroke_width=3, tip_length=0.12, color=DIM)
        with self.narrate("There isn't one. On x86, if P is zero, the page may be valid but on disk, or not valid at all. "
                          "The access traps, and the OS checks its own records to tell which."):
            self.play(prof.change("thinking"), FadeOut(q), run_time=0.6)
            self.wait(0.6)
            self.play(bar.show_value("P", 0, KERNEL_COLOR), run_time=0.4)
            self.wait(0.6)
            self.play(GrowArrow(a1), FadeIn(l1), run_time=0.6)
            self.wait(0.6)
            self.play(GrowArrow(a2), FadeIn(l2), run_time=0.6)
        # S11.7
        with self.narrate("Hardware often gives the minimum, and the OS builds the full service on top."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(2.0)
            self.play(FadeOut(VGroup(bar, a1, a2, l1, l2)), run_time=0.6)
