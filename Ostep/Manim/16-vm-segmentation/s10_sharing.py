import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10Sharing(Ep16Scene):
    def construct(self):
        stu, prof = self.world("confused", "thinking")
        v, p = vseg(), phys(with26=True)
        t = table(3)
        self.add(v, p, t)
        self.solid(v, p, t)
        vb = SegAddressSpace(owner_color=MINT, addresses=False, label_size=20).scale(0.5).move_to(P3(5.9, 1.3))
        self.solid(vb)
        # S10.1
        self.say("So segments can grow either way. Once segments existed, designers noticed a bonus. Sometimes it's useful to share "
                 "a segment between address spaces, and code sharing especially is still common today.",
                 stu.change("curious"), late(2.0, FadeIn(vb)))
        # S10.2
        self.say("For that, the hardware needs a few protection bits per segment: can a program read it, write it, execute it?",
                 t.add_column("Protection", PROT, 1.5), late(1.8, self.terms.note("protection bits")))
        # S10.3
        pc = p.region("code")
        y_in = pc.get_y()
        arr_a = CurvedArrow(v.region("code").get_right() + RIGHT * 0.06, P3(pc.get_left()[0] - 0.02, y_in), angle=-0.5,
                            stroke_width=3.5, tip_length=0.16).set_color(CORAL)
        arr_b = CurvedArrow(vb.region("code").get_left() + LEFT * 0.05, P3(pc.get_right()[0] + 0.02, y_in), angle=0.6,
                            stroke_width=3.5, tip_length=0.16).set_color(MINT)
        self.mover(arr_a, arr_b)
        with self.narrate("Mark the code segment read-execute, and the same physical code can be mapped into many address spaces at once."):
            self.wait(0.6)
            self.play(Indicate(t.value(1, "Protection"), color=CPU_COLOR, scale_factor=1.15), run_time=0.8)
            self.wait(0.8)
            self.play(Create(arr_a), run_time=0.8)
            self.play(Create(arr_b), self.terms.note("code sharing"), run_time=0.8)
            self.play(Indicate(VGroup(pc, p.text_of("code")), color=CPU_COLOR, scale_factor=1.06), run_time=0.7)
        # S10.4
        self.say("Each process still thinks it has its own private memory. The OS is secretly sharing it, but nobody can modify it, "
                 "so the illusion holds.",
                 prof.change("happy"), late(1.0, Indicate(v.frame, color=CORAL, scale_factor=1.03)),
                 late(1.6, Indicate(vb.frame, color=MINT, scale_factor=1.05)))
        # S10.5
        w = AddressChip("write", color=MINT)
        self.mover(w)
        mid = arr_b.point_from_proportion(0.5)
        lock = Padlock(size=0.35).move_to(mid)
        bolt = bolt_glyph(0.45, color=RED).next_to(lock, UP, buff=0.1)
        self.mover(lock, bolt)
        start = arr_b.point_from_proportion(0.05)
        with self.narrate("The hardware check grows one more step: besides bounds, is this access allowed? Write to a read-only segment, "
                          "or execute from a non-executable one, and the hardware raises an exception."):
            self.wait(3.0)
            w.move_to(start)
            self.play(FadeIn(w, scale=0.6), run_time=0.3)
            self.play(w.animate.move_to(arr_b.point_from_proportion(0.35)), run_time=0.7)
            self.play(FadeIn(lock, scale=0.6), run_time=0.3)
            self.play(w.animate.move_to(start), FadeIn(bolt, scale=0.6), Indicate(t.value(1, "Protection"), color=RED, scale_factor=1.15),
                      run_time=0.6)
            self.play(FadeOut(w), FadeOut(bolt), run_time=0.4)
        # S10.6
        self.say("So ten copies of the same program keep one copy of the code!", stu.change("excited"),
                 late(1.0, FadeOut(VGroup(lock, arr_a, arr_b, vb))))
