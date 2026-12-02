import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def pcb(name, base):
    return PCBCard(name, COL[name], [("base", base), ("bounds", "16 KB")], width=2.4, height=0.9, cols=1, font_size=16)


class S14Switch(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        ph = phys()
        card = free_card()
        self.add(ph, card)
        self.solid(ph)
        cpu = CPU(size=0.8).move_to(P3(-1.0, 1.4))
        a = proc("A", "running", 0.4)
        place_on(a, cpu.slot_point())
        regs = RegisterBank([("base", "32 KB"), ("bounds", "16 KB")], cols=2, box_width=1.5, box_height=0.36, font_size=16).move_to(P3(-1.0, 0.25))
        pa, pb = pcb("A", "32 KB").move_to(P3(-4.4, 1.0)), pcb("B", "16 KB").move_to(P3(-4.4, -0.3))
        # S14.1
        self.say("Third, at a context switch. There is only one pair of base and bounds registers per CPU, and each process has different values.",
                 FadeOut(card), late(0.6, FadeIn(VGroup(cpu, a, regs, pa, pb))), late(1.2, fill_slot(ph, 1, "B")))
        # S14.2
        b = proc("B", "running", 0.4)
        place_on(b, cpu.slot_point())
        with self.narrate("So when the OS stops a process, it saves the base and bounds into the process structure, the PCB. When it resumes "
                          "one, it restores them."):
            self.wait(1.0)
            fly = regs.copy()
            self.play(fly.animate.scale(0.5).move_to(pa.get_center()).set_opacity(0), FadeOut(a), run_time=0.9)
            self.remove(fly)
            self.wait(0.8)
            back = pb.copy()
            self.play(back.animate.scale(0.5).move_to(regs.get_center()).set_opacity(0),
                      regs.set_value("base", "16 KB"), run_time=0.9)
            self.remove(back)
            self.play(FadeIn(b), run_time=0.4)
        # S14.3
        self.say("So that's what lives in the PCB.", stu.change("curious"), late(0.5, Indicate(pa, color=CORAL, scale_factor=1.03)))
        # S14.4
        self.say("Plus the registers you met in episode six. And because the OS controls the base, it can even move an address space.",
                 prof.change("happy"))
        # S14.5
        slot_a = VGroup(ph.cells[2].copy(), ph.texts[2].copy())
        self.allow_overlap(slot_a, ph, "the slot copy slides down the column")
        with self.narrate("Deschedule the process. Copy the memory to the new place."):
            self.wait(1.0)
            self.add(slot_a)
            self.play(slot_a.animate.move_to(ph.slot(3)), ph.clear_slot(2), run_time=1.2)
            self.remove(slot_a)
            self.play(fill_slot(ph, 3, "A"), run_time=0.3)
        # S14.6
        self.say("Update the saved base.", pa.set_field("base", "48 KB"), min_time=1.4)
        # S14.7
        a2 = proc("A", "running", 0.4)
        place_on(a2, cpu.slot_point())
        with self.narrate("Resume, and the process wakes up, oblivious to its new neighborhood."):
            self.play(FadeOut(b), run_time=0.4)
            self.play(FadeIn(a2), regs.set_value("base", "48 KB"), run_time=0.6)
            self.wait(1.0)
            self.play(FadeOut(VGroup(cpu, a2, regs, pa, pb)), ph.clear_slot(1), run_time=0.7)
