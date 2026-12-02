import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def phys32():
    ph = PagedPhysMem(n_frames=32, frame_bytes=1024, width=0.7, frame_h=0.125, reserved={}, addresses=False,
                      frame_labels=False, font_size=10)
    ph.move_to(P3(-1.3, AS6_AT[1]))
    for c in ph.cells:
        c.set_stroke(MEM_COLOR, 1.2)
    labs = VGroup(*[mono(str(i), 12, DIM).next_to(ph.cells[i], RIGHT, buff=0.08) for i in (4, 10, 23, 28)])
    return ph, labs


class S06Zeros(Ep20Scene):
    def construct(self):
        stu, prof = self.world("excited", "worried")
        a = as16_pages()
        self.solid(a)
        regions = as16_fill_now(a)
        # start state: all pages empty-coloured until named
        fills = {i: a.cells[i].get_fill_color() for i in SEGS6}
        for i in range(16):
            a.cells[i].set_fill(mix(MEM_COLOR, BG, 0.78), 1)
        # S06.1
        self.say("So let's look harder at what's actually inside a page table. Take a tiny example: a sixteen-kilobyte address space with one-kilobyte pages. That's sixteen virtual pages.",
                 late(2.5, FadeIn(a)))
        ph, plabs = phys32()
        self.solid(ph)
        arrows = VGroup()

        def map_anims(vpn, pfn, region_lab):
            ar = Arrow(a.cells[vpn].get_right(), ph.cells[pfn].get_left(), buff=0.05, stroke_width=2.5,
                       max_tip_length_to_length_ratio=0.08, tip_length=0.15).set_color(TEXT)
            arrows.add(ar)
            anims = [a.cells[vpn].animate.set_fill(fills[vpn], 1), GrowArrow(ar), late(0.5, ph.fill_frame(pfn, "", MEM_COLOR))]
            if region_lab is not None:
                anims.append(FadeIn(region_lab))
            return anims

        lab_idx = {plabs[0]: 4, plabs[1]: 10, plabs[2]: 23, plabs[3]: 28}
        # S06.2
        self.say("The code uses virtual page zero, mapped to physical page ten.",
                 FadeIn(ph), FadeIn(plabs), late(1.0, AnimationGroup(*map_anims(0, 10, regions[0]))))
        # S06.3
        self.say("The heap uses page four, mapped to twenty-three.", *map_anims(4, 23, regions[1]))
        # S06.4
        others = [i for i in range(16) if i not in SEGS6]
        self.say("The stack uses the last two pages, fourteen and fifteen, mapped to twenty-eight and four.",
                 *map_anims(14, 28, regions[2]), late(1.2, AnimationGroup(*map_anims(15, 4, None))),
                 late(2.5, AnimationGroup(*[a.mark_invalid(i) for i in others], run_time=0.8)))
        # S06.5
        t, vl = table6()
        rows = [VGroup(*t.cells[r], *t.texts[r]) for r in range(16)]
        valid = [0, 4, 14, 15]
        self.say("Now the page table. Four valid entries.",
                 FadeIn(VGroup(t.header)), FadeIn(vl),
                 LaggedStart(*[FadeIn(rows[r]) for r in valid], lag_ratio=0.2, run_time=1.0),
                 late(1.2, AnimationGroup(*[t.highlight_row(r, GREEN_OK) for r in valid])))
        # S06.6
        br = Brace(t, RIGHT, buff=0.1).set_color(DIM)
        brl = label("12 invalid", 18, DIM).next_to(br, RIGHT, buff=0.08)
        self.say("And twelve invalid ones, valid bit zero, describing pages nobody uses.",
                 AnimationGroup(*[t.unhighlight_row(r) for r in valid]),
                 LaggedStart(*[FadeIn(rows[r]) for r in others], lag_ratio=0.1, run_time=1.6),
                 late(2.0, AnimationGroup(GrowFromCenter(br), FadeIn(brl))))
        self.add(t)
        # S06.7
        self.say("Three quarters of the table is about nothing.", stu.change("sad"))
        # S06.8
        self.say("And this is a tiny sixteen-kilobyte address space. Imagine a thirty-two bit one, and all the wasted entries in there. Actually, don't imagine it. It's far too gruesome.",
                 late(4.0, FadeOut(VGroup(br, brl, arrows, ph, plabs), run_time=0.8)))
