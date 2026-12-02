import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S09Embedded(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        # S09.1
        ghost = DashedVMobject(Circle(radius=0.48).set_stroke(MEM_COLOR, 3), num_dashes=16)
        gq = mono_text("?", 26, MEM_COLOR)
        gnode = VGroup(ghost, gq).move_to(P3(-0.6, 0.6))
        self.say("One more puzzle. So far the free list has been a picture. Where does it actually live?",
                 prof.change("thinking"), late(1.5, FadeIn(gnode, scale=0.8)))
        # S09.2
        self.say("Easy. Every time you need a new node, call malloc.", stu.change("excited"))
        # S09.3
        loop = loop_arrow(0.75, color=RED).move_to(gnode)
        self.say("From inside malloc?", prof.change("happy"), Create(loop), min_time=1.8)
        # S09.4
        self.say("Oh.", stu.change("sad"), FadeOut(VGroup(gnode, loop)), min_time=1.2)
        # S09.5
        col = column()
        self.solid(col)
        self.say("Right. The library can't call itself. Instead, it builds the list inside the free space itself. Sounds weird. "
                 "It isn't that weird.", prof.change("explaining"), late(2.0, Create(col.frame)), late(2.4, FadeIn(col.hatch)))
        # S09.6
        a4 = ann("4KB heap (from mmap)", 0.0)
        self.say("Say the heap is four kilobytes, 4096 bytes, obtained from the OS with mmap.", late(1.0, FadeIn(a4)))
        # S09.7
        code = CodeWalker("typedef struct __node_t {\n    int size;\n    struct __node_t *next;\n} node_t;", font_size=16)
        code.move_to(P3(-4.35, 0.0))
        self.say("Each node of the list is just two fields: a size, and a pointer to the next node.", code.write_in(run_time=1.6))
        # S09.8
        fh = header(col, 0, "size: ----", "next: 0")
        hd = head_for(col, fh)
        self.allow_overlap(fh, col, "the node lives inside the heap")
        self.solid(fh)
        self.say("At the start, there is one node, sitting at the very beginning of the heap. Its next is null.",
                 late(1.0, FadeIn(fh, shift=DOWN * 0.3)), late(1.8, FadeIn(hd)), late(4.0, fh.glow(1)))
        # S09.9
        tag = addr_tag()
        with self.narrate("And its size is 4096 minus the size of the node itself: 4088 bytes. Say this heap starts at virtual "
                          "address sixteen kilobytes."):
            self.wait(2.2)
            self.play(fh.retext(0, "size: 4088"), run_time=0.6)
            self.wait(1.0)
            self.play(FadeOut(code), FadeOut(a4), FadeIn(tag), run_time=0.7)
