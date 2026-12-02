import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

LINES = ("1. Stack: automatic. Heap: malloc / free", "2. sizeof measures the type; strlen + 1",
         "3. Seven classic errors", "4. Library calls on brk / mmap; use valgrind")
YS = (1.3, 0.3, -0.7, -1.6)


def recap_icons():
    r1 = VGroup(HeapRow(3, cell=0.22, label=None), HeapRow(3, cell=0.22, label=None)).arrange(DOWN, buff=0.12)
    c = Square(0.3).set_fill(GOLD, 0.75).set_stroke(outline_of(GOLD), 2)
    r2 = VGroup(c, label("+1", 16, CPU_COLOR).next_to(c, UP, buff=0.04))
    r3 = VGroup(*[Dot(radius=0.06, color=RED) for _ in range(7)]).arrange(RIGHT, buff=0.08)
    r4 = magnifier_icon(0.4)
    icons = VGroup(r1, r2, r3, r4)
    for ic, y in zip(icons, YS):
        ic.move_to(P3(4.0, y))
    return icons


def build_recap():
    head = Text("Recap", font_size=34, color=VIRT).move_to(P3(-3.6, 2.2))
    lines = VGroup(*[Text(t, font_size=24) for t in LINES])
    for l, y in zip(lines, YS):
        l.move_to(P3(-5.0, y), aligned_edge=LEFT)
    return head, lines, recap_icons()


class S17Recap(Ep14Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        head, lines, icons = build_recap()
        # S17.1
        self.say("So, today:", FadeOut(self.desk), FadeOut(self.strip), stu.change("neutral"), prof.change("neutral"),
                 late(0.4, Write(head)), min_time=1.6)
        texts = ("The stack is automatic: the compiler allocates when you call, and frees when you return. "
                 "The heap is explicit: you malloc() and you free().",
                 "Use sizeof(), and remember it measures the type, not what the pointer points to. Strings need strlen() + 1.",
                 "Seven classic errors: forgetting to allocate, too little, uninitialized, leaks, dangling pointers, double frees, invalid frees.",
                 "malloc() and free() are library calls, built on brk and mmap(). Tools like valgrind help you find the rest.")
        # S17.2 - S17.5
        for t, l, ic in zip(texts, lines, icons):
            self.say(t, Write(l, run_time=1.0), FadeIn(ic, scale=0.8))
        self.beat(1.5)
