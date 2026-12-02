import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S01Air(Ep16Scene):
    def construct(self):
        self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        stu, prof = host_pair("dialogue", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        a = address_space_16kb(owner_color=CORAL, addresses=False).scale(0.55).move_to(P3(0, 1.28))
        self.solid(a)
        # S01.1
        with self.narrate("Last time we ended on that slot. Code and heap at the top, stack at the bottom, and a big empty middle."):
            self.play(Write(self.badge), FadeIn(stu), FadeIn(prof), run_time=0.8)
            self.play(stu.change("curious"), FadeIn(a), run_time=0.7)
            self.wait(1.5)
            self.play(Indicate(VGroup(a.free, a.hatch), color=TEXT, scale_factor=1.04), run_time=0.9)
        # S01.2
        tag = mono_text("16 KB", 24, TEXT).next_to(a, RIGHT, buff=0.35)
        self.say("Internal fragmentation. With base and bounds, the whole address space goes into physical memory, gap and all.",
                 prof.change("explaining"), late(1.0, FadeIn(tag, shift=LEFT * 0.1)))
        # S01.3
        self.say("It's sixteen kilobytes. Who cares about a few kilobytes of air?", stu.change("bored"))
        # S01.4: slivers
        code, heap, free, stack = a.cells
        top, bot = code.get_top()[1], stack.get_bottom()[1]
        s = 0.06
        fh = (top - bot) - 3 * s
        x = code.get_x()
        tag2 = mono_text("4 GB", 24, TEXT).move_to(tag, aligned_edge=LEFT)
        few = label("a few MB used", 18, DIM).next_to(P3(a.get_right()[0], top - 0.05), RIGHT, buff=0.3)
        fc = P3(x, top - 2 * s - fh / 2)
        with self.narrate("Nobody, at sixteen kilobytes. Now imagine a thirty-two-bit address space. Four gigabytes. "
                          "A typical program uses a few megabytes of it."):
            self.play(prof.change("worried"), run_time=0.6)
            self.wait(2.2)
            self.play(Transform(tag, tag2),
                      FadeOut(VGroup(a.texts[0], a.texts[1], a.texts[3]), run_time=0.5),
                      code.animate.stretch_to_fit_height(s).move_to(P3(x, top - s / 2)),
                      heap.animate.stretch_to_fit_height(s).move_to(P3(x, top - 1.5 * s)),
                      free.animate.stretch_to_fit_height(fh).move_to(fc),
                      a.hatch.animate.stretch_to_fit_height(fh - 0.04).move_to(fc),
                      a.brk.animate.move_to(P3(x, fc[1] - fh * 0.28)),
                      a.free_plate.animate.move_to(fc), a.texts[2].animate.move_to(fc),
                      stack.animate.stretch_to_fit_height(s).move_to(P3(x, bot + s / 2)),
                      run_time=1.4)
            a.texts.remove(a.texts[0], a.texts[1], a.texts[3])
            self.play(FadeIn(few, shift=LEFT * 0.1), run_time=0.5)
        # S01.5
        self.say("And base and bounds would still want all four gigabytes in memory?", stu.change("surprised"),
                 late(0.8, Indicate(a.frame, color=MEM_COLOR, scale_factor=1.03)))
        # S01.6
        with self.narrate("All of it, resident, for a program using a sliver. That's wasteful. And if the address space doesn't fit in memory "
                          "at all, the program can't even run. Base and bounds isn't as flexible as we'd like."):
            self.wait(6.0)
            self.play(FadeOut(VGroup(a, tag, few)), run_time=0.8)
