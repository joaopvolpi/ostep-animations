import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s19_inverted import INV_ENTRIES, phys8, PH19_END  # noqa: E402


def phys_after_s19():
    ph = phys8()
    ph.shift(PH19_END - ph.cells.get_center())
    for k, e in enumerate(INV_ENTRIES):
        if e:
            ph.place_now(k, "", e[0])
    return ph


class S20Swap(Ep20Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        ph = phys_after_s19()
        self.add(ph)
        # S20.1
        self.say("One last assumption to relax. So far we've assumed page tables live in kernel-owned physical memory.",
                 late(1.5, AnimationGroup(ph.fill_frame(2, "PT", KERNEL_COLOR), ph.fill_frame(7, "PT", KERNEL_COLOR), run_time=0.8)))
        # S20.2
        self.say("Even with all our tricks, they might still be too big to fit in memory at once.",
                 LaggedStart(*[ph.fill_frame(k, "PT", KERNEL_COLOR) for k in (4, 5, 6)], lag_ratio=0.3, run_time=1.4),
                 late(1.8, Indicate(ph, color=RED, scale_factor=1.03)))
        # S20.3
        disk = Disk(width=1.6, height=1.4).move_to(P3(-1.6, -0.2))
        self.solid(disk)
        self.say("So some systems place page tables in kernel virtual memory.",
                 FadeIn(disk), late(1.5, self.terms.note("kernel virtual memory")))
        # S20.4
        tile = ph.cells[5].copy().set_fill(KERNEL_COLOR, 1)
        tag = ep_tag("→ Ep. 21").move_to(P3(-1.6, -1.55))
        self.say("Then, when memory gets tight, parts of the page tables themselves can be swapped out to disk. We'll come back to this once we know how to move pages in and out of memory.",
                 late(2.0, AnimationGroup(FadeIn(tile, run_time=0.1),
                                          late(0.1, AnimationGroup(tile.animate(run_time=1.2).move_to(disk.top_point()).scale(0.5),
                                                                   ph.clear_frame(5))),
                                          late(1.35, AnimationGroup(FadeOut(tile, run_time=0.3), disk.spin(1, run_time=1.0))))),
                 late(5.5, FadeIn(tag)))
        # S20.5
        self.play(FadeOut(VGroup(ph, disk, tag)), run_time=0.6)
        self.beat(0.3)
