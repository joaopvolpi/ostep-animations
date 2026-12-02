import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07Translate21(Ep18Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        m = phys8()
        t = table_a()
        va = va_chip()
        self.solid(m, t, va)
        self.add(m, t, va)
        # S07.1
        n21 = mono_text("21 =", 24, CORAL).next_to(va.cells, LEFT, buff=0.15).shift(UP * 0.12)
        self.say("Let's say the load is from virtual address twenty-one.", late(1.0, FadeIn(n21)))
        # S07.2
        self.say("In binary, twenty-one is zero-one-zero-one-zero-one.", late(1.0, va.set_bits("010101", run_time=1.0)))
        # S07.3
        e1 = mono_text("= 1", 18, CORAL).next_to(va.vpn_label, RIGHT, buff=0.1)
        e5 = mono_text("= 5", 18, TEXT).next_to(va.off_label, RIGHT, buff=0.1)
        with self.narrate("The VPN is zero-one: page one. The offset is zero-one-zero-one: the fifth byte of the page."):
            self.play(va.pulse("vpn", color=CORAL), FadeIn(e1), run_time=1.0)
            self.wait(1.0)
            self.play(va.pulse("offset", color=YELLOW), FadeIn(e5), run_time=1.0)
        # S07.4
        cps = va.vpn_text_copies()
        with self.narrate("With the VPN we index the page table. Page one lives in frame seven."):
            self.add(cps)
            self.play(cps.animate.scale(0.8).move_to(t.cell(1, "VPN").get_center()), run_time=1.0)
            self.play(FadeOut(cps), t.lookup(1), run_time=1.2)
        # S07.5
        pa = pa_chip()
        self.solid(pa)
        pa.hide_part("vpn").hide_part("offset")
        self.add(pa)
        seven = t.pfn_cell(1).copy()
        with self.narrate("That number is the physical frame number, the PFN, sometimes called the physical page number. "
                          "Seven in binary is one-one-one."):
            self.play(self.terms.note("physical frame number"), run_time=0.8)
            self.wait(2.0)
            self.add(seven)
            self.play(seven.animate.move_to(pa.vpn_cells.get_center()), run_time=1.0)
            self.play(FadeOut(seven), pa.reveal_part("vpn"), run_time=0.6)
        # S07.6
        cps_off = []
        drop = va.drop_offset_to(pa, run_time=1.4, copies_out=cps_off)
        for c in cps_off:
            self.allow_overlap(c, pa, "the offset bits land in their cells")
            self.allow_overlap(c, va, "the offset bits leave their cells")
        self.say("Now the translation: replace the VPN with the PFN, and keep the offset exactly as it is.", late(1.5, drop))
        # S07.7
        e117 = eq117()
        self.say("One-one-one, zero-one-zero-one. That's one hundred and seventeen.", late(1.8, FadeIn(e117)))
        # S07.8
        self.say("The offset just walks straight through?", stu.change("surprised"), FadeOut(VGroup(n21, e1, e5)))
        # S07.9
        arr, tick = landing(m, pa)
        self.allow_overlap(arr, m, "the arrow lands on frame 7")
        self.allow_overlap(tick, m, "the tick marks a byte inside frame 7")
        with self.narrate("It tells us which byte within the page, and the page keeps its shape when it moves. Only the page "
                          "number changes. And look: physical address one-seventeen is byte five of frame seven, exactly "
                          "where page one lives."):
            self.play(prof.change("explaining"), t.clear_lookup(), run_time=0.6)
            self.wait(5.0)
            self.play(Create(arr), run_time=1.0)
            self.play(Create(tick), m.highlight_frame(7, color=MEM_COLOR), run_time=0.8)
