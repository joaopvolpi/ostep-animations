import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10Software(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        cpu, box, mem, tag, cell, arrow, lock = s09_end()
        tlb = box.tlb
        self.add(cpu, box, mem, tag, cell, arrow, lock)
        self.solid(box, mem)
        self.allow_overlap(arrow, None, "pointer from CR3 to the page table")
        # S10.1
        cpu2 = CPU(size=0.9, label="MIPS").move_to(CPU_AT)
        risc = isa_tag(cpu2, "RISC")
        with self.narrate("Later, simpler RISC chips, like MIPS and SPARC, made a different choice: a software-managed TLB."):
            self.play(Transform(tag, risc), Transform(cpu, cpu2), FadeOut(cell), FadeOut(arrow), FadeOut(lock), run_time=0.9)
            self.wait(1.4)
            self.play(self.terms.note("software-managed TLB"))
        # S10.2
        ukb = UserKernelBoundary(y=-0.45, x_range=(-4.8, 3.3), top=2.4, bottom=-1.95, label_x=-4.7, label_size=18)
        self.bring_to_back(ukb)
        hb = handler_box("TLB miss handler", font_size=20, color=KERNEL_COLOR).move_to(P3(-0.7, -1.3))
        chip = AddressChip("9 | 2").move_to(cpu_out(cpu))
        self.mover(chip)
        flag = exception_flag(height=0.5).move_to(box.box.get_bottom() + DOWN * 0.05 + RIGHT * 0.9)
        self.mover(flag)
        with self.narrate("On a miss, the hardware just raises an exception. The CPU switches to kernel mode and jumps to a "
                          "trap handler, code in the OS."):
            self.play(FadeIn(ukb), run_time=0.6)
            self.bring_to_back(ukb)
            self.play(FadeIn(chip, scale=0.6), run_time=0.3)
            self.play(chip.animate.move_to(box.entry_point() + LEFT * 0.55), run_time=0.4)
            self.play(tlb.search(None, run_time=0.5))
            self.play(FadeIn(flag, shift=UP * 0.1), run_time=0.4)
            self.play(flag.animate.move_to(P3(0.9, -1.3)), run_time=0.8)
            self.play(FadeIn(hb, scale=0.8), run_time=0.5)
        # S10.3
        a1 = Arrow(hb.get_right(), mem.frame(0).get_left() + DOWN * 0.1, buff=0.1, stroke_width=3,
                   max_tip_length_to_length_ratio=0.06).set_color(KERNEL_COLOR)
        a2 = Arrow(hb.get_top() + LEFT * 0.6, tlb.row_rects[3].get_bottom() + LEFT * 0.4, buff=0.08, stroke_width=3,
                   max_tip_length_to_length_ratio=0.1).set_color(KERNEL_COLOR)
        mini_lock = Padlock(size=0.2).next_to(a2, LEFT, buff=0.08)
        ret = CurvedArrow(hb.get_left() + UP * 0.05, P3(-3.45, 0.3), angle=-PI / 4).set_color(USER_COLOR)
        for m in (a1, a2, ret):
            self.allow_overlap(m, None, "handler arrows cross the stage")
        with self.narrate("The handler looks up the page table, updates the TLB with special privileged instructions, and "
                          "returns from the trap. The hardware retries, and the instruction hits."):
            self.play(GrowArrow(a1), frame_flash(mem, 0, YELLOW), run_time=0.8)
            self.play(GrowArrow(a2), FadeIn(mini_lock), run_time=0.7)
            self.play(tlb.set_row(3, ("9", "2")), run_time=0.5)
            self.play(Create(ret), FadeOut(flag), run_time=0.8)
            self.play(chip.animate(path_arc=0.8).move_to(cpu_out(cpu)), run_time=0.6)
            trip(self, chip, box, mem, 3, "9", "2", off="2", rt=1.0)
        # S10.4
        lines = VGroup(*[mono_text(s, 18) for s in ("load a[0]", "add", "store")]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        lines.move_to(P3(-0.7, -1.25))
        sys_a = CurvedArrow(lines[0].get_left() + LEFT * 0.1, lines[1].get_left() + LEFT * 0.1, angle=PI / 1.5).set_color(DIM)
        sys_l = label("syscall: next", 15, DIM).next_to(sys_a, LEFT, buff=0.08)
        miss_a = CurvedArrow(lines[0].get_right() + RIGHT * 0.1 + DOWN * 0.06, lines[0].get_right() + RIGHT * 0.1 + UP * 0.06,
                             angle=PI * 1.4).set_color(MISS)
        miss_l = label("TLB miss: same", 15, MISS).next_to(miss_a, RIGHT, buff=0.1)
        self.say("Wait. After a system call we return to the instruction after the trap. Here we go back to the same one?",
                 stu.change("curious"), FadeOut(VGroup(ukb, hb, a1, a2, mini_lock, ret)),
                 late(0.8, FadeIn(lines)), late(2.0, Create(sys_a)), late(2.2, FadeIn(sys_l)),
                 late(4.0, Create(miss_a)), late(4.2, FadeIn(miss_l)))
        # S10.5
        self.say("Sharp. A TLB-miss trap must resume at the instruction that caused it, so the hardware saves a different "
                 "program counter.", prof.change("proud"), late(1.5, Indicate(VGroup(miss_a, miss_l), color=MISS)))
        # S10.6
        loop = loop_arrow(0.38, color=MISS).move_to(P3(-1.4, -1.25))
        loop_l = label("miss → miss → …", 18, MISS).next_to(loop, RIGHT, buff=0.2)
        self.say("And what if the miss handler itself misses in the TLB?", stu.change("confused"),
                 FadeOut(VGroup(lines, sys_a, sys_l, miss_a, miss_l)), late(0.8, FadeIn(loop)), late(0.8, FadeIn(loop_l)),
                 late(1.2, Rotate(loop, -TAU, run_time=1.5)))
        # S10.7
        locks = VGroup(*[Padlock(size=0.18).move_to(P3(tlb.frame.get_right()[0] + 0.18, tlb.row_rects[i].get_y())) for i in (0, 1)])
        wired = label("wired", 14, DIM).next_to(locks, RIGHT, buff=0.06)
        with self.narrate("Then you get an infinite chain of misses. The OS avoids it: keep the handler in physical memory that "
                          "is unmapped, never translated, or reserve a few permanent TLB entries for it. Those are called "
                          "wired translations, and they always hit."):
            self.play(prof.change("worried"), Rotate(loop, -TAU), run_time=1.5)
            self.wait(5.0)
            self.play(FadeIn(locks), FadeIn(wired), run_time=0.6)
            self.play(self.terms.note("wired"))
            self.play(loop.animate.set_color(DIM), loop_l.animate.set_color(DIM), run_time=0.5)
        # S10.8
        with self.narrate("Why bother? Flexibility: the OS can use any data structure it likes for the page table, without "
                          "changing the hardware. And simplicity: on a miss, the hardware does almost nothing."):
            self.play(prof.change("explaining"), FadeOut(VGroup(loop, loop_l, locks, wired)), run_time=0.6)
            self.wait(4.0)
            self.play(FadeOut(cpu), FadeOut(mem), FadeOut(tag), FadeOut(box.box), FadeOut(box.label), run_time=0.7)
            self.play(tlb.animate.move_to(P3(-1.8, 0.6)), run_time=0.8)
