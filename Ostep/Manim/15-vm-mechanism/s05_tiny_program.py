import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

ASM = "128: movl 0x0(%ebx), %eax\n132: addl $0x03, %eax\n135: movl %eax, 0x0(%ebx)"


class S05TinyProgram(Ep15Scene):
    def construct(self):
        stu, prof = self.world("excited", "worried")
        a = as_a()
        t_code, t_stack = as_tags(a)
        self.solid(a)
        c_line = CodeWalker("x = x + 3;", font_size=20).move_to(P3(1.4, 1.3))
        asm = CodeWalker(ASM, font_size=18).move_to(P3(1.4, 1.3))
        # S05.1
        self.say("Now the program. One line of C: x = x + 3, where x is 3000.", prof.change("explaining"), stu.change("curious"),
                 FadeIn(a), late(0.8, FadeIn(c_line)), late(2.2, FadeIn(t_stack)))
        # S05.2
        self.say("The compiler turns it into three instructions: load x from memory into a register, add three, store it back.",
                 late(1.5, ReplacementTransform(c_line, asm)))
        # S05.3
        self.say("The instructions live at addresses 128, 132 and 135, in the code region near the top.",
                 late(1.5, FadeIn(t_code)), late(2.0, Indicate(VGroup(a.code, a.texts[0]), color=CORAL, scale_factor=1.0)))
        # S05.4
        self.say("The variable lives at fifteen kilobytes, on the stack, near the bottom of a sixteen-kilobyte address space.",
                 late(1.0, Indicate(VGroup(a.stack, a.texts[3], t_stack), color=CORAL, scale_factor=1.0)))
        # S05.5
        refs = [("fetch 128", 1, 0), ("load 15KB", 1, 3), ("fetch 132", 2, 0), ("fetch 135", 3, 0), ("store 15KB", 3, 3)]
        lst = VGroup()
        bar = asm.add_bar(CPU_COLOR, line=1)
        with self.narrate("Run it, and the process makes five memory references. Fetch the instruction at 128. Load from fifteen kilobytes. "
                          "Fetch at 132. Fetch at 135. Store to fifteen kilobytes."):
            self.play(FadeIn(bar), run_time=0.4)
            self.wait(1.4)
            for k, (txt, line, reg) in enumerate(refs):
                row = mono_text(txt, 18, CORAL)
                row.move_to(P3(0.2, -0.2 - 0.3 * k), aligned_edge=LEFT)
                lst.add(row)
                anims = [FadeIn(row, shift=RIGHT * 0.1), Indicate(VGroup(a.cells[reg], a.texts[reg]), color=CORAL, scale_factor=1.0)]
                if asm.bar_line(0) != line:
                    anims.append(asm.move_bar(0, line))
                self.play(*anims, run_time=0.6)
                self.wait(0.6)
        # S05.6
        self.say("Every one of these is a virtual address, the address the program thinks it is using.",
                 late(2.0, FadeOut(VGroup(asm, bar, lst))))
