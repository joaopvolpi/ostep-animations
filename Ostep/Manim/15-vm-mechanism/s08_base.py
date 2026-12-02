import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S08Base(Ep15Scene):
    def construct(self):
        stu, prof = self.world("excited", "worried")
        st = stage(show_bounds=False, base="")
        self.add(st.as_col, st.phys)
        self.solid(st.as_col, st.phys, st.mmu)
        # S08.1
        self.say("The idea comes from the first time-sharing machines of the late nineteen-fifties. The hardware gets two registers per CPU.",
                 prof.change("explaining"), stu.change("curious"), late(1.5, FadeIn(VGroup(st.cpu, st.proc, st.mmu))))
        # S08.2
        self.say("The first is the base register.", self.terms.note("base register"),
                 late(0.6, Indicate(VGroup(st.mmu.base_cell, st.mmu.base_name), color=KERNEL_COLOR, scale_factor=1.1)), min_time=2.0)
        # S08.3
        self.say("When the program is written and compiled, it assumes it lives at address zero.",
                 late(2.0, Indicate(st.as_col.addresses[0], color=CPU_COLOR)))
        # S08.4
        tok = KernelToken(scale=0.5)
        with self.narrate("When it starts running, the OS decides where it really goes in physical memory, and sets the base register to that. "
                          "Here: thirty-two kilobytes."):
            self.wait(1.5)
            self.play(ShiftBy(st.proc, LEFT * 0.3), run_time=0.4)
            tok.place(st.cpu)
            tok.shift(RIGHT * 0.25)
            self.play(FadeIn(tok, shift=DOWN * 0.3), run_time=0.4)
            self.wait(0.8)
            self.play(st.mmu.set_base("32 KB"), Indicate(ph_dummy := VGroup(st.phys.cells[2], st.phys.texts[2]), color=TEXT, scale_factor=1.0), run_time=0.8)
            self.play(FadeOut(tok), run_time=0.3)
            self.play(ShiftBy(st.proc, RIGHT * 0.3), run_time=0.4)
        # S08.5
        f = st.formula
        self.say("From then on, every memory reference the process generates gets translated by the hardware. The rule is one line. "
                 "Physical address equals virtual address plus base.",
                 late(5.0, LaggedStart(*[Write(w) for w in f], lag_ratio=0.5, run_time=2.5)))
        # S08.6
        self.say("That's all. An addition.", prof.change("happy"), late(0.6, st.mmu.flash("add", CPU_COLOR, run_time=0.6)), min_time=1.8)
