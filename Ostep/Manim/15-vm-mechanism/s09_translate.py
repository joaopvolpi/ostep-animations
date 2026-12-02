import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S09Translate(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        st = stage(show_bounds=False)
        self.add(st, st.formula)
        self.solid(st.as_col, st.phys, st.mmu)
        start = st.chip_start()
        # S09.1
        c1 = AddressChip("128")
        self.allow_overlap(c1, None, "a moving chip passes over the stage")
        with self.narrate("Let's trace it. The program counter is 128. The hardware needs the instruction, so it first adds the base: "
                          "128 plus 32,768 is 32,896. The memory fetches from there."):
            self.wait(2.0)
            self.play(st.mmu.translate(c1, start, st.phys_point(2, 0.12), "32,896", run_time=3.5))
            self.play(FadeOut(c1), run_time=0.3)
        # S09.2
        c2 = AddressChip("15 KB")
        data = AddressChip("3000", "physical")
        self.allow_overlap(c2, None, "moving chip")
        self.allow_overlap(data, None, "moving chip")
        with self.narrate("The instruction executes: load from virtual address fifteen kilobytes. Again the hardware adds the base. "
                          "Fifteen kilobytes plus thirty-two kilobytes is forty-seven kilobytes. That's where the 3000 really sits."):
            self.wait(1.2)
            self.play(st.mmu.translate(c2, start, st.phys_point(2, 0.9), "47 KB", run_time=3.5))
            self.play(FadeOut(c2), run_time=0.3)
            data.move_to(st.phys_point(2, 0.9))
            self.play(FadeIn(data), run_time=0.3)
            self.play(data.animate(path_arc=0.6).move_to(st.cpu.get_bottom() + DOWN * 0.3), run_time=1.2)
            self.play(FadeOut(data), run_time=0.3)
        # S09.3
        self.say("And the program has no idea any of this happened.", stu.change("curious"))
        # S09.4
        with self.narrate("None. It wrote 128 and 15K, and it saw its own data. That's the illusion. Because we translate at run time, "
                          "the technique is called dynamic relocation."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(4.0)
            self.play(self.terms.show("dynamic relocation"))
        # S09.5
        self.say("And because we can change the base later, even after the process has started, we can move address spaces around.",
                 late(1.5, Indicate(VGroup(st.mmu.base_cell, st.mmu.base_val), color=KERNEL_COLOR, scale_factor=1.1)),
                 late(3.0, Indicate(VGroup(st.phys.cells[2], st.phys.texts[2]), color=TEXT, scale_factor=1.0)))
