# 13 — The Abstraction: Address Spaces · Scene breakdown
> Script: Ostep/Scripts/13-vm-intro.md · Scenes: 20 · Est. duration: ~11:30

## Visual overview
- **Core metaphor: one memory column, drawn two ways.** The `Memory` prop (0 at the top) carries the
  episode. First it is *physical* memory (Figure 13.1's one-program machine, then Figure 13.2's
  512KB machine), then it becomes *one process's private picture*: the 16KB **address space** of
  Figure 13.3 (code / heap / free / stack). The pivotal image (S12) is that private column lifting
  off and landing on A's slice of the physical column at 320KB; S13 turns it into a load from
  virtual 0 bent to physical 320KB.
- **One prop world at a time.** Each scene clears the previous world before it builds its own; only
  the chrome (badge, crux strip from S12 to S17, hosts) and the few props named as hand-offs cross a cut.
- **Two canonical columns** (built in `ostep_lib/props/p13_addrspace.py`, reused by 14 and 15):
  - *AS16*: `address_space_16kb()` (exists, built for 12): regions code / heap / (free, 6) / stack,
    addresses 0KB, 1KB, 2KB, 15KB, 16KB, hatched free with a not-to-scale break mark, owner frame.
  - *PHYS512*: `physical_512kb()` (new): Figure 13.2, slices OS / free / C / B / free / A / free (free
    weight 2), addresses 0KB … 512KB every 64KB. OS slice `KERNEL_COLOR`, A/B/C slices in the process
    colors, free slices hatched.
- **Key terms (Term unveil): *address space* (S09), *virtual address* (S13), *virtualizing memory* (S14).**
  Term notes: *multiprogramming* (S04), *time sharing* (S05), *protection* (S08), *stack* and *heap* (S10),
  *transparency* (S15), *efficiency* (S16), *isolation* (S17). A docked term fades by itself after 2 s.
