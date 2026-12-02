import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07TopBits(Ep16Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "happy")
        v, p = vseg(), phys()
        cpu, pr = cpu_a()
        m = mmu(bounds="3K", base="34K")
        t = table(1)
        self.add(v, p, cpu, pr, m, t)
        self.solid(v, p, m, t)
        b = SegAddressBits().move_to(BITS_AT)
        self.solid(b)
        # S07.1
        chip = AddressChip("4200").move_to(BITS_AT)
        self.say("But how does the hardware know that 4200 is a heap address? It just sees a number.",
                 stu.change("curious"), FadeOut(VGroup(cpu, pr, m), run_time=0.6), late(0.7, FadeIn(chip, scale=0.7)))
        # S07.2
        with self.narrate("One common way is the explicit approach, used by the VAX/VMS system: chop up the address space using "
                          "the top few bits of the virtual address."):
            self.play(self.terms.note("explicit approach"), chip.animate.move_to(P3(-3.4, BITS_AT[1])), run_time=0.8)
            self.wait(2.5)
            self.play(Create(b.cells), FadeIn(b.nums), run_time=1.2)
        # S07.3
        with self.narrate("We have three segments, so we need two bits. Our virtual addresses are fourteen bits long, so the top two bits "
                          "pick the segment, and the bottom twelve are the offset."):
            self.wait(2.0)
            self.play(Indicate(b.seg_cells, color=VIRT, scale_factor=1.1), run_time=0.8)
            self.wait(1.2)
            self.play(b.show_brackets(run_time=1.2))
        # S07.4
        add = t.add_column("", CODES, 0.5, at=0)
        with self.narrate("Zero-zero means code. Zero-one means heap. One-one, as we'll see, is the stack."):
            self.play(add)
            for r in (1, 2, 3):
                self.play(Indicate(VGroup(t.value(r, ""), t.value(r, "Segment")), color=CPU_COLOR, scale_factor=1.15), run_time=0.6)
                self.wait(0.3)
        # S07.5
        groups = b.write_groups("01000001101000", [2, 4, 4, 4], run_time=0.6)
        with self.narrate("Take 4200 again, in binary: zero-one, then zero-zero-zero-zero, zero-one-one-zero, one-zero-zero-zero."):
            self.wait(1.6)
            self.play(FadeOut(chip), groups[0], run_time=0.6)
            for g in groups[1:]:
                self.wait(0.5)
                self.play(g)
        # S07.6
        cps = VGroup(*[d.copy() for d in b.digits[:2]])
        self.mover(cps)
        self.add(cps)
        with self.narrate("The top two bits, zero-one: the heap."):
            self.play(cps.animate.move_to(t.cell(2, "")), run_time=0.9)
            self.play(FadeOut(cps), t.highlight_row(2), run_time=0.4)
        # S07.7
        lab = mono_text("0x068 = 104", 18, MEM_COLOR).move_to(P3(b.off_cells.get_x(), 0.55))
        self.say("The bottom twelve bits: hex zero-six-eight, which is 104.",
                 Indicate(b.off_cells, color=MEM_COLOR, scale_factor=1.05), late(1.2, FadeIn(lab, shift=UP * 0.1)))
        # S07.8
        with self.narrate("The same offset we computed by hand, for free, just by splitting the bits."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(2.4)
            self.play(FadeOut(lab), t.unhighlight(), run_time=0.5)
