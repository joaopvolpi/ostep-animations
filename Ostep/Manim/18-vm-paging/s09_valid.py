import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

TOKEN_AT = P3(3.6, 0.1)


class S09Valid(Ep18Scene):
    def zap(self, chip, start, target, t8, row, token):
        """chip flies start -> target; the row flashes red; a bolt zaps from the row to the OS token."""
        chip.move_to(start)
        self.allow_overlap(chip, t8, "the access chip reaches its row")
        bolt = bolt_glyph(0.45, RED).move_to(t8.row_bgs[row].get_right() + RIGHT * 0.35)
        self.play(FadeIn(chip, scale=0.6), run_time=0.3)
        self.play(chip.animate.move_to(target), run_time=0.7)
        self.play(t8.highlight_row(row, color=RED), FadeOut(chip), FadeIn(bolt), run_time=0.4)
        self.play(bolt.animate.move_to(token.get_left() + LEFT * 0.3), Indicate(token, color=RED), run_time=0.6)
        self.play(FadeOut(bolt), t8.unhighlight_row(row), run_time=0.4)

    def construct(self):
        stu, prof = self.world("surprised", "worried")
        m = phys8(table=True)
        self.solid(m)
        self.add(m)
        # S09.1
        t4 = table4_mid()
        self.solid(t4)
        src = m.texts[0].submobjects[0].copy()
        with self.narrate("So what exactly is in the table? The simplest form is a linear page table: just an array."):
            self.wait(1.4)
            self.add(src)
            self.play(ReplacementTransform(src, t4), FadeOut(m), run_time=1.2)
            self.play(self.terms.note("linear page table"), prof.change("explaining"), run_time=0.8)
        # S09.2
        tag = ep_tag("→ Ep. 20").next_to(t4, DOWN, buff=0.25)
        with self.narrate("The OS indexes it by the VPN, and finds the page-table entry with the frame number. We'll stick with "
                          "this simple structure for now; better ones come in two episodes."):
            self.wait(0.6)
            self.play(t4.lookup(2), run_time=1.4)
            self.wait(2.2)
            self.play(FadeIn(tag), t4.clear_lookup(), run_time=0.5)
            self.wait(1.4)
            self.play(FadeOut(tag), run_time=0.4)
        # S09.3
        a8 = as8()
        t8 = table8()
        self.solid(a8, t8)
        with self.narrate("Each PTE also carries a few bits. The first is the valid bit. Remember the address space from episode "
                          "thirteen: code and heap at one end, stack at the other, and a big unused gap in the middle."):
            self.play(ReplacementTransform(t4, t8), run_time=1.0)
            self.wait(0.6)
            self.play(self.terms.note("valid bit"), run_time=0.8)
            self.wait(1.4)
            self.play(FadeIn(a8, shift=RIGHT * 0.2), run_time=0.8)
            self.wait(1.6)
            self.play(*[a8.highlight_page(i, color=CORAL) for i in (0, 1, 6, 7)], run_time=0.8)
        # S09.4
        self.say("Those unused pages are marked invalid.",
                 *[a8.mark_invalid(i, run_time=0.8) for i in range(2, 6)], *[t8.invalidate(r, run_time=0.8) for r in range(2, 6)])
        # S09.5
        token = KernelToken(scale=0.7).move_to(TOKEN_AT)
        chip = AddressChip("page 3", color=CORAL, font_size=16)
        with self.narrate("If the process touches one, the hardware traps to the OS, which will likely terminate it."):
            self.play(FadeIn(token), run_time=0.4)
            self.zap(chip, a8.page_center(3), t8.cell(3, "PFN").get_center(), t8, 3, token)
        # S09.6
        self.say("And an invalid page doesn't need a frame at all!", stu.change("excited"),
                 late(0.8, LaggedStart(*[t8.flash_cell(r, "PFN", YELLOW) for r in range(2, 6)],
                                       lag_ratio=0.2, run_time=1.2)))
        # S09.7
        gap = VGroup(*[a8.cells[i] for i in range(2, 6)])
        br = Brace(gap, RIGHT, buff=0.06).set_color(DIM)
        nf = label("no frames", 16, DIM).move_to(P3(-4.3, -1.45))
        self.say("Right. That's how paging supports a sparse address space: mark the gap invalid, and save a great deal of memory.",
                 prof.change("proud"), late(1.0, AnimationGroup(GrowFromCenter(br), FadeIn(nf))))
        # S09.8
        with self.narrate("Next, protection bits: can this page be read, written, or executed?"):
            self.play(FadeOut(br), FadeOut(nf), self.terms.note("protection bits"), run_time=0.8)
            self.play(LaggedStart(*[t8.set_cell(r, "prot", PROT8[r]) for r in VALID_ROWS], lag_ratio=0.3), run_time=1.4)
        # S09.9
        chip2 = AddressChip("write", color=CORAL, font_size=16)
        with self.narrate("Access a page in a way they don't allow, and that's a trap to the OS too."):
            self.zap(chip2, a8.page_center(0), t8.cell(0, "prot").get_center(), t8, 0, token)
            self.play(FadeOut(token), run_time=0.4)
