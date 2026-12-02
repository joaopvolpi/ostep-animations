import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S13Create(Ep15Scene):
    def construct(self):
        stu, prof = self.world("excited", "worried")
        cpu, pr, mmu, lock, tt = s12_end()
        old = VGroup(cpu, pr, mmu, lock, tt)
        self.add(old)
        self.allow_overlap(lock, mmu, "lock on the registers")
        ph = phys()
        self.solid(ph, mmu)
        # S13.1
        self.say("Hardware gives us new features, and the OS gets new jobs. There are exactly four moments where it must act.",
                 FadeOut(old), prof.change("explaining"), stu.change("curious"), late(1.0, FadeIn(ph)))
        # S13.2
        b = proc("B", "ready", 0.6)
        place_on(b, P3(-2.6, -0.2))
        self.say("First, when a process is created. The OS has to find room for its address space.", late(1.0, FadeIn(b)))
        # S13.3
        card = free_card()
        with self.narrate("By our assumptions each address space is the same size and smaller than physical memory, so the OS sees physical "
                          "memory as an array of slots, and tracks which are free in a data structure: the free list. Here, the free list has "
                          "two entries, 16 to 32 kilobytes and 48 to 64 kilobytes."):
            self.wait(7.0)
            self.play(FadeIn(card), self.terms.note("free list"), run_time=0.8)
            self.wait(1.4)
            for k, slot in enumerate((1, 3)):
                self.play(Indicate(card.rows[k], color=CPU_COLOR), Indicate(ph.hatches[slot], color=CPU_COLOR, scale_factor=1.0), run_time=0.8)
        # S13.4
        entry = card.rows[0]
        e_copy = entry.copy()
        self.allow_overlap(b, ph, "B moves into its slot")
        dest = P3(ph.slot(1).get_center()[0], ph.slot(1).get_bottom()[1] + 0.05)
        with self.narrate("Second, when a process terminates, gracefully or because it was killed."):
            self.play(entry.animate.next_to(b, UP, buff=0.1), run_time=0.6)
            self.play(FadeOut(entry), hop_to(b, dest, squash=0, run_time=0.7), run_time=0.7)
            fill_b = ph.fill_slot(1, "B")
            ph.texts[1].set_opacity(0)  # B itself stands in its slot: no name under it
            self.play(fill_b, run_time=0.4)
            self.play(b.change("done"), run_time=0.4)
            self.play(FadeOut(b), ph.clear_slot(1), run_time=0.6)
        # S13.5
        e_copy.move_to(ph.slot(1))
        self.say("The OS takes its memory back and puts it on the free list, and cleans up related data structures.",
                 Succession(FadeIn(e_copy, run_time=0.3), e_copy.animate(run_time=0.8).move_to(card.rows[1].get_center() + UP * 0.35)))
        card.rows.submobjects[0] = e_copy
