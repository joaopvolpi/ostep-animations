import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def build_s15_end():
    ch, note = boot_chart()
    finish_now(ch.draw())
    for col, t in BOOT_ROWS:
        finish_now(ch.write_row(col, t, color=KERNEL_COLOR if t.startswith("illegal") else None))
    clock = AlarmClock(radius=0.25).next_to(ch.row(6), RIGHT, buff=0.15)
    return ch, note, clock


class S15Boot(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        ph = physical_64kb(slots=("OS", None, None, "A")).move_to(P3(4.7, 0.5))
        self.add(ph)
        self.solid(ph)
        ch, note = boot_chart()
        # S15.1
        self.say("The fourth moment is exceptions, and for that we go back to boot. The book shows boot and run as two timelines. First, the boot.",
                 FadeOut(ph), late(1.0, ch.draw()), late(4.0, FadeIn(note)))
        # S15.2
        self.say("The machine starts in kernel mode. The OS initializes the trap table.", late(2.0, ch.write_row(*BOOT_ROWS[0])))
        # S15.3
        with self.narrate("The hardware remembers the addresses of the handlers: system call, timer, illegal memory access, and illegal instruction."):
            self.play(ch.write_row(*BOOT_ROWS[1]), self.terms.note("exception handler"), run_time=0.7)
            self.play(ch.write_row(*BOOT_ROWS[2]), run_time=0.6)
            self.wait(0.6)
            self.play(ch.write_row(*BOOT_ROWS[3], color=KERNEL_COLOR), run_time=0.6)
            self.wait(0.4)
            self.play(ch.write_row(*BOOT_ROWS[4], color=KERNEL_COLOR), run_time=0.6)
        # S15.4
        with self.narrate("The OS starts the interrupt timer."):
            self.play(ch.write_row(*BOOT_ROWS[5]), run_time=0.6)
            self.play(ch.write_row(*BOOT_ROWS[6]), run_time=0.6)
            clock = AlarmClock(radius=0.25).next_to(ch.row(6), RIGHT, buff=0.15)
            self.play(FadeIn(clock), run_time=0.4)
        # S15.5
        self.say("It initializes the process table and the free list.", ch.write_row(*BOOT_ROWS[7]))
        # S15.6
        self.say("So the trap table now has two new rows.", stu.change("curious"),
                 late(0.6, Indicate(VGroup(ch.row(3), ch.row(4)), color=KERNEL_COLOR, scale_factor=1.05)))
        # S15.7
        self.say("Right. The OS decides, in advance, what to do when a process misbehaves. And what it will do is usually not nice. "
                 "It will most likely terminate the process. The OS is highly protective of the machine it is running.",
                 prof.change("explaining"))
