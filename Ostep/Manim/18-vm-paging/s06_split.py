import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S06Split(Ep18Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        m = phys8()
        t = table_a()
        self.solid(m, t)
        self.add(m, t)
        # S06.1
        parts = VGroup(mono_text("movl ", 18, TEXT), mono_text("<virtual address>", 18, CORAL), mono_text(", %eax", 18, TEXT))
        parts.arrange(RIGHT, buff=0.08).move_to(P3(-0.6, 2.1))
        self.say("Now let's translate. Our process runs one instruction: load from some virtual address into the register eax.",
                 late(1.0, FadeIn(parts, run_time=1.4)))
        # S06.2
        self.say("We only look at that explicit load, not at the instruction fetch.", late(0.6, Indicate(parts[1], color=YELLOW)))
        # S06.3
        chip = va_chip(braces=False)
        self.solid(chip)
        for c in chip.vpn_cells:
            c.set_fill(mix(OFFSET_TINT, BG, 0.65), 1).set_stroke(OFFSET_TINT, 2)
        math = MathTex(r"2^6 = 64", font_size=36, color=TEXT).move_to(P3(-0.6, 0.2))
        with self.narrate("First, we split the virtual address in two. The address space is sixty-four bytes, and two to the six "
                          "is sixty-four, so a virtual address has six bits."):
            self.play(stu.change("curious"), run_time=0.5)
            self.wait(1.0)
            self.play(ReplacementTransform(parts[1], chip), FadeOut(parts[0]), FadeOut(parts[2]), run_time=1.2)
            self.wait(1.2)
            self.play(Write(math), run_time=0.8)
        # S06.4
        with self.narrate("With four pages, the top two bits pick the page: that's the virtual page number, or VPN."):
            self.play(chip.tint_vpn(CORAL), chip.brace_anims("vpn"), run_time=0.8)
            self.wait(0.8)
            self.play(self.terms.show("virtual page number"))
        # S06.5
        with self.narrate("The remaining four bits pick a byte inside the sixteen-byte page: that's the offset."):
            self.play(FadeOut(math), chip.brace_anims("offset"), run_time=0.8)
            self.wait(1.4)
            self.play(self.terms.note("offset"), run_time=0.8)
        # S06.6
        self.say("So the address is really two numbers glued together. Which page, and where in the page.",
                 late(1.5, chip.pulse("vpn", color=CORAL)), late(3.2, chip.pulse("offset", color=YELLOW)))
        # S06.7
        dash = DashedLine(chip.vpn_cells.get_left() + LEFT * 0.08, t.cell(0, "PFN").get_right() + P3(0.1, 0.3),
                          dash_length=0.08).set_stroke(CORAL, 2.5)
        dash.add_tip(tip_length=0.14)
        with self.narrate("Exactly. And only one of them needs translating."):
            self.play(prof.change("happy"), run_time=0.6)
            self.play(chip.pulse("vpn", color=CORAL), Create(dash), run_time=0.8)
            self.wait(1.0)
            self.play(FadeOut(dash), run_time=0.4)
