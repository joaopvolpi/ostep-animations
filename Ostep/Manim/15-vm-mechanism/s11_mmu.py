import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

ROWS = [("0", "16 KB"), ("1 KB", "17 KB"), ("3000", "19,384"), ("4400", "fault")]


class S11Mmu(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        st = stage()
        self.add(st, st.formula)
        self.solid(st.as_col, st.phys, st.mmu)
        start = st.chip_start()
        c_proc = proc("C", "running", 0.4)
        place_on(c_proc, st.cpu.slot_point())
        head = VGroup(label("virtual", 20, CORAL), label("physical", 20, MEM_COLOR)).arrange(RIGHT, buff=1.0).move_to(P3(0.9, -0.3))
        xs = (head[0].get_x(), head[1].get_x())
        # S11.1
        self.say("Let's try different numbers, the book's example: a tiny process with a four-kilobyte address space, loaded at sixteen kilobytes.",
                 FadeOut(st.formula), late(1.0, FadeOut(st.proc)), late(1.0, FadeIn(c_proc)), late(2.0, st.mmu.set_bounds("4 KB")),
                 late(4.0, st.mmu.set_base("16 KB")), late(5.0, FadeIn(head)))
        rows = VGroup()
        for k, (v, p) in enumerate(ROWS):
            y = -0.7 - 0.32 * k
            r = VGroup(mono_text(v, 18, GOLD).move_to(P3(xs[0], y)), mono_text(p, 18, RED if p == "fault" else MEM_COLOR).move_to(P3(xs[1], y)))
            rows.add(r)
        # S11.2
        with self.narrate("Virtual address zero becomes sixteen kilobytes. One kilobyte becomes seventeen. Three thousand becomes 19,384."):
            for k in range(3):
                ch = AddressChip(ROWS[k][0], color=GOLD)
                self.allow_overlap(ch, None, "moving chip")
                self.play(st.mmu.translate(ch, start, st.mmu.exit_point() + RIGHT * 0.6, ROWS[k][1], run_time=1.6), FadeIn(rows[k]))
                self.play(FadeOut(ch), run_time=0.2)
        # S11.3
        ch = AddressChip("4400", color=GOLD)
        self.allow_overlap(ch, None, "moving chip")
        self.say("And 4,400? That's past the end of the address space. Fault.",
                 st.mmu.translate(ch, start, start, "", ok=False, run_time=2.0), late(1.6, FadeIn(rows[3])))
        # S11.4
        self.say("Simplification: bounds can also hold the end address instead of the size; the check is then done after adding. "
                 "Equivalent. We'll assume the size.", prof.change("explaining"))
        # S11.5
        self.say("So where does all this circuitry live?", stu.change("curious"))
        # S11.6
        a_proc = proc("A", "running", 0.4)
        place_on(a_proc, st.cpu.slot_point())
        with self.narrate("In the CPU. One pair of registers per CPU. The part of the processor that helps with translation is called the memory "
                          "management unit, the MMU. For now it's two registers, an adder and a comparator. It will grow as we get more sophisticated."):
            self.play(FadeOut(VGroup(head, rows)), run_time=0.5)
            self.wait(4.0)
            self.play(self.terms.show("MMU"))
            self.play(st.mmu.label_on(), run_time=0.6)
            self.play(Indicate(VGroup(st.mmu.bounds_cell, st.mmu.bounds_val, st.mmu.base_cell, st.mmu.base_val), color=KERNEL_COLOR, scale_factor=1.05), run_time=0.6)
            self.play(st.mmu.flash("add", CPU_COLOR), st.mmu.flash("cmp", CPU_COLOR), run_time=0.6)
            self.play(FadeTransform(c_proc, a_proc), st.mmu.set_base("32 KB"), st.mmu.set_bounds("16 KB"), run_time=0.8)
