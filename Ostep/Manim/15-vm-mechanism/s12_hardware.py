import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

ROW_Y = (1.9, 1.3, 0.7, 0.1, -0.5, -1.1)


def regpair():
    a = Rectangle(width=0.32, height=0.2).set_stroke(KERNEL_COLOR, 2)
    b = a.copy()
    return VGroup(a, b).arrange(RIGHT, buff=0.06)


def ops():
    g = VGroup(*[VGroup(Circle(radius=0.12).set_stroke(CPU_COLOR, 2), Text(s, font_size=16, color=CPU_COLOR, weight=BOLD)) for s in "+<"])
    for x in g:
        x[1].move_to(x[0])
    return g.arrange(RIGHT, buff=0.06)


def row_icon(i):
    if i == 0:
        g = PrivilegeGauge(height=0.36, width=0.16, title="")
        g.remove(g.reading)
        return g
    if i == 1:
        return regpair()
    if i == 2:
        return ops()
    if i == 3:
        return Padlock(size=0.22)
    if i == 4:
        return Rectangle(width=0.4, height=0.16).set_stroke(KERNEL_COLOR, 2)
    return bolt_glyph(0.3, RED)


class S12Hardware(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        st = stage(label_on=True)
        self.add(st)
        self.solid(st.as_col, st.phys, st.mmu)
        cpu, pr, mmu = st.cpu, st.proc, st.mmu
        # S12.1
        self.say("Let's collect what we need from the hardware. It's the same list as limited direct execution, extended.",
                 FadeOut(st.as_col), FadeOut(st.phys),
                 late(0.6, AnimationGroup(ShiftBy(VGroup(cpu, pr), CPU12_AT - cpu.get_center(), run_time=1.0),
                                          mmu.animate(run_time=1.0).move_to(MMU12_AT))))
        names = ("user / kernel modes", "base & bounds registers", "translate & check", "change base/bounds",
                 "register handlers", "raise exceptions")
        rows = VGroup()
        for i, (n, y) in enumerate(zip(names, ROW_Y)):
            ic = row_icon(i).move_to(P3(-4.6, y))
            t = label(n, 22).move_to(P3(-4.2, y), aligned_edge=LEFT)
            rows.add(VGroup(ic, t))
        self.solid(rows[2][0])
        # S12.2 - S12.4
        self.say("One: two CPU modes, user and kernel, exactly as in episode six.", late(0.5, FadeIn(rows[0], shift=RIGHT * 0.1)))
        self.say("Two: the base and bounds registers, as part of the MMU.", late(0.5, FadeIn(rows[1], shift=RIGHT * 0.1)),
                 late(1.2, Indicate(VGroup(mmu.bounds_cell, mmu.bounds_val, mmu.base_cell, mmu.base_val), color=KERNEL_COLOR, scale_factor=1.05)))
        self.say("Three: circuitry to translate and check bounds, which is quite simple.", late(0.5, FadeIn(rows[2], shift=RIGHT * 0.1)))
        # S12.5
        self.say("Four: privileged instructions to update base and bounds. Only in kernel mode. Five: privileged instructions to register "
                 "exception handlers. And six: the ability to raise exceptions.",
                 late(0.5, FadeIn(rows[3], shift=RIGHT * 0.1)), late(1.0, self.terms.note("privileged instructions")),
                 late(4.0, FadeIn(rows[4], shift=RIGHT * 0.1)), late(7.0, FadeIn(rows[5], shift=RIGHT * 0.1)))
        # S12.6
        self.say("Why must changing the base be privileged?", stu.change("excited"))
        # S12.7
        cpu_, pr_, mmu_, lock, tt = s12_end()
        reach = Arrow(pr.get_right(), mmu.base_cell.get_left() + LEFT * 0.05, buff=0.05, stroke_width=4, tip_length=0.15).set_color(CORAL)
        self.allow_overlap(lock, mmu, "the padlock locks the registers")
        with self.narrate("Imagine a user process that could set the base register while running. Set it to zero, and the whole machine is yours. "
                          "Wreak havoc. Now quickly flush that thought from your mind."):
            self.play(FadeOut(rows), prof.change("worried"), run_time=0.6)
            self.wait(1.4)
            self.play(GrowArrow(reach), run_time=0.7)
            self.play(FadeIn(lock, shift=DOWN * 0.2), run_time=0.4)
            self.play(FadeOut(reach, shift=LEFT * 0.3), lock.wobble(), run_time=0.6)  # shake() ends shifted by dx (targets built up front)
        # S12.8
        tt_small = TrapTable(("syscall", "timer", "illegal op"), width=TT_W, height=2.0, filled=3).move_to(tt.get_center())
        self.allow_overlap(tt_small, tt, "the small table cross-fades into the full one")
        bolt = bolt_glyph(0.4, RED).next_to(tt.frame, UP, buff=0.1).align_to(tt.frame, LEFT)
        self.say('So if user code tries to change base or bounds, it\'s the same story as in episode six: the CPU raises an exception, and the '
                 'OS\'s handler for "tried to execute a privileged operation" runs. Same for an out-of-bounds access.',
                 FadeIn(tt_small), late(3.0, Succession(FadeIn(bolt, run_time=0.3), FadeOut(bolt, run_time=0.4))),
                 late(3.4, tt_small.highlight_row(2)))
        # S12.9
        self.say("And the hardware needs a way to be told where those handlers are. Remember the trap table? A few more privileged "
                 "instructions fill it.", tt_small.unhighlight(), late(2.5, AnimationGroup(FadeOut(tt_small), FadeIn(tt), run_time=1.0)))
