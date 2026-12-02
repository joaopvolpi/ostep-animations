import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

BX, BW = -1.4, 2.2


class S08Header(Ep17Scene):
    def construct(self):
        stu, prof = self.world("confused", "happy")
        # S08.1
        body = Rectangle(width=BW, height=1.7).set_fill(CORAL, 0.45).set_stroke(outline_of(CORAL), 2).move_to(P3(BX, 0.65))
        ptr = fs_ptr("ptr", 1.5, BX - BW / 2 - 0.05, label_x=-3.4)
        q = question_mark(0.45).next_to(body, RIGHT, buff=0.4)
        self.say("Now the bookkeeping we skipped. Remember, free gets only a pointer. So how does the library know how much to "
                 "put back on the list?", FadeIn(body), late(0.4, FadeIn(ptr)), late(3.5, FadeIn(q, scale=1.3)))
        # S08.2
        slab = FsHeaderSlab(["size: 20", "magic: 1234567"], width=BW, field_h=0.35, font_size=18)
        slab.move_to(P3(BX, 1.5 + slab.height / 2))
        self.solid(VGroup(slab, body))
        with self.narrate("Most allocators store a little extra information in a header, kept in memory just before the chunk "
                          "they hand out."):
            self.play(FadeOut(q), run_time=0.4)
            self.play(FadeIn(slab, shift=DOWN * 0.4), run_time=0.8)
            self.play(self.terms.show("header"))
        # S08.3
        br = Brace(body, RIGHT, buff=0.12, color=DIM)
        bt = label("the 20 bytes returned to caller", 18, DIM).next_to(br, RIGHT, buff=0.12)
        self.say("The program calls malloc of twenty, and gets back ptr. Right above ptr sits the header. It holds at least the "
                 "size, twenty.", FadeIn(br), FadeIn(bt), late(1.8, Indicate(ptr, color=CPU_COLOR)),
                 late(4.0, slab.glow(0)))
        # S08.4
        self.say("Ours also holds a magic number, a fixed value like one-two-three-four-five-six-seven, for a quick integrity "
                 "check.", late(1.2, slab.glow(1)), late(1.4, self.terms.note("magic number")))
        # S08.5
        code = CodeWalker("header_t *hptr = (header_t *) ptr - 1;", font_size=20).move_to(P3(0, -1.15))
        hptr = fs_ptr("hptr", 2.15, BX - BW / 2 - 0.05, label_x=-3.4)
        moving = ptr.arrow.copy()
        with self.narrate("When the program calls free of ptr, the library does simple pointer arithmetic: step back by the size "
                          "of one header, and you are on the header."):
            self.play(code.write_in(run_time=1.2))
            self.wait(1.8)
            self.add(moving)
            self.play(moving.animate.move_to(hptr.arrow.get_center()), run_time=0.8)
            self.play(FadeIn(hptr.text), ReplacementTransform(moving, hptr.arrow), run_time=0.5)
        # S08.6
        tk = tick_mark(0.28).next_to(slab.boxes[1], RIGHT, buff=0.15)
        self.say("It checks that the magic number is right. And it reads the size.", late(0.4, FadeIn(tk, scale=1.3)),
                 late(2.0, slab.glow(0)))
        # S08.7
        br2 = Brace(VGroup(slab, body), RIGHT, buff=0.12, color=CPU_COLOR)
        bt2 = label("N + header", 20, CPU_COLOR).next_to(br2, RIGHT, buff=0.12)
        with self.narrate("So a freed chunk is twenty bytes?"):
            self.play(stu.change("curious"), run_time=0.6)
        with self.narrate("Twenty plus the header. That small detail matters. When the program asks for N bytes, the library "
                          "doesn't look for a free chunk of N. It looks for N plus the size of the header."):
            self.play(prof.change("explaining"), FadeOut(VGroup(tk, br, bt)), run_time=0.6)
            self.wait(5.4)
            self.play(FadeIn(br2), FadeIn(bt2), run_time=0.6)
        # S08.8
        self.wait(0.6)
        self.play(FadeOut(VGroup(body, slab, ptr, hptr, br2, bt2, code)), run_time=0.6)
