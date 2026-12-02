import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S06NotZero(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        a = as_a()
        t1, t2 = as_tags(a)
        self.add(a, t1, t2)
        ph = physical_64kb(slots=("OS", None, None, None)).move_to(P3(4.7, 0.5))
        self.solid(a, ph)
        # S06.1
        self.say("Here's the problem. From the program's point of view, its address space starts at zero and goes up to sixteen kilobytes.",
                 FadeOut(t1), FadeOut(t2), late(3.0, Indicate(a.addresses[0], color=CPU_COLOR)),
                 late(4.0, Indicate(a.end_address, color=CPU_COLOR)))
        # S06.2
        self.say("But the OS wants to put the process somewhere else, and not necessarily at zero.", late(0.8, FadeIn(ph)))
        # S06.3
        cp, fly = memory_copy_fly(a, ph.slot(2), run_time=1.8)
        self.allow_overlap(cp, ph, "the copy lands on the slot")
        with self.narrate("In this physical memory of sixty-four kilobytes, the OS keeps the first sixteen for itself, and puts our process "
                          "at thirty-two kilobytes."):
            self.play(Indicate(VGroup(ph.cells[0], ph.texts[0]), color=TEXT, scale_factor=1.0), run_time=1.0)
            self.wait(1.4)
            self.play(fly)
            self.play(ph.fill_slot(2, "A"), FadeOut(cp), Indicate(ph.addresses[2], color=CPU_COLOR), run_time=0.8)
        # S06.4
        chip = AddressChip("128").next_to(a.code, RIGHT, buff=0.3)
        self.say("So when the program asks for address 128…", stu.change("confused"), late(1.0, FadeIn(chip, scale=0.6)))
        # S06.5
        eye = EyeIcon(0.4, opened=False).move_to(P3(-3.8, 1.9))
        dest = P3(ph.slot(2).get_center()[0], ph.slot_y(2, 0.12))
        self.allow_overlap(chip, ph, "the chip lands on A's slot")
        with self.narrate("…it has to actually reach 32,896. We need to relocate the process, and do it transparently: the program must "
                          "never notice."):
            self.play(chip.animate(path_arc=-0.5).move_to(dest), run_time=1.0)
            self.play(chip.retext("32,896", "physical"), run_time=0.3)
            self.play(FadeOut(chip), run_time=0.3)
            self.wait(1.2)
            self.play(self.terms.note("transparency"), FadeIn(eye), run_time=0.6)
            self.play(eye.open_lids(), run_time=0.3)
            self.play(eye.look_at(P3(-8, 3)), run_time=0.4)
            self.play(eye.close_lids(), run_time=0.3)
            self.play(FadeOut(eye), run_time=0.3)
