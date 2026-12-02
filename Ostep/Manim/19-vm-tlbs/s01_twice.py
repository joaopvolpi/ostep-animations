import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S01Twice(Ep19Scene):
    def construct(self):
        self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        stu, prof = host_pair("dialogue", "neutral", "neutral")
        cpu = CPU(size=0.8).move_to(P3(-4.8, 1.5))
        mem = phys_mem(width=1.4, frame_h=0.4).move_to(P3(4.9, 1.0))
        pt_lab = label("page table", 18, KERNEL_COLOR)
        self.solid(mem)
        cnt = TripCounter(0).move_to(P3(0, 2.0))
        # S01.1
        self.say("Last episode I finally understood paging. Chop memory into pages, keep a page table, done.",
                 Write(self.badge), FadeIn(stu), FadeIn(prof), late(0.5, stu.change("frustrated")),
                 late(1.0, FadeIn(cpu)), late(1.2, FadeIn(mem)))
        # S01.2
        self.say("Done and beautiful.", prof.change("happy"))

        def detour(name, data_frame, rt=1.0, first=False):
            chip = AddressChip(name).move_to(cpu.get_right() + RIGHT * 0.6)
            self.mover(chip)
            self.play(FadeIn(chip, scale=0.6), run_time=0.25 * rt)
            pt = mem.frame_center(0) + LEFT * 0.2
            self.play(chip.animate(path_arc=-0.5).move_to(pt), run_time=0.6 * rt)
            self.play(frame_flash(mem, 0, YELLOW), cnt.set(cnt.n + 1), run_time=0.3 * rt)
            self.play(chip.animate(path_arc=0.5).move_to(cpu.get_right() + RIGHT * 0.6), run_time=0.6 * rt)
            self.play(chip.animate(path_arc=-0.3).move_to(mem.frame_center(data_frame)), run_time=0.6 * rt)
            self.play(frame_flash(mem, data_frame, YELLOW), cnt.set(cnt.n + 1),
                      FadeOut(chip), run_time=0.3 * rt)

        # S01.3
        with self.narrate("Except… the page table lives in memory. So every time my program loads one number, the hardware "
                          "first has to load the page-table entry to find where that number is."):
            self.play(stu.change("confused"), FadeIn(cnt), run_time=0.6)
            self.wait(1.0)
            detour("load", 3, rt=1.4)
        # S01.4
        with self.narrate("Two memory accesses for every one you asked for. Including every instruction fetch."):
            self.play(prof.change("worried"), run_time=0.5)
            for nm, f in (("fetch", 2), ("load", 5), ("fetch", 2)):
                detour(nm, f, rt=0.55)
        # S01.5
        self.say("So paging makes everything twice as slow?", stu.change("sad"),
                 late(0.6, Indicate(cnt, color=MISS, scale_factor=1.15)))
        # S01.6
        with self.narrate("If nothing else changed, roughly, yes. Memory is already slow compared to the CPU. Paying that "
                          "trip twice, on every single reference, is prohibitively slow."):
            self.wait(5.0)
            self.play(FadeOut(cpu), FadeOut(mem), FadeOut(cnt), run_time=0.8)
