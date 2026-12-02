import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S04Placing(Ep18Scene):
    def construct(self):
        stu, prof = self.world("surprised", "happy")
        a = as4()
        m = phys8(placed=False)
        self.solid(a, m)
        self.add(a, m)
        fl = FreeFrameList().move_to(P3(-0.3, -1.9))
        self.solid(fl)
        # S04.1
        self.say("Now the OS places the process. Frame zero is reserved for the OS itself.",
                 late(2.0, m.highlight_frame(0, color=KERNEL_COLOR)))
        # S04.2
        self.say("The OS needs four free frames, and finding them is easy: it keeps a free list of all free frames, "
                 "and grabs the first four off it.", late(1.5, FadeIn(fl, shift=UP * 0.15)), late(4.0, fl.lift([2, 3, 5, 7])))
        # S04.3
        with self.narrate("Virtual page zero goes to frame three. Page one to frame seven. Page two to frame five. "
                          "Page three to frame two."):
            for vp, pf in PLACE.items():
                tile = a.page_tile(vp)
                self.allow_overlap(tile, m, "a page lands in its frame")
                self.allow_overlap(tile, a, "the copy leaves from its page")
                self.play(m.place(tile, pf, f"page {vp}", CORAL), fl.take_frame(pf), run_time=1.3)
                self.wait(0.8)
        # S04.4
        self.say("Frames one, four and six stay free.",
                 LaggedStart(*[m.highlight_frame(i, color=MEM_COLOR) for i in (1, 4, 6)], lag_ratio=0.3, run_time=1.4))
        # S04.5
        self.say("And they're all scrambled! Page one is way down at the bottom.", stu.change("excited"),
                 late(1.5, m.highlight_frame(7)))
        # S04.6
        t1 = label("simplicity", 22, TEXT).move_to(P3(-0.3, 1.2))
        self.say("Doesn't matter. Any page fits in any frame. That's the first advantage: simplicity of free-space management. "
                 "No hunting for a hole that's big enough. Every hole is big enough.",
                 prof.change("proud"), late(3.6, FadeIn(t1, shift=UP * 0.1)))
        # S04.7
        t2 = label("flexibility", 22, TEXT).move_to(P3(-0.3, 0.4))
        self.say("The second advantage is flexibility.", FadeOut(fl), late(0.8, FadeIn(t2, shift=UP * 0.1)))
        # S04.8
        with self.narrate("Paging makes no assumptions about how the process uses its address space, like which way the heap "
                          "and stack grow. Each page is placed on its own."):
            self.play(LaggedStart(*[m.highlight_frame(pf, color=CORAL) for pf in PLACE.values()], lag_ratio=0.4), run_time=2.4)
            self.wait(3.0)
            self.play(FadeOut(t1), FadeOut(t2), run_time=0.6)
