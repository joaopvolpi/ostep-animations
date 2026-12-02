import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10Bounds(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        st = stage(show_bounds=False)
        self.add(st, st.formula)
        self.solid(st.as_col, st.phys, st.mmu)
        start = st.chip_start()
        # S10.1
        self.say('The book said "base and bounds". Where are the bounds?', stu.change("curious"))
        # S10.2
        set_b = st.mmu.set_bounds("16 KB")
        st.mmu.bounds_val.set_z_index(1)  # show_bounds_parts re-layers the cell over the value
        self.say("The second register is the bounds register, sometimes called the limit. It's there for protection.",
                 prof.change("explaining"), late(0.4, self.terms.note("bounds register")),
                 late(0.6, st.mmu.show_bounds_parts()), late(1.6, set_b))
        # S10.3
        c1 = AddressChip("15 KB")
        self.allow_overlap(c1, None, "moving chip")
        with self.narrate("Before translating, the hardware checks: is this virtual address inside the address space?"):
            self.wait(0.8)
            self.play(st.mmu.translate(c1, start, st.phys_point(2, 0.9), "47 KB", run_time=3.0))
            self.play(FadeOut(c1), run_time=0.3)
        # S10.4
        c2 = AddressChip("17 KB")
        self.allow_overlap(c2, None, "moving chip")
        bolt = bolt_glyph(0.5, RED).move_to(st.mmu.box.get_bottom() + DOWN * 0.45 + LEFT * 0.6)
        with self.narrate("If the virtual address is greater than or equal to the bounds, or negative, the CPU raises an exception, "
                          "and the process is probably terminated."):
            self.wait(1.0)
            self.play(st.mmu.translate(c2, start, start, "", ok=False, run_time=2.2))
            self.play(FadeIn(bolt, scale=1.5), st.proc.change("blocked"), self.terms.note("exception"), run_time=0.6)
            self.play(FadeOut(bolt), run_time=0.4)
        # S10.5
        self.say("In our example the bounds is sixteen kilobytes.", st.proc.change("running"),
                 late(0.8, Indicate(VGroup(st.mmu.bounds_cell, st.mmu.bounds_val), color=KERNEL_COLOR, scale_factor=1.1)))
