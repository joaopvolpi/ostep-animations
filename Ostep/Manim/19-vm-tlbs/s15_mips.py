import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S15Mips(Ep19Scene):
    def construct(self):
        stu, prof = self.world("confused", "happy", strip=3)
        title = label("MIPS R4000 TLB entry", 24).move_to(P3(0, 2.1))
        ent = MipsEntry(cell_w=0.28, cell_h=0.42).move_to(P3(0, 1.1))
        self.solid(ent)
        fl = ent.field_labels

        def tag_for(name, s, col):
            f = ent.field(name)
            if f[0] in ent.rows[0].submobjects:
                return label(s, 16, col).next_to(fl[name], LEFT, buff=0.1) if name == "VPN" else label(s, 16, col).next_to(fl[name], RIGHT, buff=0.1)
            return label(s, 16, col).next_to(fl[name], RIGHT, buff=0.1)

        # S15.1
        self.say("Let's see how all these pieces look in a real chip: the MIPS R4000, which uses a software-managed TLB.",
                 FadeIn(title), late(0.6, Create(ent.rows, lag_ratio=0.02, run_time=1.6)), late(2.0, FadeIn(ent.outlines)),
                 late(2.4, FadeIn(ent.labels)))
        # S15.2
        t20 = tag_for("VPN", "20 bits?", CORAL)
        self.say("It has a thirty-two-bit address space with four-kilobyte pages, so you'd expect a twenty-bit VPN.",
                 late(2.5, ent.light("VPN", CORAL)), late(3.0, FadeIn(t20)))
        # S15.3
        t19 = tag_for("VPN", "19 bits", CORAL)
        self.say("But only nineteen bits: user addresses only use half the address space; the rest is for the kernel.",
                 late(0.5, Transform(t20, t19)))
        # S15.4
        t24 = tag_for("PFN", "24 bits → 64 GB", MEM_COLOR)
        t24.next_to(fl["PFN"], LEFT, buff=0.15)
        self.say("The PFN has twenty-four bits, enough for sixty-four gigabytes of physical memory.",
                 ent.light("PFN", MEM_COLOR), late(1.0, FadeIn(t24)))
        # S15.5
        t8 = tag_for("ASID", "8 bits", VIRT)
        self.say("Then the bits we know. A global bit, for pages shared by every process: if it's set, the ASID is ignored. "
                 "An eight-bit ASID.", late(1.2, ent.light("G", GOLD)), late(5.0, ent.light("ASID", VIRT)),
                 late(5.4, FadeIn(t8)))
        # S15.6
        q = label("256?", 18, CPU_COLOR).next_to(t8, RIGHT, buff=0.15)
        self.say("Eight bits is only two hundred fifty-six processes. What if more are running?", stu.change("curious"),
                 late(1.0, FadeIn(q, scale=0.6)))
        # S15.7
        self.say("Good question. I'll leave it with you.", prof.change("thinking"), late(1.0, FadeOut(q)))
        # S15.8
        self.say("A dirty bit, set when the page has been written. A valid bit. Three coherence bits, for how the hardware "
                 "caches the page.", late(0.3, ent.light("D", MISS)), late(2.6, ent.light("V", HIT)),
                 late(3.6, ent.light("C", DIM)))
        # S15.9
        wr = label("+ a wired register reserves slots for the OS", 18, DIM).move_to(P3(0, -0.05))
        self.say("Some slots are reserved for the OS, set with a wired register.", FadeIn(wr))
        # S15.10
        names = [("TLBP", "probe"), ("TLBR", "read"), ("TLBWI", "write index"), ("TLBWR", "write random")]
        chips = VGroup()
        for (n, c), x in zip(names, (-3.0, -1.2, 0.6, 2.4)):
            t = mono_text(n, 20, TEXT)
            r = RoundedRectangle(width=t.width + 0.3, height=0.42, corner_radius=0.08).set_fill(CARD_FILL, 1).set_stroke(KERNEL_COLOR, 2)
            cap = label(c, 14, DIM).next_to(r, DOWN, buff=0.08)
            chips.add(VGroup(r, t.move_to(r), cap).move_to(P3(x, -0.7)))
        lock = Padlock(size=0.4).move_to(P3(4.0, -0.62))
        self.say("And four instructions to manage it all: probe, read, write a given entry, write a random entry. "
                 "All privileged.", FadeOut(wr), late(0.6, LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in chips],
                                                                       lag_ratio=0.5, run_time=3.0)),
                 late(4.5, FadeIn(lock)))
        # S15.11
        p = proc(PROCESS_COLORS[3], "running", scale=0.5).move_to(P3(-4.2, -1.4))
        with self.narrate("Imagine what a user process could do if it could rewrite the TLB: just about anything."):
            self.play(FadeIn(p, shift=UP * 0.2), run_time=0.5)
            self.play(p.animate.shift(RIGHT * 0.35), run_time=0.6)
            self.play(lock.shake(), run_time=0.6)
            self.play(p.animate.shift(LEFT * 0.35), run_time=0.5)
            self.wait(0.8)
            self.play(FadeOut(VGroup(title, ent, t20, t24, t8, chips, lock, p)), run_time=0.8)
