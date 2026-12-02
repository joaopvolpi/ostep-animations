import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S11Entry(Ep19Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        t4 = tlb4(TLB4_ROWS).move_to(P3(-1.8, 0.6))
        self.add(t4)
        t8 = tlb8(prot=False)
        self.solid(t8)
        # S11.1
        size = label("32 · 64 · 128 entries", 20, DIM).next_to(t8.frame, DOWN, buff=0.3)
        self.say("Now let's open the TLB and look inside. A typical TLB has thirty-two, sixty-four, or a hundred and "
                 "twenty-eight entries.", ReplacementTransform(t4, t8, run_time=1.2), late(1.6, FadeIn(size)))
        # S11.2
        chip = AddressChip("8").next_to(t8.frame, LEFT, buff=0.35).shift(UP * 0.4)
        self.mover(chip)
        with self.narrate("And it is fully associative: a translation can sit in any entry, and the hardware searches "
                          "all of them in parallel."):
            self.play(FadeOut(size), FadeIn(chip, shift=RIGHT * 0.3), run_time=0.6)
            self.play(self.terms.note("fully associative"))
            self.wait(1.2)
            self.play(t8.search(hit_row=2, run_time=1.0))
            self.play(FadeOut(chip), run_time=0.4)
        # S11.3
        vbox = t8.column_box("VPN")
        pbox = t8.column_box("PFN")
        self.say("That's why each entry stores both halves: the VPN and the PFN. Since a translation could be anywhere, "
                 "the VPN is how the hardware recognizes it.",
                 late(0.8, Indicate(t8.column_cells("VPN"), color=CORAL, scale_factor=1.15)),
                 late(2.2, Indicate(t8.column_cells("PFN"), color=MEM_COLOR, scale_factor=1.15)))
        # S11.4
        self.say("Then come the other bits. A valid bit: does this entry hold a translation at all?",
                 late(1.5, Indicate(t8.column_cells("valid"), color=CPU_COLOR, scale_factor=1.2)))
        # S11.5
        anims = [t8.set_row(i, [None, None, None, T8_PROT[i]]) for i in range(4)]
        self.say("Protection bits, as in the page table: code might be read and execute, heap read and write.",
                 late(0.8, AnimationGroup(*anims, lag_ratio=0.3, run_time=1.6)))
        # S11.6
        dots = dots_column(t8)
        self.say("And a few more we'll meet shortly, like an address-space identifier and a dirty bit.",
                 late(0.8, Create(dots[0])), late(1.4, FadeIn(dots[1])))
        # S11.7
        self.say("Valid? The page table already had a valid bit.", stu.change("confused", look_at=t8))
        # S11.8
        card = AsideCard(VGroup(), title="ASIDE: TLB valid bit vs. PTE valid bit", width=5.3, height=2.6, font_size=20)
        card.move_to(P3(3.75, 0.45))
        cc = card.content_center() if hasattr(card, "content_center") else card.get_center()
        pte = VGroup(label("PTE", 16, DIM), mono_text("valid 0", 18), x_mark(0.25), label("process killed", 16, MISS)).arrange(RIGHT, buff=0.18)
        tlbr = VGroup(label("TLB", 16, DIM), mono_text("valid 0", 18), label("empty slot", 16, DIM)).arrange(RIGHT, buff=0.18)
        pte.move_to(cc + UP * 0.35)
        tlbr.move_to(cc + DOWN * 0.4)
        self.say("A different one, and a common mistake. An invalid page-table entry means the process never allocated "
                 "that page: touching it is a bug, and the OS usually kills the process.",
                 prof.change("explaining"), card.slide_in(), late(2.5, FadeIn(pte, shift=UP * 0.1)))
        # S11.9
        empties = VGroup(*[t8.row_rects[i] for i in range(4, 8)])
        with self.narrate("An invalid TLB entry just means the slot is empty. At boot, every TLB entry starts invalid, "
                          "and fills up as programs run."):
            self.play(FadeIn(tlbr, shift=UP * 0.1), run_time=0.6)
            self.wait(2.4)
            self.play(*[pulse_rect(t8, r, DIM, peak=0.5) for r in empties], run_time=1.0)
            self.wait(0.8)
            self.play(card.slide_out(), FadeOut(pte), FadeOut(tlbr), run_time=0.8)