- **Crux:** card in S12 ("How do you virtualize memory?" + the book's full crux as the subtitle), read
  aloud, docks at y = 3.0; the strip stays S12–S17 and fades in S18 #1.

### Persistent assignments
| Thing | Look |
|---|---|
| Process A | `Process(color=PROCESS_COLORS[0])` coral; its slice/column outline is coral. |
| Process B | `PROCESS_COLORS[1]` mint (the scribbler in S08). |
| Process C | `PROCESS_COLORS[2]` gold. |
| OS | `KERNEL_COLOR` block. |
| Section badge | `SectionBadge("13 · Address Spaces", VIRT)` at (−6.6, 3.6), S01 → S20 #2. |
| Hosts | `host_pair`, corner mode S02–S19, dialogue mode in S20. Content stays in x ∈ [−4.9, 4.9] when it reaches y < −1.4. |
| Goal rings | S15–S17: three rings (r = 0.32) at (−1.6, −2.0), (0, −2.0), (1.6, −2.0), each filling with its goal's icon and a font-18 name under it (y = −2.6). |

- Props used: Terminal, `CodeWalker`, Memory, AS16, PHYS512 (new), CPU, Queue, Disk, Process,
  `ClockIcon`, `punch_cards_icon`, `desktop_icon`, `save_slot`, `Padlock`, `GearPair`, `Peach`,
  `glass_pane`, `SpeedGauge`, `ep_tag`, `tick_mark`, `x_mark`, CruxCard, TermHighlight, SectionBadge.

## Scenes

### S01 — The numbers that lie   (beats: B01, first part) · ~0:40
**Purpose:** hook: the three addresses a C program prints are not real.
**Starts with:** empty (cut from 12's end card "Next: 13 · Address Spaces").
**Layout:** `va.c` code panel (`CodeWalker`, font 18) centered at (0, 0.4); then a Terminal 7.6 × 2.4 at (0, 0.4).
Hosts not on screen yet.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Write a tiny C program." | Badge `Write`s top-left (stays → hand-off). The `va.c` panel (the book's 8 lines) `FadeIn` at center (out: #3). |
| 2 | "Print the address of `main`. Print the address of a variable on the stack. Print a pointer you got from `malloc`." | A highlight bar (out: #3) lands on the `main` printf, then the `&x` printf, then the `malloc` printf, on each phrase. |
| 3 | "Run it, and out come three big, strange numbers." | Code panel and bar `FadeOut`. The Terminal `FadeIn` at center (stays → hand-off); `./va` is typed; three lines print: "location of code : 0x1095afe50", "location of heap : 0x1096008c0", "location of stack: 0x7fff691aea64" (stay → hand-off). |
| 4 | "Here is a secret. None of those numbers is real." | A jagged red crack (3-segment polyline) runs across each hex number, one by one (stay → hand-off). |
| 5 | "Every address you have ever printed from a program is a fiction, a story the operating system tells your program." | A rotated stamp "FICTION" (`KERNEL_COLOR` frame) thumps onto the terminal's right side (stays → hand-off). Pause 1 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge | #1 | stays → hand-off | — |
| `va.c` panel + bar | #1, #2 | #3 | `FadeOut` |
| Terminal + 3 lines | #3 | stays → hand-off (out S02 #3) | — |
| Cracks ×3 | #4 | stays → hand-off (out S02 #3) | — |
| "FICTION" stamp | #5 | stays → hand-off (out S02 #2) | — |

**Characters:** none yet.
**Bridge:** 12 ended on "Next time: address spaces"; the episode opens on the concrete experiment that motivates them.
**Ends with:** badge; Terminal at (0, 0.4) with `./va` and the three cracked lines; "FICTION" stamp on its right side.
**Implementation notes:** `va.c` verbatim from the book (Figure 13.4 listing). Terminal and lines come from one `common.py` builder (reused in S18).

### S02 — "Fake?"   (beats: B01, second part) · ~0:20
**Purpose:** the Student's reaction; the Professor reframes and calls back to 12's rule.
**Starts with:** badge; Terminal at (0, 0.4) with `./va` and the three cracked lines; "FICTION" stamp on its right side.
**Layout:** hosts enter in corner mode; the terminal stays where it is until #3.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The addresses my program prints are *fake*?" | Hosts `FadeIn` in corner mode (stay → hand-off). Student → surprised. |
| 2 | ""Fake" is harsh. Remember last time: every address a program generates is virtual. Let's say carefully arranged." | Professor → happy. The stamp `Transform`s into a softer stamp "ARRANGED" (`DIM` frame) (out: #3). |
| 3 | "To see why the OS tells this story, we have to go back to a time when it didn't need to." | Terminal, lines, cracks and stamp `FadeOut`. Professor → explaining. Student → curious. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Hosts (corner) | #1 | stays → hand-off | — |
| Stamp (FICTION → ARRANGED) | S01 #5 | #3 | `Transform` in #2, `FadeOut` in #3 |
| Terminal, lines, cracks | S01 | #3 | `FadeOut` |

**Characters:** Student surprised → curious; Professor happy → explaining.
**Bridge:** the Student repeats the Narrator's claim as a question.
**Ends with:** badge; hosts in corner mode (Student curious, Professor explaining); empty center.

### S03 — When memory was easy   (beats: B02) · ~0:55
**Purpose:** Figure 13.1: OS at 0, one program from 64KB on, nothing hidden.
**Starts with:** badge; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** early column `Memory(regions=[("OS",1),("Current program",5)], width=2.2, height=4.0)` at (−2.0, 0.2),
addresses "0KB", "64KB" left, "max" under the bottom-left corner. Process A (scale 0.8) with its feet at (2.2, −0.6).
Price tag (rounded rect "$$$$$$", `CPU_COLOR`) at (2.2, 1.6).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "In the early days, memory was simple." | The column outline `Create`s (cells only, empty) (stays → hand-off; out S04 #1). |
| 2 | "Physical memory looked like a single column, with address zero at the top." | "0KB" writes at the top-left and `Indicate`s. |
| 3 | "First comes the operating system: really just a library of routines, sitting at address zero." | The OS cell fills `KERNEL_COLOR`, "OS" writes in it. |
| 4 | "Above it, one running program, starting at sixty-four kilobytes, and using all the rest." | The program region fills coral (0.45), "Current program" writes; "64KB" and "max" write. |
| 5 | "That's it. No illusions. The program sees the real machine, the real addresses." | Process A `FadeIn` (stays → hand-off; out S04 #1); a solid coral arrow from A to the program region (stays → hand-off; out S04 #1). |
| 6 | "Life was easy for OS developers." | Professor → happy. |
| 7 | "So what changed?" | Student → curious. |
| 8 | "Money. Those machines cost hundreds of thousands, even millions of dollars." | Professor → explaining. The price tag floats in (stays → hand-off; out S04 #1). |
| 9 | "Leaving one idle while a single program waits is a very expensive way to wait." | A → blocked (clock extra). The price tag shakes. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Early column (cells, texts, addresses) | #1–#4 | stays → hand-off (out S04 #1) | — |
| Process A | #5 | stays → hand-off (out S04 #1) | — |
| Arrow A → program | #5 | stays → hand-off (out S04 #1) | — |
| Price tag | #8 | stays → hand-off (out S04 #1) | — |

**Characters:** Professor explaining → happy → explaining; Student curious.
**Bridge:** "go back to a time when it didn't need to" → "In the early days, memory was simple."
**Ends with:** badge; hosts in corner mode (Student curious, Professor explaining); early column at (−2.0, 0.2); A (blocked) at (2.2, −0.6) with its arrow; price tag at (2.2, 1.6).
**Implementation notes:** adapted from Figure 13.1.

### S04 — Sharing the machine   (beats: B03) · ~0:45
**Purpose:** multiprogramming keeps the CPU busy; callback to 04's queue.
**Starts with:** badge; hosts in corner mode (Student curious, Professor explaining); early column at (−2.0, 0.2); A (blocked) at (2.2, −0.6) with its arrow; price tag at (2.2, 1.6).
**Layout:** CPU (size 1.2) at (−1.0, 1.0) with A running on it; `Queue("Ready")` centered at (−1.0, −1.1) holding B and C
(scale 0.6); a blocked tray: `ClockIcon` at (2.6, 1.2) with a "blocked" label (font 20) under it, A stands below at (2.6, 0.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So people started to share." | Early column, arrow, price tag and A `FadeOut`. CPU with A (running) and the queue with B, C `FadeIn` (stay → hand-off). |
| 2 | "First came multiprogramming." | Term note: *multiprogramming*. |
| 3 | "Several programs are ready to run at the same time, and when one stops to wait for an I/O, the OS switches to another." | A → blocked and hops off the CPU to (2.6, 0.0); the clock and "blocked" label fade in above it (stay → hand-off). B hops from the queue onto the CPU (running); C slides forward. |
| 4 | "The CPU stays busy. Utilization goes up." | The CPU glows (`Indicate`, `CPU_COLOR`) twice. |
| 5 | "You remember this from the ready queue and the blocked state:" | `ep_tag("→ Ep. 04")` under the queue label's right end (out: #6). |
| 6 | "the same trick that helps the CPU is about to cause trouble for memory." | Tag `FadeOut`. A small blue `Memory(cells=3)` (0.6 × 1.2) fades in at (−4.0, 1.0) with a red "!" beside it (both out S05 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S03 stage | S03 | #1 | `FadeOut` |
| CPU (with B after #3) | #1 | stays → hand-off (out S05 #1) | — |
| Queue + C | #1 | stays → hand-off (out S05 #1) | — |
| A (blocked) + clock + "blocked" | #1, #3 | stays → hand-off (out S05 #1) | — |
| Docked term "multiprogramming" | #2 | #2 + 2 s | fades by itself |
| `ep_tag` | #5 | #6 | `FadeOut` |
| Mini memory + "!" | #6 | stays → hand-off (out S05 #1) | — |

**Characters:** Professor explaining; Student curious → neutral.
**Bridge:** the expensive idle machine → "So people started to share."
**Ends with:** badge; hosts in corner mode (Student neutral, Professor explaining); CPU at (−1.0, 1.0) with B running; queue at (−1.0, −1.1) with C; A blocked at (2.6, 0.0) under the clock and "blocked"; mini memory with "!" at (−4.0, 1.0).

### S05 — Time sharing   (beats: B04, first half) · ~0:35
**Purpose:** people wanted interactive answers: time sharing.
**Starts with:** badge; hosts in corner mode (Student neutral, Professor explaining); CPU at (−1.0, 1.0) with B running; queue at (−1.0, −1.1) with C; A blocked at (2.6, 0.0) under the clock and "blocked"; mini memory with "!" at (−4.0, 1.0).
**Layout:** batch side at (−2.4, 0.5): `punch_cards_icon` + a `ClockIcon` (r 0.35) to its right. Live side: three
`desktop_icon`s (width 1.2) at (−2.6, 0.4), (0, 0.4), (2.6, 0.4), each with a small green tick under it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Then people wanted more." | The whole S04 stage `FadeOut`. |
| 2 | "Programmers were tired of waiting hours between debug cycles." | Punch cards and clock `FadeIn` at (−2.4, 0.5) (out: #3); the clock spins 3 turns. Student → bored. |
| 3 | "They wanted to sit at the machine and get an answer *now*." | Cards and clock `FadeOut`. One desktop `FadeIn` at (0, 0.4) (stays → hand-off) with a tick that pops (stays → hand-off). Student → excited. |
| 4 | "This is time sharing: many users, each wanting an interactive, timely response." | Term note: *time sharing*. Two more desktops slide out of the first to (−2.6, 0.4) and (2.6, 0.4), each with its tick (stay → hand-off). |
| 5 | "So run one program for a while, then switch to the next one. We already know how to switch the CPU. What's the catch?" | Student → curious. The three ticks blink in turn, left to right (a round-robin hint). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S04 stage | S04 | #1 | `FadeOut` |
| Punch cards + clock | #2 | #3 | `FadeOut` |
| Desktops ×3 + ticks | #3, #4 | stays → hand-off (out S06 #1) | — |
| Docked term "time sharing" | #4 | #4 + 2 s | fades by itself |

**Characters:** Student neutral → bored → excited → curious; Professor explaining.
**Bridge:** "about to cause trouble for memory" → "Then people wanted more."
**Ends with:** badge; hosts in corner mode (Student curious, Professor explaining); three desktops with ticks at y = 0.4.

### S06 — The slow way   (beats: B04, second half) · ~0:45
**Purpose:** swapping all of memory to disk on every switch is far too slow.
**Starts with:** badge; hosts in corner mode (Student curious, Professor explaining); three desktops with ticks at y = 0.4.
**Layout:** physical `Memory(cells=6, width=1.8, height=3.0, addresses=False)` at (−3.0, 0.8) (high enough that the Student's bubble in #7 clears it); CPU (size 1.0) at (0.4, 1.3);
`Disk` (label "disk") at (3.4, −0.2). Save slot (0.6) at (0.4, −0.6).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Memory. A program expects all of memory to itself." | Desktops `FadeOut`. Professor → explaining. Memory (all 6 cells coral), CPU with A running, Disk `FadeIn` (stay → hand-off). |
| 2 | "So here is the naive way: stop A, copy *everything* in memory out to the disk," | A `FadeOut` from the CPU. Six coral blocks fly from the cells into the disk one after another (each block `FadeOut` as it lands); the cells clear. Disk spins. |
| 3 | "load B from the disk, run B for a while, and so on." | Six mint blocks fly from the disk into the cells (cells fill mint). B `FadeIn` on the CPU (stays → hand-off). |
| 4 | "Saving the registers is quick: a few numbers." | Save slot `FadeIn` under the CPU (out: #5), a tick pops on it (out: #5). |
| 5 | "But saving all of memory to disk is brutally slow, and the bigger memory grows, the worse it gets." | Slot and tick `FadeOut`. Another swap starts, much slower: the mint blocks of cells 5, 4, 3 crawl to the disk (those cells clear); the disk spins slowly. |
| 6 | "The CPU sits idle while the disk grinds." | The CPU dims to 0.35 and B → blocked; a `ClockIcon` beside the CPU spins (out: S07 #1). |
| 7 | "That's awful. Just leave them there!" | Student → frustrated; speech bubble "Just leave them there!" (out: S07 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Desktops | S05 | #1 | `FadeOut` |
| Memory, CPU, Disk | #1 | stays → hand-off (out S07 #1) | — |
| A on CPU | #1 | #2 | `FadeOut` |
| Flying blocks | #2, #3, #5 | same row | each `FadeOut` on landing |
| B on CPU (blocked after #6) | #3 | stays → hand-off (out S07 #1) | — |
| Save slot + tick | #4 | #5 | `FadeOut` |
| Idle clock | #6 | stays → hand-off (out S07 #1) | — |
| Student's bubble | #7 | stays → hand-off (out S07 #1) | — |

**Characters:** Professor explaining; Student curious → frustrated.
**Bridge:** the Student's "What's the catch?" is answered: "Memory."
**Ends with:** badge; hosts in corner mode (Student frustrated with the bubble "Just leave them there!", Professor explaining); Memory at (−3.0, 0.8) (cells 0–2 mint, cells 3–5 cleared); CPU dimmed with B blocked; idle clock; Disk.

### S07 — Everyone stays in memory   (beats: B05, first half) · ~0:40
**Purpose:** Figure 13.2: processes stay in memory together; switching is fast again.
**Starts with:** badge; hosts in corner mode (Student frustrated with the bubble "Just leave them there!", Professor explaining); Memory at (−3.0, 0.8) (cells 0–2 mint, cells 3–5 cleared); CPU dimmed with B blocked; idle clock; Disk.
**Layout:** PHYS512 (`physical_512kb()`, 2.0 × 4.4) at (−2.6, 0.1), addresses on its left. CPU (size 1.0) at (2.4, 1.3)
with A running; `Queue("Ready")` at (2.4, −0.8) with B and C (scale 0.55).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Exactly. Leave the processes in memory and switch between them there." | Bubble, Memory, CPU, B, clock and Disk `FadeOut`. Professor → happy. Student → neutral. |
| 2 | "Here's the book's picture of a 512-kilobyte machine." | PHYS512 outline and addresses `Create` (slices empty) (stays → hand-off). |
| 3 | "The OS at the top." | The OS slice fills `KERNEL_COLOR` with "OS". |
| 4 | "Then three processes, A, B and C, each with a small slice carved out for it." | C, B, A slices fill in turn with their colors and letters; free slices show their hatching. |
| 5 | "One CPU, so one runs while the other two wait in the ready queue." | CPU with A (running) and the queue with B, C `FadeIn` at the right (stay → hand-off). |
| 6 | "Switching is fast again." | A and B swap places (A hops into the queue's last slot, B hops onto the CPU) in 0.8 s; then they swap back. |
| 7 | "But now there's a new problem." | Pause 0.5 s. Professor → thinking. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S06 stage + bubble | S06 | #1 | `FadeOut` |
| PHYS512 | #2–#4 | stays → hand-off | — |
| CPU + A, queue + B, C | #5 | stays → hand-off (out S09 #1) | — |

**Characters:** Professor happy → thinking; Student frustrated → neutral.
**Bridge:** "Just leave them there!" → "Exactly. Leave the processes in memory…"
**Ends with:** badge; hosts in corner mode (Student neutral, Professor thinking); PHYS512 at (−2.6, 0.1) fully filled; CPU at (2.4, 1.3) with A running; ready queue at (2.4, −0.8) with B, C.
**Implementation notes:** Figure 13.2 exactly.

### S08 — Protection   (beats: B05, second half) · ~0:40
**Purpose:** sharing memory creates the protection problem.
**Starts with:** badge; hosts in corner mode (Student neutral, Professor thinking); PHYS512 at (−2.6, 0.1) fully filled; CPU at (2.4, 1.3) with A running; ready queue at (2.4, −0.8) with B, C.
**Layout:** unchanged. The reach arrow curves on the column's right side, from B's slice (192–256KB) down to A's
slice (320–384KB). Padlocks (size 0.3) sit on the column's right edge at the slice borders.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Wait. If we all live in one memory, what stops B from just reaching over and scribbling on A?" | Student → confused. CPU and queue dim to 0.3. A mint curved arrow grows from B's slice to A's slice (out: #3); a red scribble zigzag appears inside A's slice (out: #3). |
| 2 | "Nothing. Yet." | Professor → worried. |
| 3 | "That's called a protection problem." | Term note: *protection*. Arrow and scribble `FadeOut`. Closed padlocks click onto the right edge at the slice borders around A, B and C (stay → hand-off; out S09 #1). |
| 4 | "You do not want a process to read another's memory, or worse, write to it. Or to touch the OS's own memory." | A short arrow from C's slice toward the OS slice bounces back and `FadeOut`s in the same row; a padlock on the OS slice border (stays → hand-off; out S09 #1) shakes. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Reach arrow, scribble | #1 | #3 | `FadeOut` |
| Docked term "protection" | #3 | #3 + 2 s | fades by itself |
| Padlocks (slice borders + OS) | #3, #4 | stays → hand-off (out S09 #1) | — |
| Bounce arrow | #4 | #4 | `FadeOut` |

**Characters:** Student neutral → confused; Professor thinking → worried.
**Bridge:** "a new problem" → the Student names it.
**Ends with:** badge; hosts in corner mode (Student confused, Professor worried); PHYS512 with padlocks on its right edge; CPU and queue dimmed to 0.3.

### S09 — An easy-to-use picture   (beats: B06) · ~1:00
**Purpose:** the **address space**: the program's own picture of memory; the 16KB example and its code region.
**Starts with:** badge; hosts in corner mode (Student confused, Professor worried); PHYS512 with padlocks on its right edge; CPU and queue dimmed to 0.3.
**Layout:** AS16 (`address_space_16kb(owner_color=COL["A"])`, 1.6 × 4.4) at (0, 0.1): drawn first as an empty outline
(regions unfilled, texts and addresses hidden), then revealed piece by piece. Process A (scale 0.7) feet at (−2.6, −0.8).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So the OS needs a better idea." | PHYS512, padlocks, CPU, queue, A, B, C `FadeOut`. Professor → explaining. Student → curious. |
| 2 | "Not raw memory, but an *easy-to-use picture* of memory, one for each program." | AS16's outline (coral frame) `Create`s at center (stays → hand-off). Process A `FadeIn` at its left (stays → hand-off; out S10 #1). |
| 3 | "We call this abstraction the address space." | Term unveil: *address space*. |
| 4 | "It is the running program's view of memory in the system, and understanding it is the key to understanding how memory is virtualized." | A coral dotted "view" line from A to the column (out: #5). |
| 5 | "What's in it? Everything the program needs. The code: the instructions have to live in memory somewhere." | View line `FadeOut`. The code region fills and "code" writes. |
| 6 | "And two more things we'll get to in a second." | Heap and stack regions flash faintly (no labels yet). |
| 7 | "Let's use a tiny example. Sixteen kilobytes of address space." | "0KB" and "16KB" write. |
| 8 | "The book uses tiny examples because the math is easier. The code sits at the top, starting at address zero and packed into the first kilobyte." | "1KB" writes; the code region `Indicate`s. |
| 9 | "Code is static, so we know it won't need any more room." | A small bracket on the code region's right side with "fixed" (font 18) (out: S10 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S08 stage | S08 | #1 | `FadeOut` |
| AS16 (A-owned) | #2, revealed #5–#8 | stays → hand-off | — |
| Process A | #2 | stays → hand-off (out S10 #1) | — |
| View line | #4 | #5 | `FadeOut` |
| "fixed" bracket | #9 | stays → hand-off (out S10 #1) | — |

**Characters:** Professor worried → explaining; Student confused → curious.
**Bridge:** "Or to touch the OS's own memory" → "So the OS needs a better idea."
**Ends with:** badge; hosts in corner mode (Student curious, Professor explaining); AS16 at (0, 0.1) with code filled and addresses 0KB, 1KB, 16KB (heap, free, stack drawn but unlabeled; free hatching hidden); A at its left; "fixed" bracket on the code region.
**Implementation notes:** Figure 13.3. AS16's parts (`cells` fills, `texts`, `addresses`, `hatch`, `brk`, `free_plate`) start hidden.

### S10 — Stack and heap   (beats: B07, first half) · ~0:45
**Purpose:** what the stack and the heap are for.
**Starts with:** badge; hosts in corner mode (Student curious, Professor explaining); AS16 at (0, 0.1) with code filled and addresses 0KB, 1KB, 16KB (heap, free, stack drawn but unlabeled; free hatching hidden); A at its left; "fixed" bracket on the code region.
**Layout:** AS16 slides to (−1.6, 0.1). Code panel (`CodeWalker`, font 18) at (2.6, 0.9):
`int main() {` / `  int x = 3;` / `  int *p = malloc(4);` / `}`. Variable boxes (0.35, mono) "x" and "p".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "You said two more things." | A and the "fixed" bracket `FadeOut`. AS16 slides to (−1.6, 0.1). Code panel `FadeIn` at the right (stays → hand-off; out S11 #1). |
| 2 | "The stack keeps track of where the program is in the function call chain." | Term note: *stack*. Stack region fills, "stack" writes; "15KB" writes. |
| 3 | "It holds local variables, arguments, and return values, and it grows and shrinks as functions call and return." | Bar on line 2 (stays → hand-off, moves in #4); box "x" flies from line 2 into the stack (stays → hand-off; out S11 #1). |
| 4 | "The heap is for dynamically allocated memory: what you get from `malloc()` in C, or `new` in C++ or Java." | Term note: *heap*. Bar moves to line 3. Heap region fills, "heap" writes; "2KB" writes; the free region's label, hatching and break mark fade in. |
| 5 | "The program asks for it, the program is responsible for it." | Box "p" flies from line 3 into the heap (stays → hand-off; out S11 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| A, "fixed" bracket | S09 | #1 | `FadeOut` |
| Code panel + bar | #1, #3 | stays → hand-off (out S11 #1) | — |
| Docked terms "stack", "heap" | #2, #4 | + 2 s | fade by themselves |
| Boxes "x", "p" | #3, #5 | stays → hand-off (out S11 #1) | — |

**Characters:** Student curious; Professor explaining.
**Bridge:** "two more things we'll get to in a second" → the Student: "You said two more things."
**Ends with:** badge; hosts in corner mode (Student curious, Professor explaining); AS16 at (−1.6, 0.1) complete (all regions and addresses); code panel at (2.6, 0.9) with the bar on line 3; "x" in the stack, "p" in the heap.

### S11 — Opposite ends   (beats: B07, second half) · ~0:50
**Purpose:** heap and stack grow toward each other; the layout is a convention.
**Starts with:** badge; hosts in corner mode (Student curious, Professor explaining); AS16 at (−1.6, 0.1) complete (all regions and addresses); code panel at (2.6, 0.9) with the bar on line 3; "x" in the stack, "p" in the heap.
**Layout:** AS16 slides back to (0, 0.1); growth arrows inside the free region.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Both of these grow and shrink while the program runs, so where do we put them?" | Code panel, bar, "x" and "p" `FadeOut`. AS16 slides to (0, 0.1). |
| 2 | "At opposite ends." | Heap and stack regions `Indicate` together. |
| 3 | "The heap starts just after the code, at one kilobyte, and grows down." | "1KB" `Indicate`s; `grow_heap(0.35)`; the heap's arrow appears under it (stays → hand-off). |
| 4 | "The stack starts at the bottom, at sixteen kilobytes, and grows up." | "16KB" `Indicate`s; `grow_stack(0.35)`; the stack's arrow appears above it (stays → hand-off). |
| 5 | "Each has room to grow, and the free space in the middle is shared." | Free region pulses. |
| 6 | "One honest note. This layout is a convention. You could arrange things differently," | Professor → explaining. Student → neutral. |
| 7 | "and when we get to threads, several stacks will have to share one address space, so this neat picture will stop working." | A dashed ghost block "stack 2" appears inside the free region, left of the arrows (out: #8); `ep_tag("threads → Ep. 26")` right of the column at (2.2, −0.6) (out: #8). |
| 8 | "And real programs hold other things too, like statically initialized variables. We're ignoring those for now." | Ghost and tag `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Code panel, bar, "x", "p" | S10 | #1 | `FadeOut` |
| Growth arrows | #3, #4 | stays → hand-off (out S12 #1) | — |
| Ghost stack + ep_tag | #7 | #8 | `FadeOut` |

**Characters:** Professor explaining; Student curious → neutral.
**Bridge:** "the program is responsible for it" → "Both of these grow and shrink…"
**Ends with:** badge; hosts in corner mode (Student neutral, Professor explaining); AS16 at (0, 0.1) (heap and stack grown 0.35 each) with both growth arrows.
**Implementation notes:** arrows from `AddressSpace.region_arrows()`, built after each growth so they sit at the new edges. The addresses stay at their original marks (they label the starting layout).

### S12 — The lie   (beats: B08) · ~1:15
**Purpose:** the address space is an abstraction; A really sits at 320KB; the crux.
**Starts with:** badge; hosts in corner mode (Student neutral, Professor explaining); AS16 at (0, 0.1) (heap and stack grown 0.35 each) with both growth arrows.
**Layout:** AS16 moves to (−3.4, 0.0), scale 0.8. PHYS512 at (3.0, 0.0), scale 0.8. Crux card (width 10) at (0, 0.3) once the columns have left.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now the twist. When we describe this address space, we are describing an *abstraction*." | Growth arrows `FadeOut`. AS16 moves to (−3.4, 0.0), scale 0.8 (stays; out #5). |
| 2 | "The program is not really in memory at addresses zero through sixteen kilobytes. It's loaded at some arbitrary physical address." | PHYS512 `FadeIn` at (3.0, 0.0), scale 0.8 (out: #5). |
| 3 | "Look at the 512-kilobyte machine again. Process A is not at zero. It sits at three hundred and twenty kilobytes." | "320KB" `Indicate`s. A translucent copy of AS16 lifts off, arcs right and shrinks onto A's slice (`memory_copy_fly`); it stays there (out: #5). Student → surprised. |
| 4 | "B and C are elsewhere. And yet every one of them believes its own memory starts at zero." | B's and C's slices `Indicate` in turn; at each, a tiny mono "0" tag flashes at the slice's right edge and fades in the same row. |
| 5 | "So here is the crux of it: How do you virtualize memory?" | Landed copy, AS16 and PHYS512 `FadeOut`. The crux card writes at (0, 0.3) (`say_crux`). |
| 6 | "How can the OS build a private, potentially large address space for many running processes, all sharing one physical memory?" | The card's subtitle fades in; then the card docks to the strip at y = 3.0 (stays → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Growth arrows | S11 | #1 | `FadeOut` |
| AS16 | S09 | #5 | `FadeOut` |
| PHYS512 | #2 | #5 | `FadeOut` |
| Flying/landed copy | #3 | #5 | `FadeOut` |
| "0" tags | #4 | #4 | `FadeOut` |
| Crux card → strip | #5 | stays → hand-off (out S18 #1) | — |

**Characters:** Professor explaining; Student neutral → surprised.
**Bridge:** "We're ignoring those for now" → "Now the twist."
**Ends with:** badge; crux strip "How do you virtualize memory?" at y = 3.0; hosts in corner mode (Student surprised, Professor explaining); empty center.
**Implementation notes:** the book's crux is titled "How to virtualize memory"; the card's subtitle is its question, abridged. `say_crux(card, lead="So here is the crux of it: {q}", dock=True)`.

### S13 — A virtual address   (beats: B09, first half) · ~0:50
**Purpose:** a load from virtual 0 really goes to physical 320KB.
**Starts with:** badge; crux strip "How do you virtualize memory?" at y = 3.0; hosts in corner mode (Student surprised, Professor explaining); empty center.
**Layout:** AS16 (A-owned, grown version) at (−3.6, −0.1), scale 0.8 (top at ≈ 1.7). PHYS512 at (3.4, −0.1), scale 0.8.
CPU (size 0.8) at (0, 1.6) with A (scale 0.45) on it; "load 0" (mono 22) under the CPU at (0, 0.85). Small `GearPair` (0.4) at (0, −0.6).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Here is what that means in practice. Process A runs a load from address zero." | Student → curious. AS16, PHYS512, CPU with A and "load 0" `FadeIn` (all stay → hand-off; out S14 #4). |
| 2 | "We call this a virtual address. It is what the program sees." | Term unveil: *virtual address*. Then a coral arrow from "load 0" to AS16's top ("0KB") (stays → hand-off). |
| 3 | "But the data isn't at physical address zero. That's where the OS lives." | A dashed grey arrow from "load 0" toward PHYS512's OS slice, with a red `x_mark` on it (both out: #4). |
| 4 | "The OS, together with some help from the hardware, makes sure the load goes to physical address three hundred and twenty kilobytes, where A really is." | Dashed arrow and x `FadeOut`. Gears `FadeIn` and spin (stay → hand-off); a coral arrow runs from AS16's top through the gears to A's slice at 320KB (stays → hand-off); the slice `Indicate`s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| AS16, PHYS512, CPU + A, "load 0" | #1 | stays → hand-off (out S14 #4) | — |
| Arrow load → 0KB | #2 | stays → hand-off (out S14 #4) | — |
| Dashed arrow + x | #3 | #4 | `FadeOut` |
| Gears + translation arrow | #4 | stays → hand-off (out S14 #4) | — |

**Characters:** Student surprised → curious; Professor explaining.
**Bridge:** the crux asks how; "Here is what that means in practice."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); AS16 left, PHYS512 right, CPU with A and "load 0", arrow to 0KB, gears at (0, −0.6) and the translation arrow to 320KB.
**Implementation notes:** the translation arrow is two segments (AS16 top-right → gears, gears → A slice left edge) like 12's S06.

### S14 — Virtualizing memory   (beats: B09, second half) · ~0:45
**Purpose:** name the whole trick (**virtualizing memory**); callbacks to the peach and the two `mem` programs.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); AS16 left, PHYS512 right, CPU with A and "load 0", arrow to 0KB, gears at (0, −0.6) and the translation arrow to 320KB.
**Layout:** after #4 the stage is cleared; callbacks at center: `Peach` (0.5) at (−1.6, 0.6) with two translucent copies,
two mini terminals (2.6 × 0.9, mono 18) at (2.0, 1.0) and (2.0, −0.2), each printing "0x200000".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "When the OS does this, we say it is virtualizing memory." | Term unveil: *virtualizing memory*. |
| 2 | "The program thinks it is loaded at a particular address, with a potentially huge space." | AS16 `Indicate`s. |
| 3 | "The reality is quite different." | PHYS512 `Indicate`s. |
| 4 | "This is the key to every modern computer system." | The whole stage (AS16, PHYS512, CPU, A, "load 0", arrows, gears) `FadeOut`. |
| 5 | "Same trick as the peach! One real thing, many pretend ones." | Student → excited. The peach `FadeIn`, then two translucent peach copies pop out of it (all out: #7). |
| 6 | "And the same as the two `mem` programs that both printed `0x200000`: same address, different bytes underneath." | Professor → proud. The two mini terminals `FadeIn` with "0x200000" each (out: #7). |
| 7 | "Remember that one?" | Peach, copies and terminals `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S13 stage | S13 | #4 | `FadeOut` |
| Peach + 2 copies | #5 | #7 | `FadeOut` |
| Mini terminals ×2 | #6 | #7 | `FadeOut` |

**Characters:** Student curious → excited; Professor explaining → proud.
**Bridge:** the load went to 320KB → "When the OS does this, we say…"
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.

### S15 — Goal one: transparency   (beats: B10) · ~0:55
**Purpose:** the program must not notice the virtualization.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.
**Layout:** goal rings (see Persistent assignments). Process A (scale 0.9) feet at (−2.6, −0.6); `glass_pane(width=0.25, height=2.2)` upright at (−1.2, 0.3);
PHYS512 scale 0.55 at (2.4, 0.4) (A, B, C slices initially empty).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So the OS now has a job: virtualize memory, and do it with style." | Three empty goal rings `Create` at the bottom (stay → hand-off). Professor → explaining. |
| 2 | "To keep it honest, it needs goals. We'll meet them again and again. The first is transparency." | Term note: *transparency* (on the word). Ring 1 gets an eye icon (`EyeIcon` 0.3, closed lids) and "transparency" under it (stay → hand-off). |
| 3 | "The virtualization should be invisible to the running program." | A, the glass pane and the small PHYS512 `FadeIn` (all out: S16 #1). |
| 4 | "The program shouldn't know that memory is virtualized. It should behave as if it has its own private physical memory." | The pane fades to opacity 0.15. |
| 5 | "Behind the scenes, the OS and the hardware do all the work of multiplexing memory among many jobs, and that implements the illusion." | PHYS512's A, B, C slices fill one by one. |
| 6 | "Invisible? I thought "transparent" meant you can see everything." | Student → confused. |
| 7 | "In everyday speech, yes. Here it's the opposite: the illusion must not be *visible* to the program. A transparent window; you don't see the glass." | The pane flashes once to full, then fades to 0.05. A → happy-looking (running). A green tick lands in ring 1 (stays → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Goal rings ×3 | #1 | stays → hand-off (out S18 #1) | — |
| Ring 1 icon + label + tick | #2, #7 | stays → hand-off (out S18 #1) | — |
| Docked term "transparency" | #2 | + 2 s | fades by itself |
| A, pane, small PHYS512 | #3 | stays → hand-off (out S16 #1) | — |

**Characters:** Professor proud → explaining; Student excited → confused.
**Bridge:** "Remember that one?" closes the callbacks; "So the OS now has a job…"
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); goal rings with ring 1 done; A (running) at (−2.6, −0.6), pane at opacity 0.05, small PHYS512 (A, B, C filled) at (2.4, 0.4).

### S16 — Goal two: efficiency   (beats: B11, first part) · ~0:40
**Purpose:** fast in time, small in space; hardware (TLB) will help.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); goal rings with ring 1 done; A (running) at (−2.6, −0.6), pane at opacity 0.05, small PHYS512 (A, B, C filled) at (2.4, 0.4).
**Layout:** `SpeedGauge` at (−2.4, 0.8); a small `Memory(cells=6, width=0.9, height=2.2, addresses=False)` at (2.4, 0.5) whose top cell
is a thin `KERNEL_COLOR` "bookkeeping" sliver; label "bookkeeping" (font 18) left of it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Goal two: efficiency." | A, pane and small PHYS512 `FadeOut`. Term note: *efficiency*. Ring 2 gets a mini gauge glyph and "efficiency" (stay → hand-off). Student → curious. |
| 2 | "Virtualization should be as fast as possible: not making programs run much slower." | Gauge `FadeIn` (out: #5) and fills to 90%. |
| 3 | "And as small as possible: not using too much memory for the structures that make virtualization work." | The small memory `FadeIn` with its sliver and label (out: #5); the sliver pulses. |
| 4 | "To be fast, the OS will lean on hardware, including something called a TLB. We'll get there." | `ep_tag("TLB → Ep. 19")` under the gauge (out: #5). |
| 5 | (pause 0.5 s) | Tick lands in ring 2 (stays → hand-off). Gauge, memory, label, tag `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| A, pane, small PHYS512 | S15 | #1 | `FadeOut` |
| Ring 2 icon + label + tick | #1, #5 | stays → hand-off (out S18 #1) | — |
| Docked term "efficiency" | #1 | + 2 s | fades by itself |
| Gauge | #2 | #5 | `FadeOut` |
| Small memory + sliver + label | #3 | #5 | `FadeOut` |
| `ep_tag` | #4 | #5 | `FadeOut` |

**Characters:** Student confused → curious; Professor explaining.
**Bridge:** "you don't see the glass" → "Goal two: efficiency."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); goal rings with rings 1–2 done.

### S17 — Goal three: protection, and isolation   (beats: B11, second part) · ~0:50
**Purpose:** protection; the principle of isolation.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); goal rings with rings 1–2 done.
**Layout:** three cocoons (rounded rects 1.4 × 1.9, process-color frames) at x = −2.4, 0, 2.4, y = 0.7, each holding its
process (scale 0.55). An OS block (`KERNEL_COLOR`, 6.2 × 0.4, "OS") at (0, −0.75).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Goal three is where we started: protection." | Ring 3 gets a mini `Padlock` and "protection" (stay → hand-off). |
| 2 | "The OS must protect processes from each other, and itself from them." | Cocoons with A, B, C and the OS block `FadeIn` (out: S18 #1). |
| 3 | "When a process does a load, a store, or an instruction fetch, it must not be able to touch anything outside its own address space." | B's arm (mint arrow) reaches toward A's cocoon and bounces off its wall, `FadeOut` in the same row; then toward the OS block, bounces, `FadeOut`. |
| 4 | "That gives us a principle we'll use all through the book: isolation." | Term note: *isolation*. The cocoon frames thicken and glow. |
| 5 | "If two things are properly isolated, one can fail without hurting the other." | A → zombie inside its cocoon; B and C stay ready (unchanged). |
| 6 | "Each process should run in its own little cocoon, safe from faulty or malicious neighbors." | The three cocoons pulse once. Tick lands in ring 3 (stays → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Ring 3 icon + label + tick | #1, #6 | stays → hand-off (out S18 #1) | — |
| Cocoons + A, B, C + OS block | #2 | stays → hand-off (out S18 #1) | — |
| Reach arrows | #3 | #3 | `FadeOut` |
| Docked term "isolation" | #4 | + 2 s | fades by itself |

**Characters:** Professor explaining; Student curious → neutral.
**Bridge:** "We'll get there" → "Goal three is where we started: protection."
**Ends with:** badge; crux strip; hosts in corner mode (Student neutral, Professor explaining); rings 1–3 done; cocoons (A zombie, B, C ready) and the OS block.

### S18 — Every address is virtual   (beats: B12) · ~1:05
**Purpose:** the three printed addresses sit in the code, heap and stack of the virtual address space.
**Starts with:** badge; crux strip; hosts in corner mode (Student neutral, Professor explaining); rings 1–3 done; cocoons (A zombie, B, C ready) and the OS block.
**Layout:** the S01 Terminal at scale 0.7, center (−2.6, 0.6). AS16 (no owner, original layout, scale 0.85) at (3.2, 0.0).
Three thin arrows from the end of each hex number to the matching region's left edge.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Back to the program from the start." | Rings, cocoons, processes, OS block and the crux strip `FadeOut`. The Terminal (with `./va` and the three lines, no cracks) `FadeIn` at (−2.6, 0.6) (out: S19 #1). |
| 2 | "Here are the three addresses it printed on a 64-bit Mac. Code: `0x1095afe50`. Heap: `0x1096008c0`. Stack: `0x7fff691aea64`." | Each line `Indicate`s on its number. |
| 3 | "Look at the order. Code comes first. Then the heap." | AS16 `FadeIn` at the right (out: S19 #1). Arrows from the code line to "code" and from the heap line to "heap" (out: S19 #1). |
| 4 | "And the stack is all the way at the other end of this big virtual space, just like our picture." | Arrow from the stack line to "stack" (out: S19 #1). |
| 5 | "And now you know the twist. All of them are virtual addresses." | A small "virtual" stamp lands on each terminal line, right end (out: S19 #1). |
| 6 | "If you can print it, it's virtual." | Professor → proud. |
| 7 | "Only the OS, with the hardware, knows where the bytes really are. So never forget: an address your program shows you is an illusion of how things are laid out in memory." | AS16 `Indicate`s. Pause 1 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Rings, cocoons, OS block, crux strip | S12–S17 | #1 | `FadeOut` |
| Terminal + lines | #1 | stays → hand-off (out S19 #1) | — |
| AS16 | #3 | stays → hand-off (out S19 #1) | — |
| Arrows ×3 | #3, #4 | stays → hand-off (out S19 #1) | — |
| "virtual" stamps ×3 | #5 | stays → hand-off (out S19 #1) | — |

**Characters:** Professor explaining → proud; Student neutral.
**Bridge:** "safe from faulty or malicious neighbors" closes the goals; "Back to the program from the start."
**Ends with:** badge; hosts in corner mode (Student neutral, Professor proud); Terminal (scale 0.7) at (−2.6, 0.6) with three stamped lines; AS16 at (3.2, 0.0); three arrows.

### S19 — Recap   (beats: B13) · ~0:35
**Purpose:** five takeaways.
**Starts with:** badge; hosts in corner mode (Student neutral, Professor proud); Terminal (scale 0.7) at (−2.6, 0.6) with three stamped lines; AS16 at (3.2, 0.0); three arrows.
**Layout:** header "Takeaways" (`VIRT`, 34) at (−3.2, 2.2). Lines left-aligned at x = −4.6, font 26, y = 1.4, 0.6, −0.2, −1.0, −1.8.
Icons at x = 3.8.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "What do we carry out of this episode?" | Terminal, stamps, arrows, AS16 `FadeOut`. Hosts → neutral. Header writes (stays → hand-off). |
| 2 | "One: early machines had one program in memory, and nothing to hide." | "1. Early: one program, nothing hidden" + mini OS/program column icon. |
| 3 | "Two: sharing memory made protection a problem." | "2. Sharing → protection problem" + `Padlock`. |
| 4 | "Three: the OS's answer is the address space, a private, easy picture of memory, with code, heap and stack." | "3. Address space: code, heap, stack" + mini AS16. |
| 5 | "Four: virtualizing memory means a virtual address is not a physical one." | "4. Virtual 0 → physical 320KB" + mini arrow glyph "0 → 320KB". |
| 6 | "Five: the goals are transparency, efficiency, and protection." | "5. Goals: transparent, efficient, protected" + three tiny rings. Hold 1.5 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S18 stage | S18 | #1 | `FadeOut` |
| Header, 5 lines, 5 icons | #1–#6 | stays → hand-off (out S20 #1) | — |

**Characters:** both neutral.
**Bridge:** "an illusion of how things are laid out in memory" → "What do we carry out of this episode?"
**Ends with:** badge; hosts in corner mode (both neutral); recap header, five lines and five icons.

### S20 — Teaser: malloc   (beats: B14) · ~0:25
**Purpose:** hook into 14: how does a program ask for memory?
**Starts with:** badge; hosts in corner mode (both neutral); recap header, five lines and five icons.
**Layout:** dialogue mode. AS16 (A-owned, scale 0.6, addresses hidden) at (0, 1.0). The Student's speech bubble "malloc(?)" (mono).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So my program thinks it has a big private memory. But how does it *ask* for more? Where does `malloc()` get it?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. AS16 `FadeIn` (out: #3); its heap grows a little (`grow_heap(0.25)`). Student's bubble "malloc(?)" (out: #3). |
| 2 | "That's the next question. How a program talks to this memory: `malloc()` and `free()`, and the mistakes that come with them." | Professor → happy. |
| 3 | "And after that, the real trick: how a virtual address becomes a physical one." | AS16, bubble, hosts and badge `FadeOut`. End card: `VIRT` dot + "Next: 14 · Interlude: Memory API" (stays → episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S19 | #1 | `FadeOut` |
| AS16 | #1 | #3 | `FadeOut` |
| Bubble "malloc(?)" | #1 | #3 | `FadeOut` |
| Hosts, badge | S01/S02 | #3 | `FadeOut` |
| End card | #3 | stays (episode end) | — |

**Characters:** Student curious; Professor happy.
**Bridge:** the recap's "the goals are…" → the Student's practical question.
**Ends with:** the end card alone. (14 opens with a cut.)

## New assets needed
- **`physical_512kb()`** and **`memory_copy_fly()`** in `ostep_lib/props/p13_addrspace.py` (owner 13): Figure 13.2's column
  (`Memory` regions OS / free / C / B / free / A / (free, 2), addresses 0KB … 512KB every 64KB incl. the bottom), OS slice
  `KERNEL_COLOR`, process slices in `PROCESS_COLORS[0..2]`, hatched free slices; `.slice_of(name)` (the slice rect),
  `.fill_slices()` / an "empty" build option for the S07 reveal; `memory_copy_fly(source, target_rect, run_time)` = a
  translucent copy that arcs and shrinks onto a slice (returns `(copy, animation)`).
- `address_space_16kb()` exists (built for 12).
- Local helpers (`Ostep/Manim/13-vm-intro/common.py`): stamp, crack, cocoon, goal rings, early column, mini terminals, price tag.
- Reused: Terminal, CodeWalker, Queue, CPU, Disk, `save_slot`, `punch_cards_icon`, `desktop_icon`, `SpeedGauge`, `glass_pane`, `Padlock`, `Peach`, `EyeIcon`, `GearPair`, `ep_tag`.

## Open questions
- **Crux wording:** the card shows the book's crux title as a question ("How do you virtualize memory?") with the full
  crux question (abridged) as the read-aloud subtitle, so the docked strip stays one short line.
- **S06 swap** shows only a part of the slow second swap (three blocks) before cutting away; fine?
- **AS16 is not to scale** (break mark on free).
- **Goal rings (S15–S17)** are the only element that persists over three scenes besides the chrome; they leave in S18.
- **Student "worried"** does not exist; S08 uses `confused`.
