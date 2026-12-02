# 15 — Mechanism: Address Translation · Scene breakdown
> Script: Ostep/Scripts/15-vm-mechanism.md · Scenes: 21 · Est. duration: ~16:00

## Visual overview
- **Core visual: the translation stage** (S08–S11, back in S19). Left, process A's 16KB address space
  (AS16 from 13, coral frame); center, the CPU with A on it and, next to it, the **MMU box** (bounds
  cell, base cell, a comparator "<" and an adder "+"); right, the 64KB physical memory of Figure 15.2
  (OS 0–16KB, free, A's slot 32–48KB, free). Every memory reference is an **address chip** (a pill)
  that leaves the CPU, passes the comparator, passes the adder, changes its number and color
  (coral virtual → blue physical) and lands in physical memory. The mechanism *moves*.
- **"LDE for memory."** Callbacks to 06: user/kernel modes, the OS token, the trap table, the
  `ProtocolChart` timelines (Figures 15.5 and 15.6 in S15–S17), the PCB card.
- **One world at a time.** Each scene clears what it built unless the next scene's first row uses it.
- **Key terms (Term unveil): *address translation* (S03), *dynamic relocation* (S09), *MMU* (S11),
  *internal fragmentation* (S19).** Term notes: *interposition* (S03), *transparency* (S06), *static
  relocation* (S07), *base register* (S08), *bounds register* (S10), *exception* (S10), *privileged
  instructions* (S12), *free list* (S13), *exception handler* (S15). (*Virtual address* was unveiled in 13: spoken only.)
- **Crux:** S02, read aloud, docks at y = 3.0, stays to S20 #1.

### Persistent assignments
| Thing | Look / place |
|---|---|
| Process A | coral (`PROCESS_COLORS[0]`); its slot in physical memory is coral. |
| Process B | mint; slot 16–32KB from S13 on. |
| Process C | gold (S11's tiny 4KB example, S18). |
| Section badge | `SectionBadge("15 · Address Translation", VIRT)` (−6.6, 3.6), S01 → S21 #4. |
| Hosts | dialogue mode in S01 and S21; corner mode S02–S20. |
| AS16 (A) | `address_space_16kb(owner_color=coral)` scale 0.75 at (−5.0, 0.45) (x −5.6…−4.4, y −1.2…2.1). |
| CPU | `CPU(size=0.9)` at (−1.8, 1.5), A (scale 0.4) standing on it. |
| MMU | `MMU()` box 2.9 × 1.5 centered (0.9, 0.95): bounds cell (0.1, 1.4), base cell (1.5, 1.4), comparator "<" (0.1, 0.6), adder "+" (1.5, 0.6); exit at its right edge (2.35, 0.6). |
| PHYS64 | `physical_64kb()` 1.3 × 3.4 at (4.7, 0.5): OS (`KERNEL_COLOR`), free, A (coral), free; addresses 0KB…64KB on its left. |
| Address chip | `AddressChip(text)`: coral pill = virtual, blue pill = physical. |
| Formula | "physical = virtual + base" (font 26; "virtual" coral, "base" `KERNEL_COLOR`, "physical" `MEM_COLOR`) at (0.9, −0.55). |

- Props used: AS16 (p13), new `MMU`, `AddressChip`, `TranslationStage`, `physical_64kb` (p15), CPU, Process,
  `KernelToken`, `UserKernelBoundary`, `PadlockStrip`, `RoboticArm`, `TrapTable`, `ProtocolChart`, `PCBCard`,
  `RegisterBank`, `AlarmClock`, `IllusionSplit`, `EyeIcon`, `stopwatch_icon`, `Padlock`, `hand_icon`, `bolt_glyph`,
  `hatch_rect`, CruxCard, TermHighlight, SectionBadge.

## Scenes

### S01 — Two programs, one address   (beats: B01) · ~0:40
**Purpose:** two processes use the same address 15KB; only one RAM: somebody is lying.
**Starts with:** empty (cut from 14's end card "Next: 15 · Address Translation").
**Layout:** dialogue mode. Two small AS16 columns (scale 0.45, no addresses) for A (coral) at (−4.9, 1.2) and B (mint) at
(−3.7, 1.2), each with a "15KB" mono tag left of its stack region. One plain physical column (`Memory(cells=6, 1.0 × 2.6)`) at (4.6, 1.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Last time you told me every address my program prints is a virtual one, and that every program thinks its memory starts at zero." | Badge `Write`s, hosts `FadeIn` in dialogue mode (stay → hand-off). Student → curious. |
| 2 | "Right. Program A keeps a variable at fifteen kilobytes. Program B keeps its own variable at fifteen kilobytes too." | Professor → explaining. A's column with its "15KB" tag `FadeIn`, then B's (out: #6). |
| 3 | "The same address. And neither one overwrites the other?" | Student → confused. Two dashed arrows (coral, mint) arc from both stack regions to the *same* cell of the physical column (out: #6); the cell flashes red. |
| 4 | "Neither. And there is only *one* RAM." | Professor → happy. The physical column (out: #6) `Indicate`s. |
| 5 | "So somebody is lying." | Student → surprised. A "?" pops between the arrows and the column (out: #6). |
| 6 | "Somebody is. The illusion is beautiful, and today we build it. And not slowly: it has to happen on *every* instruction fetch, every load, every store." | Columns, arrows, "?" `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge, hosts | #1 | stays → hand-off | — |
| A, B columns + tags | #2 | #6 | `FadeOut` |
| Arrows | #3 | #6 | `FadeOut` |
| Physical column | #2 | #6 | `FadeOut` |
| "?" | #5 | #6 | `FadeOut` |

**Characters:** Student curious → confused → surprised; Professor explaining → happy.
**Bridge:** 14 ended "Address translation"; the Student opens with "Last time you told me every address my program prints is a virtual one".
**Ends with:** badge; hosts in dialogue mode (Student surprised, Professor happy); empty center.

### S02 — The Crux   (beats: B02) · ~0:45
**Purpose:** the crux: efficient, controlled, flexible virtualization of memory, like LDE.
**Starts with:** badge; hosts in dialogue mode (Student surprised, Professor happy); empty center.
**Layout:** hosts glide to corner mode. Crux card (width 10) at (0, 0.4). Three goal icons at y = 0.3, x = −3, 0, 3 with
labels below (font 22): stopwatch "efficiency", `Padlock` "control", open hand "flexibility".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Which brings us to the crux: How can we efficiently and flexibly virtualize memory?" | Hosts glide to corner mode. The card writes (`say_crux`). |
| 2 | "How do we keep control over which memory locations an application can access, and do all of this efficiently?" | Subtitle fades in; the card docks to the strip (stays → hand-off). |
| 3 | "Three words in that question. **Efficiency:** programs run at full speed, which needs hardware help." | Stopwatch + label `FadeIn` (out: #6). |
| 4 | "**Control:** no program touches memory that isn't its own, and no program touches the OS." | Padlock + label (out: #6). |
| 5 | "And **flexibility:** programs use their address space however they like." | Hand + label (out: #6). |
| 6 | "That should sound familiar. Efficiency and control: that was the whole story of limited direct execution." | The first two icons glow and `ep_tag("LDE → Ep. 06")` appears under them (in-and-out); then all three icons, labels and the tag `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux card → strip | #1 | stays → hand-off (out S20 #1) | — |
| Goal icons + labels ×3 | #3–#5 | #6 | `FadeOut` |
| `ep_tag` | #6 | #6 | `FadeOut` with the icons |

**Characters:** Student surprised → curious; Professor happy → explaining.
**Bridge:** "today we build it… on every fetch, load, store" → "Which brings us to the crux".
**Ends with:** badge; crux strip "How can we efficiently and flexibly virtualize memory?"; hosts in corner mode (Student curious, Professor explaining); empty center.
**Implementation notes:** the book's crux is long; card question = "How can we efficiently and flexibly virtualize memory?", subtitle = the control/efficiency part, abridged (rows 1–2 read them; script change: B02 gains these spoken lines).

### S03 — LDE, again, for memory   (beats: B03) · ~1:05
**Purpose:** the program runs directly; the hardware interposes on every memory reference (**address translation**); the OS sets up and polices.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** CPU (size 0.9) with A at (−2.6, 0.9); a plain physical `Memory(cells=6, 1.2 × 3.0)` at (3.6, 0.5); a thin ring
("translator", r 0.35, `CPU_COLOR`) on the arrow path at (0.6, 0.9). An OS token (scale 0.6) at (0.6, −0.6) for the OS rows.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So what's the trick? Same as for the CPU?" | Student → curious. |
| 2 | "Same philosophy. Remember limited direct execution: let the program run directly on the hardware, and step in only at key moments." | Professor → explaining. CPU with A and the physical memory `FadeIn` (out: #7). |
| 3 | "For memory, the program just runs. Its instructions fetch, load and store *directly*, no OS in the way." | Three coral chips ("fetch", "load", "store") stream from the CPU straight into the memory (each `FadeOut` on arrival). |
| 4 | "But on each of those memory references the hardware quietly steps in. It takes the address the program used, and changes it into the address where the data really is. That is address translation." | The ring appears on the path (out: #7). Chips pass through it and turn from coral to blue as they cross (each `FadeOut` on arrival). Term unveil: *address translation* (on the last words). |
| 5 | "The hardware alone can't virtualize memory. It only provides the fast, low-level mechanism. The OS has to get involved at a few key moments: to set the hardware up, to keep track of which memory is free and which is used, and to step in when something goes wrong." | The OS token `FadeIn` under the ring (out: #7) and hops three times (one per job). |
| 6 | "There's a name for what the hardware does here: interposition. It sits in the middle of an interface, and adds a power the client never asked for. Notice that the program doesn't change at all. That's called transparency, and we'll get to it." | Professor → proud. Term note: *interposition*. The ring pulses. |
| 7 | "Same recipe as episode six: hardware does the fast part, the OS does the setup and the policing." | CPU, A, memory, ring, token `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| CPU + A, memory | #2 | #7 | `FadeOut` |
| Chips | #3, #4 | same row | `FadeOut` on arrival |
| Ring | #4 | #7 | `FadeOut` |
| OS token | #5 | #7 | `FadeOut` |
| Docked term "interposition" | #6 | + 2 s | fades by itself |

**Characters:** Student curious; Professor explaining → proud.
**Bridge:** "…efficiency and control: limited direct execution" → the Student: "Same as for the CPU?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); empty center.

### S04 — The tiny world   (beats: B04, first half) · ~0:35
**Purpose:** the three simplifying assumptions.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); empty center.
**Layout:** three rows at y = 1.2, 0.3, −0.6, each a closed `Padlock` (0.4) at x = −3.6 with a label (font 24) right of it:
"contiguous", "smaller than memory", "all the same size".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "To make this concrete we need a tiny program and a tiny world. First, the world." | Professor → explaining. |
| 2 | "We'll make three simplifying assumptions, and the book is honest about it: they're almost laughable. We'll relax them one by one in the next episodes." | Three padlocks `FadeIn` (stay; out #6). |
| 3 | "The address space is placed in physical memory **contiguously**." | Label 1 writes (out: #6). |
| 4 | "It is smaller than physical memory." | Label 2 (out: #6). |
| 5 | "And every address space is exactly the same size." | Label 3 (out: #6). |
| 6 | "Go ahead, laugh. It'll be the OS laughing at you later, when you try to understand TLBs. That's just how the OS rolls." | Professor → worried. Student → excited. Padlocks and labels `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Padlocks ×3 | #2 | #6 | `FadeOut` |
| Labels ×3 | #3–#5 | #6 | `FadeOut` |

**Characters:** Professor proud → explaining → worried; Student curious → excited.
**Bridge:** "Same recipe as episode six" → "To make this concrete we need a tiny program and a tiny world."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); empty center.
**Implementation notes:** the padlock look is 07's; three locks, stacked rows (not a strip).

### S05 — A tiny program: x = x + 3   (beats: B04, second half) · ~1:00
**Purpose:** Figure 15.1: three instructions at 128–135, x = 3000 at 15KB; five virtual memory references.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); empty center.
**Layout:** AS16 (A) at its stage place (−5.0, 0.45). Code panel (font 20) at (1.2, 1.3): `x = x + 3;` then (after #2) the
three lines `128: movl 0x0(%ebx), %eax` / `132: addl $0x03, %eax` / `135: movl %eax, 0x0(%ebx)`. Two tags right of the column
(font 18): "128–135: code" level with the code region, "15KB: x = 3000" level with the stack region. Reference list
(mono 18) at (1.2, −0.6): five rows appended one by one.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now the program. One line of C: `x = x + 3`, where `x` is `3000`." | AS16 `FadeIn` (stays → hand-off). Code panel with the C line `FadeIn` (out: #2, transformed). Tag "15KB: x = 3000" (stays → hand-off). |
| 2 | "The compiler turns it into three instructions: load `x` from memory into a register, add three, store it back." | The C line `Transform`s into the three assembly lines (stays; out #5). |
| 3 | "The instructions live at addresses 128, 132 and 135, in the code region near the top." | Tag "128–135: code" (stays → hand-off); the code region `Indicate`s. |
| 4 | "The variable lives at fifteen kilobytes, on the stack, near the bottom of a sixteen-kilobyte address space." | The stack region and its tag `Indicate`. |
| 5 | "Run it, and the process makes five memory references. Fetch the instruction at 128. Load from fifteen kilobytes. Fetch at 132. Fetch at 135. Store to fifteen kilobytes." | A highlight bar steps through the assembly (out: #6). Each reference adds a mono row to the list ("fetch 128", "load 15KB", "fetch 132", "fetch 135", "store 15KB") (out: #6) while the matching region of AS16 flashes. |
| 6 | "Every one of these is a virtual address, the address the program *thinks* it is using." | Code panel, bar and list `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| AS16 (A) | #1 | stays → hand-off | — |
| Tags ×2 | #1, #3 | stays → hand-off (out S06 #1) | — |
| Code panel (+ transform) | #1, #2 | #6 | `FadeOut` |
| Bar, reference list | #5 | #6 | `FadeOut` |

**Characters:** Student excited → curious; Professor worried → explaining.
**Bridge:** "how the OS rolls" → "Now the program."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); AS16 (A) at (−5.0, 0.45) with the two tags.
**Implementation notes:** Figure 15.1 and the book's assembly listing.

### S06 — Not at address zero   (beats: B05, first half) · ~0:40
**Purpose:** the OS puts A at 32KB; addresses must be relocated transparently.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); AS16 (A) at (−5.0, 0.45) with the two tags.
**Layout:** PHYS64 at its stage place (4.7, 0.5), A's slot empty at first. `EyeIcon` (0.4) beside A's column at (−3.8, 1.9) for "never notice".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Here's the problem. From the program's point of view, its address space starts at zero and goes up to sixteen kilobytes." | Tags `FadeOut`. AS16's "0KB" and "16KB" `Indicate`. |
| 2 | "But the OS wants to put the process somewhere else, and not necessarily at zero." | PHYS64 `FadeIn` with its OS slice filled and A's slot empty (stays → hand-off). |
| 3 | "In this physical memory of sixty-four kilobytes, the OS keeps the first sixteen for itself, and puts our process at thirty-two kilobytes." | The OS slice `Indicate`s; a translucent copy of AS16 flies onto the 32–48KB slot (`memory_copy_fly`) and becomes A's coral slot (the copy `FadeOut` as the slot fills). "32KB" `Indicate`s. |
| 4 | "So when the program asks for address 128…" | Student → confused. A coral chip "128" (out: #5) pops beside AS16's code region. |
| 5 | "…it has to actually reach 32,896. We need to relocate the process, and do it transparently: the program must never notice." | The chip flies to A's slot top and becomes a blue "32,896" chip, then `FadeOut`. Term note: *transparency* (on "transparently"). The eye (out: #5) opens next to A's column, looks the other way, closes and fades in the same row. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Tags ×2 | S05 | #1 | `FadeOut` |
| PHYS64 (A slot filled from #3) | #2 | stays → hand-off | — |
| Flying copy | #3 | #3 | `FadeOut` when the slot fills |
| Chip 128 → 32,896 | #4 | #5 | `FadeOut` |
| Eye | #5 | #5 | `FadeOut` |
| Docked term "transparency" | #5 | + 2 s | fades by itself |

**Characters:** Student curious → confused; Professor explaining.
**Bridge:** "the address the program thinks it is using" → "Here's the problem."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); AS16 (A) left; PHYS64 right with A's slot at 32–48KB.
**Implementation notes:** Figure 15.2.

### S07 — Static relocation: the software idea   (beats: B05, second half) · ~0:40
**Purpose:** the loader can rewrite addresses, but there's no protection and no moving.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); AS16 (A) left; PHYS64 right with A's slot at 32–48KB.
**Layout:** code panel (font 20) at (0.4, 1.2): `movl 0x0(%ebx), %eax`. `RoboticArm` (scale 0.5) at (−2.2, 1.3), left of the panel.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Easy. Before running, rewrite every address in the program. Add thirty-two thousand to each." | Student → curious. Code panel `FadeIn` (out: #6). |
| 2 | "Funny, that's exactly what early systems did. It's called static relocation. A piece of software, the loader, rewrites the addresses in the executable before it runs." | Professor → thinking. Term note: *static relocation*. The arm `FadeIn` (out: #6) and reaches the panel; `0x0` is replaced by `0x8000` (32K). |
| 3 | "Problem solved!" | Student → excited. |
| 4 | "Not quite. First, no protection. Nothing stops the program from computing a bad address, and touching another process or the OS." | Professor → worried. A red coral arrow from A's slot up to the OS slice (out: #6); the OS slice flashes red. |
| 5 | "Second, once placed, the address space is hard to move." | A's slot shakes but doesn't move; a small red `x_mark` on it (out: #6). |
| 6 | "We want hardware to do this at run time." | Panel, arm, red arrow and x `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Code panel | #1 | #6 | `FadeOut` |
| Robotic arm | #2 | #6 | `FadeOut` |
| Docked term "static relocation" | #2 | + 2 s | fades by itself |
| Red arrow | #4 | #6 | `FadeOut` |
| x mark | #5 | #6 | `FadeOut` |

**Characters:** Student confused → curious → excited; Professor explaining → thinking → worried.
**Bridge:** the Student answers "the program must never notice" with a naive fix: "Easy."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); AS16 (A) left; PHYS64 right with A's slot at 32–48KB.
**Implementation notes:** the book's aside on software-based relocation is told by rows 2–5; no card.

### S08 — The base register   (beats: B06) · ~0:50
**Purpose:** a base register per CPU; physical = virtual + base.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); AS16 (A) left; PHYS64 right with A's slot at 32–48KB.
**Layout:** the full translation stage minus the bounds parts: CPU with A, the MMU box with only the base cell and the adder
(bounds cell and comparator hidden until S10). Formula at (0.9, −0.55).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The idea comes from the first time-sharing machines of the late nineteen-fifties. The hardware gets two registers per CPU." | CPU with A and the MMU box (base cell empty, adder) `FadeIn` (stay → hand-off). |
| 2 | "The first is the base register." | Term note: *base register*. The base cell `Indicate`s. |
| 3 | "When the program is written and compiled, it assumes it lives at address zero." | AS16's "0KB" `Indicate`s. |
| 4 | "When it starts running, the OS decides where it really goes in physical memory, and sets the base register to that. Here: thirty-two kilobytes." | A red OS token (scale 0.5) hops onto the CPU (A steps aside onto the CPU's left edge) and writes "32 KB" into the base cell; the token leaves (`FadeOut`) and A steps back (token in-and-out in this row). |
| 5 | "From then on, every memory reference the process generates gets translated by the hardware. The rule is one line. Physical address equals virtual address plus base." | The formula writes word by word (stays → hand-off). |
| 6 | "That's all. An addition." | Professor → happy. The adder "+" pulses. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| CPU + A, MMU (base, adder) | #1 | stays → hand-off | — |
| Docked term "base register" | #2 | + 2 s | fades by itself |
| OS token | #4 | #4 | `FadeOut` |
| Base value "32 KB" | #4 | stays → hand-off | — |
| Formula | #5 | stays → hand-off (out S11 #1) | — |

**Characters:** Professor worried → explaining → happy; Student excited → curious.
**Bridge:** "We want hardware to do this at run time" → "The idea comes from the first time-sharing machines".
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); translation stage: AS16 (A), CPU with A, MMU (base "32 KB", adder; bounds parts hidden), PHYS64 with A's slot; formula.

### S09 — Translating one instruction at a time   (beats: B07) · ~1:00
**Purpose:** trace 128 → 32,896 and 15KB → 47KB; **dynamic relocation**.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); translation stage: AS16 (A), CPU with A, MMU (base "32 KB", adder; bounds parts hidden), PHYS64 with A's slot; formula.
**Layout:** unchanged. Chips follow the stage path CPU → adder → exit → PHYS64.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's trace it. The program counter is 128. The hardware needs the instruction, so it first adds the base: 128 plus 32,768 is 32,896. The memory fetches from there." | A coral chip "128" leaves the CPU, enters the adder, exits as a blue "32,896" and lands at the top of A's slot; then `FadeOut`. |
| 2 | "The instruction executes: load from virtual address fifteen kilobytes. Again the hardware adds the base. Fifteen kilobytes plus thirty-two kilobytes is forty-seven kilobytes. That's where the 3000 really sits." | Chip "15 KB" → "47 KB" lands near the bottom of A's slot; a "3000" chip flies back from there to the CPU; all `FadeOut` in this row. |
| 3 | "And the program has no idea any of this happened." | Student → curious. |
| 4 | "None. It wrote 128 and 15K, and it saw its own data. That's the illusion. Because we translate at run time, the technique is called dynamic relocation." | Professor → proud. Term unveil: *dynamic relocation* (on the term). |
| 5 | "And because we can change the base later, even after the process has started, we can move address spaces around." | The base cell `Indicate`s; A's slot `Indicate`s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Chips (128, 15 KB, 3000) | #1, #2 | same row | `FadeOut` |

**Characters:** Student curious; Professor happy → proud.
**Bridge:** "That's all. An addition." → "Let's trace it."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); translation stage as at the start; formula.

### S10 — The bounds register   (beats: B08, first half) · ~0:45
**Purpose:** the bounds check; out-of-range addresses raise an **exception**.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); translation stage as at the start; formula.
**Layout:** the MMU's bounds cell and comparator appear. Red bolt glyph for the exception.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The book said "base *and* bounds". Where are the bounds?" | Student → curious. |
| 2 | "The second register is the bounds register, sometimes called the limit. It's there for protection." | Term note: *bounds register*. The bounds cell and the comparator `FadeIn` in the MMU (stay → hand-off); bounds cell "16 KB". |
| 3 | "Before translating, the hardware checks: is this virtual address inside the address space?" | A chip "15 KB" passes the comparator (green flash), then the adder, lands; `FadeOut`. |
| 4 | "If the virtual address is greater than or equal to the bounds, or negative, the CPU raises an exception, and the process is probably terminated." | Term note: *exception*. A chip "17 KB" bounces off the comparator (red flash); a red bolt jumps from the MMU to the side; both `FadeOut` in this row. A → blocked. |
| 5 | "In our example the bounds is sixteen kilobytes." | A → running. The bounds cell `Indicate`s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Bounds cell, comparator | #2 | stays → hand-off | — |
| Chips, bolt | #3, #4 | same row | `FadeOut` |
| Docked terms (bounds register, exception) | #2, #4 | + 2 s | fade by themselves |

**Characters:** Student curious; Professor proud → explaining.
**Bridge:** "we can move address spaces around" → the Student: "Where are the bounds?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); full translation stage (MMU with bounds "16 KB" and base "32 KB"), A running; formula.

### S11 — The memory management unit   (beats: B08, second half) · ~0:55
**Purpose:** the book's 4KB example as a table; naming the **MMU**.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); full translation stage (MMU with bounds "16 KB" and base "32 KB"), A running; formula.
**Layout:** formula leaves; a small table (two columns "virtual", "physical", mono 20) at (0.9, −0.9) replaces it; its rows: 0 → 16 KB, 1 KB → 17 KB, 3000 → 19,384, 4400 → fault.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's try different numbers, the book's example: a tiny process with a four-kilobyte address space, loaded at sixteen kilobytes." | Formula `FadeOut`. The base cell becomes "16 KB", the bounds cell "4 KB"; A on the CPU becomes gold C (cross-fade). Table header writes (out: #6). |
| 2 | "Virtual address zero becomes sixteen kilobytes. One kilobyte becomes seventeen. Three thousand becomes 19,384." | Three rows write, each as a gold chip passes the comparator and adder and turns blue (chips `FadeOut` in this row). |
| 3 | "And 4,400? That's past the end of the address space. Fault." | Row 4 "4400 → fault" in red; the chip bounces with a red flash (in-and-out). |
| 4 | "Simplification: bounds can also hold the *end* address instead of the size; the check is then done after adding. Equivalent. We'll assume the size." | Professor → explaining. |
| 5 | "So where does all this circuitry live?" | Student → curious. |
| 6 | "In the CPU. One pair of registers per CPU. The part of the processor that helps with translation is called the memory management unit, the MMU. For now it's two registers, an adder and a comparator. It will grow as we get more sophisticated." | Table `FadeOut`. Term unveil: *MMU*. The MMU box's "MMU" label writes in its top-left corner (stays → hand-off); the registers, adder and comparator pulse in turn. C cross-fades back to A, base back to "32 KB", bounds back to "16 KB". |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Formula | S08 | #1 | `FadeOut` |
| Table (header + 4 rows) | #1–#3 | #6 | `FadeOut` |
| Chips | #2, #3 | same row | `FadeOut` |
| "MMU" label | #6 | stays → hand-off | — |

**Characters:** Student curious; Professor explaining.
**Bridge:** "In our example the bounds is sixteen kilobytes" → "Let's try different numbers".
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); full translation stage with the MMU labeled, base "32 KB", bounds "16 KB", A running.

### S12 — What the hardware must provide   (beats: B09) · ~1:15
**Purpose:** the six hardware requirements (Figure 15.3), why changing base/bounds is privileged.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); full translation stage with the MMU labeled, base "32 KB", bounds "16 KB", A running.
**Layout:** AS16 and PHYS64 leave; CPU and MMU slide right (CPU to (1.4, 1.5), MMU to (4.1, 0.95)). A checklist at the left:
six rows at x = −4.6 (icon) and −4.2 (label, font 22), y = 1.9, 1.3, 0.7, 0.1, −0.5, −1.1. A `TrapTable(("syscall", "timer", "illegal op"))` (small, width 3.0) at (2.6, −0.8).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's collect what we need from the hardware. It's the same list as limited direct execution, extended." | AS16 and PHYS64 `FadeOut`; CPU + MMU slide right. |
| 2 | "One: two CPU modes, user and kernel, exactly as in episode six." | Row 1: mini gauge icon + "user / kernel modes" (out: #7). |
| 3 | "Two: the base and bounds registers, as part of the MMU." | Row 2: register-pair icon + "base & bounds registers" (out: #7). The MMU's registers flash. |
| 4 | "Three: circuitry to translate and check bounds, which is quite simple." | Row 3: "+ <" glyph + "translate & check" (out: #7). |
| 5 | "Four: privileged instructions to update base and bounds. Only in kernel mode. Five: privileged instructions to register exception handlers. And six: the ability to raise exceptions." | Term note: *privileged instructions*. Rows 4 (padlock + "change base/bounds"), 5 (table row + "register handlers"), 6 (bolt + "raise exceptions") (out: #7). |
| 6 | "Why must changing the base be privileged?" | Student → excited. |
| 7 | "Imagine a user process that could set the base register while running. Set it to zero, and the whole machine is yours. Wreak havoc. Now quickly flush that thought from your mind." | Checklist `FadeOut`. Professor → worried. A's arm (coral arrow) reaches for the base cell; a closed `Padlock` (out: S13 #1) clicks onto the registers and the arrow bounces back (`FadeOut` in this row). |
| 8 | "So if user code tries to change base or bounds, it's the same story as in episode six: the CPU raises an exception, and the OS's handler for "tried to execute a privileged operation" runs. Same for an out-of-bounds access." | The trap table `FadeIn` (out: S13 #1); a red bolt from the MMU to its "illegal op" row, which lights (bolt in-and-out). |
| 9 | "And the hardware needs a way to be *told* where those handlers are. Remember the trap table? A few more privileged instructions fill it." | Two new rows "bad address" and "illegal instr." appear in the trap table (row "illegal op" becomes "illegal instr."; final rows: syscall, timer, bad address, illegal instr.). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| AS16, PHYS64 | S05/S06 | #1 | `FadeOut` |
| CPU + A, MMU | S08 | stays → hand-off (out S13 #1) | — |
| Checklist rows ×6 | #2–#5 | #7 | `FadeOut` |
| Docked term | #5 | + 2 s | fades by itself |
| Reach arrow | #7 | #7 | `FadeOut` |
| Padlock on registers | #7 | stays → hand-off (out S13 #1) | — |
| Trap table | #8, #9 | stays → hand-off (out S13 #1) | — |
| Bolt | #8 | #8 | `FadeOut` |

**Characters:** Student curious → excited; Professor explaining → worried.
**Bridge:** "It will grow as we get more sophisticated" → "Let's collect what we need from the hardware."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); CPU with A at (1.4, 1.5); MMU at (4.1, 0.95) with a padlock on its registers; trap table (syscall, timer, bad address, illegal instr.) at (2.6, −0.8).
**Implementation notes:** Figure 15.3 as icons + short names (the notes column is spoken).

### S13 — OS jobs 1 and 2: create and terminate   (beats: B10, first part) · ~0:50
**Purpose:** the free list; allocating and reclaiming a slot.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); CPU with A at (1.4, 1.5); MMU at (4.1, 0.95) with a padlock on its registers; trap table (syscall, timer, bad address, illegal instr.) at (2.6, −0.8).
**Layout:** PHYS64 back at (4.7, 0.5) (OS, free, A, free). A free-list card (`PCBCard` style, header "FREE LIST", `DIM` frame,
fields "16–32 KB", "48–64 KB") at (0.6, 0.8). Process B (mint, scale 0.6) enters at (−2.6, 0.2).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Hardware gives us new features, and the OS gets new jobs. There are exactly four moments where it must act." | CPU, A, MMU, padlock and trap table `FadeOut`. PHYS64 `FadeIn` (stays → hand-off). |
| 2 | "First, when a process is created. The OS has to find room for its address space." | B `FadeIn` at (−2.6, 0.2) (out: #4). |
| 3 | "By our assumptions each address space is the same size and smaller than physical memory, so the OS sees physical memory as an array of slots, and tracks which are free in a data structure: the free list. Here, the free list has two entries, 16 to 32 kilobytes and 48 to 64 kilobytes." | Term note: *free list*. The card `FadeIn` (stays → hand-off); each entry `Indicate`s while its free slot in PHYS64 flashes. |
| 4 | "Second, when a process terminates, gracefully or because it was killed." | Entry "16–32 KB" moves out of the card onto B; B hops into the 16–32KB slot, which fills mint; the entry `FadeOut`. Then B → done and `FadeOut`; the slot clears. |
| 5 | "The OS takes its memory back and puts it on the free list, and cleans up related data structures." | The entry "16–32 KB" flies back into the card. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S12 pieces (CPU, A, MMU, padlock, trap table) | S12 | #1 | `FadeOut` |
| PHYS64 | #1 | stays → hand-off | — |
| Process B | #2 | #4 | `FadeOut` (done) |
| Free-list card (+ entries) | #3 | stays → hand-off | entry leaves #4, returns #5 |
| Docked term "free list" | #3 | + 2 s | fades by itself |

**Characters:** Professor worried → explaining; Student excited → curious.
**Bridge:** "A few more privileged instructions fill it" → "Hardware gives us new features, and the OS gets new jobs."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); PHYS64 (OS, free, A, free) at (4.7, 0.5); free-list card with both entries at (0.6, 0.8).

### S14 — OS job 3: the context switch, and moving   (beats: B10, second part) · ~0:55
**Purpose:** base and bounds live in the PCB across switches; the OS can move an address space.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); PHYS64 (OS, free, A, free) at (4.7, 0.5); free-list card with both entries at (0.6, 0.8).
**Layout:** card leaves. CPU (size 0.8) at (−1.0, 1.4) with a small register pair under it ("base", "bounds" cells, `RegisterBank`
2 cells) at (−1.0, 0.3). Two PCB cards (coral A, mint B; fields base / bounds; width 2.0) stacked at (−4.2, 0.9) and (−4.2, −0.5). B's slot at 16–32KB.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Third, at a context switch. There is only one pair of base and bounds registers per CPU, and each process has different values." | Free-list card `FadeOut`. CPU with A, the register pair ("32 KB", "16 KB"), both PCB cards (A: 32 KB / 16 KB; B: 16 KB / 16 KB) `FadeIn`; B's slot fills mint (all stay; out #7 except PHYS64). |
| 2 | "So when the OS stops a process, it saves the base and bounds into the process structure, the PCB. When it resumes one, it restores them." | The two register values fly into A's PCB fields; A leaves the CPU (`FadeOut`); B's values fly from B's card into the registers; B `FadeIn` on the CPU. |
| 3 | "So that's what lives in the PCB." | Student → curious. A's card `Indicate`s. |
| 4 | "Plus the registers you met in episode six. And because the OS controls the base, it can even move an address space." | Professor → happy. |
| 5 | "Deschedule the process. Copy the memory to the new place." | A's slot copy slides from 32–48KB to 48–64KB (the old slot clears). |
| 6 | "Update the saved base." | A's PCB base field ticks "32 KB" → "48 KB". |
| 7 | "Resume, and the process wakes up, oblivious to its new neighborhood." | B leaves the CPU, A returns; registers show "48 KB" / "16 KB". Then the CPU, A, registers and PCB cards `FadeOut`; B's slot clears (B not running in the next scenes). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Free-list card | S13 | #1 | `FadeOut` |
| CPU, register pair, PCB cards, A/B on CPU | #1, #2 | #7 | `FadeOut` |
| B's slot fill | #1 | #7 | cleared |
| A's slot (moved to 48–64KB) | #5 | stays → hand-off (out S15 #1) | — |

**Characters:** Student curious; Professor explaining → happy.
**Bridge:** "cleans up related data structures" → "Third, at a context switch."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); PHYS64 with A's slot at 48–64KB (16–48KB free).

### S15 — Booting the machine   (beats: B11) · ~0:50
**Purpose:** Figure 15.5: at boot the OS installs the handlers (incl. illegal memory access), starts the timer, initializes the free list.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); PHYS64 with A's slot at 48–64KB (16–48KB free).
**Layout:** `ProtocolChart(["OS @ boot (kernel mode)", "Hardware"], col_x=(−2.6, 2.4), top=2.3, bottom=−1.3, col_width=4.6, font 20)`;
a `DIM` note "(no program yet)" under the headers' right end. `AlarmClock` (0.3) appears next to the timer row.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The fourth moment is exceptions, and for that we go back to boot. The book shows boot and run as two timelines. First, the boot." | PHYS64 `FadeOut`. The chart draws (stays → hand-off; rows cleared in S16 #1). Note "(no program yet)" (out: S16 #1). |
| 2 | "The machine starts in kernel mode. The OS initializes the trap table." | OS row: "initialize trap table". |
| 3 | "The hardware remembers the addresses of the handlers: system call, timer, illegal memory access, and illegal instruction." | Term note: *exception handler*. Hardware rows: "remember handlers:" then "syscall, timer," "illegal mem-access," "illegal instruction" (the last two in `KERNEL_COLOR`). |
| 4 | "The OS starts the interrupt timer." | OS row "start interrupt timer"; hardware row "start timer; interrupt after X ms"; the alarm clock `FadeIn` beside it and starts ticking (out: S16 #1). |
| 5 | "It initializes the process table and the free list." | OS row "initialize process table, free list". |
| 6 | "So the trap table now has two new rows." | Student → curious. The two red hardware rows `Indicate`. |
| 7 | "Right. The OS decides, in advance, what to do when a process misbehaves. And what it will do is usually not nice. It will most likely terminate the process. The OS is highly protective of the machine it is running." | Professor → explaining. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| PHYS64 | S06 | #1 | `FadeOut` |
| Chart frame (headers, rule, dividers) | #1 | stays → hand-off | — |
| Boot rows | #2–#5 | stays → hand-off (out S16 #1) | — |
| Note "(no program yet)" | #1 | stays → hand-off (out S16 #1) | — |
| Alarm clock | #4 | stays → hand-off (out S16 #1) | — |
| Docked term | #3 | + 2 s | fades by itself |

**Characters:** Student curious; Professor happy → explaining.
**Bridge:** "oblivious to its new neighborhood" → "The fourth moment is exceptions…"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); boot chart (two columns) with its rows, note and alarm clock.

### S16 — Running A   (beats: B12, first part) · ~0:55
**Purpose:** Figure 15.6, first half: start A, A runs with translation, no OS involved.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); boot chart (two columns) with its rows, note and alarm clock.
**Layout:** the chart becomes three columns `["OS @ run (kernel mode)", "Hardware", "Program (user mode)"]` at x = −4.0, 0, 4.0
(col_width 3.9, font 18, bottom −1.3). A register readout `RegisterBank(["base", "bounds"])` (small) at (0, −2.3), between the hosts.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now the run, Figure 15.6. To start process A, the OS allocates an entry in the process table, allocates memory for the process, sets the base and bounds registers, and executes a return-from-trap into A." | Boot rows, note, clock and the 2-column frame `FadeOut`; the 3-column chart draws (stays → hand-off). Register readout `FadeIn` (stays → hand-off). OS rows write: "allocate process-table entry", "allocate memory", "set base/bounds", "return-from-trap (into A)"; on "sets the base and bounds" the readout shows "32 KB" / "16 KB". |
| 2 | "The hardware restores A's registers, moves to user mode, and jumps to A's first instruction." | Hardware rows: "restore registers of A", "move to user mode", "jump to A's (initial) PC". |
| 3 | "A runs. To fetch each instruction, the hardware translates the virtual address and fetches. For an explicit load or store, it checks that the address is legal, translates, and performs it. The OS isn't involved at all." | Program row "Process A runs"; hardware rows "translate virtual address, perform fetch", "if explicit load/store: check, translate, perform". The OS column dims to 0.4. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Boot chart (rows, note, clock, frame) | S15 | #1 | `FadeOut` |
| Run chart (frame + rows) | #1–#3 | stays → hand-off | — |
| Register readout | #1 | stays → hand-off | — |

**Characters:** Student curious; Professor explaining.
**Bridge:** "highly protective of the machine it is running" → "Now the run."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 3-column run chart with A's rows (OS column dimmed); readout base "32 KB", bounds "16 KB".

### S17 — The switch, the bad load, and the kill   (beats: B12, second part) · ~1:05
**Purpose:** timer → switch (save/restore base and bounds) → B's out-of-bounds load → kill.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 3-column run chart with A's rows (OS column dimmed); readout base "32 KB", bounds "16 KB".
**Layout:** the chart keeps scrolling (older rows dim). The readout changes at the switch.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "At some point the timer fires. The hardware moves to kernel mode and jumps to the timer handler." | OS column back to full opacity. Hardware rows "timer interrupt", "move to kernel mode", "jump to handler". |
| 2 | "The OS decides to run B. It calls `switch()`: save A's registers into A's process structure, *including its base and bounds*; restore B's, including B's. Return-from-trap into B." | OS rows "handle the trap", "call switch(): save regs(A) incl. base/bounds, restore regs(B)", "return-from-trap (into B)". The readout flips to "16 KB" / "16 KB" (B's values). |
| 3 | "The hardware restores B's registers, moves to user mode, and B runs." | Hardware rows "restore registers of B", "move to user mode"; program row "Process B runs". |
| 4 | "And B executes a bad load: an address outside its bounds. The hardware says no: it moves to kernel mode and jumps to the trap handler." | Program row "execute bad load" (red); hardware rows "load is out of bounds; move to kernel mode, jump to trap handler" (red). The readout's bounds cell flashes red. |
| 5 | "The OS decides to kill B, deallocates its memory, and frees its entry in the process table." | OS row "handle the trap: kill B, deallocate memory, free process-table entry" (red). |
| 6 | "It's the same dance as episode six, with memory attached!" | Student → excited. |
| 7 | "Exactly. In most cases the OS just sets up the hardware and lets the process run directly. Only when a process misbehaves does the OS have to get involved." | Professor → proud. The chart's OS column `Indicate`s once, then the whole chart and the readout `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Run chart (frame + all rows) | S16 | #7 | `FadeOut` |
| Register readout | S16 | #7 | `FadeOut` |

**Characters:** Student curious → excited; Professor explaining → proud.
**Bridge:** "The OS isn't involved at all" → "At some point the timer fires."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.
**Implementation notes:** row texts follow Figure 15.6, shortened; `ProtocolChart` scrolls and dims older rows by itself.

### S18 — The big picture   (beats: B13) · ~0:35
**Purpose:** every process sees 0–16KB; they sit in different slots; the MMU blocks the scribbler.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.
**Layout:** `IllusionSplit(at=0)` (titles at y = 2.25). Left: three AS16 columns (scale 0.42, addresses "0" and "16KB" only) for A, B, C
at x = −4.6, −3.2, −1.8, y = 0.4. Right: a PHYS64 column holding the OS and three 16KB slots:
OS 0–16, B 16–32, C 32–48, A 48–64, at (3.6, 0.4), scale 0.9. A small MMU glyph (comparator circle "<") at (0, 0.4) on the divider.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Step back. This is address translation: the hardware adds a base and compares to a bound on every reference, quickly." | The split draws; the MMU glyph `FadeIn` on the divider (all out: #4). |
| 2 | "The result is the illusion we promised: each process has a private address space starting at zero, while many of them really sit in one memory, at different places. All of it transparent to the process." | Left columns `FadeIn`; right column with its three colored slots `FadeIn`; three thin arrows (one per color) run from each left column through the glyph to its slot (all out: #4). |
| 3 | "And it gives us protection. Remember the process that scribbled over everything in episode six? Now it can't." | A red-eyed scribbler arrow (from B's column) heads for the OS slot and bounces off the glyph, which flashes red (arrow in-and-out). |
| 4 | "If processes could overwrite memory freely, they could overwrite the trap table and take over the system. Without protection, the OS wouldn't be in control." | The OS slot pulses. Then the whole split `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Split, glyph | #1 | #4 | `FadeOut` |
| Left columns ×3, right column, arrows | #2 | #4 | `FadeOut` |
| Scribbler arrow | #3 | #3 | `FadeOut` |

**Characters:** Student excited → neutral; Professor proud → explaining.
**Bridge:** "Only when a process misbehaves does the OS have to get involved" → "Step back."
**Ends with:** badge; crux strip; hosts in corner mode (Student neutral, Professor explaining); empty center.

### S19 — The price: wasted space   (beats: B14) · ~0:45
**Purpose:** **internal fragmentation**: the unused middle of A's slot.
**Starts with:** badge; crux strip; hosts in corner mode (Student neutral, Professor explaining); empty center.
**Layout:** PHYS64 at (−3.0, 0.4) (OS, free, A at 32–48, free). A zoom of A's slot at (2.0, 0.5): an AS16-like block 1.8 × 3.6
(code + heap at the top, stack at the bottom, the middle hatched) with a dashed zoom wedge from the slot. A brace on the zoom's right
over the hatched middle with "allocated, unused" (font 18) to its right.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Of course, there's a catch. Look at the slot of process A, thirty-two to forty-eight kilobytes." | PHYS64 `FadeIn` (out: #6); A's slot `Indicate`s. |
| 2 | "The code and heap are at the top. The stack is at the bottom." | The zoom wedge and the zoom (AS16, A-owned, scale 0.8) grow out of the slot (out: #6). |
| 3 | "In between: free space the process isn't using, but that nobody else can use either. It's inside the slot we allocated." | The hatched middle pulses; brace + "allocated, unused" (out: #6). |
| 4 | "This waste is called internal fragmentation: space *inside* an allocated unit that goes unused." | Term unveil: *internal fragmentation*. |
| 5 | "Physical memory may have room for more processes, but we only offer fixed-size slots." | A small gold C (scale 0.5) tries to hop into the hatched middle and bounces off (C in-and-out). |
| 6 | "So most of the slot is air?" | Student → sad. |
| 7 | "Most of it. We need something more flexible." | Professor → thinking. PHYS64, wedge, zoom, brace and label `FadeOut`. |


**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| PHYS64 | #1 | #7 | `FadeOut` |
| Zoom wedge, zoom | #2 | #7 | `FadeOut` |
| Brace + label | #3 | #7 | `FadeOut` |
| Process C | #5 | #5 | `FadeOut` after the bounce |

**Characters:** Student neutral → sad; Professor explaining → thinking.
**Bridge:** "the OS wouldn't be in control" → "Of course, there's a catch."
**Ends with:** badge; crux strip; hosts in corner mode (Student sad, Professor thinking); empty center.

### S20 — Recap   (beats: B15) · ~0:35
**Purpose:** five takeaways.
**Starts with:** badge; crux strip; hosts in corner mode (Student sad, Professor thinking); empty center.
**Layout:** header "Recap" (`VIRT`, 34) at (−3.6, 2.2). Lines left-aligned at x = −5.0 (font 24), y = 1.4, 0.6, −0.2, −1.0, −1.8.
Icons at x = 4.0.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, today:" | Crux strip `FadeOut`. Hosts → neutral. Header writes (stays → hand-off). |
| 2 | "Address translation: the hardware turns each virtual address into a physical one, on every reference." | "1. Address translation, on every reference" + chip icon. |
| 3 | "Base and bounds: add the base, check the bound. Fast, simple, transparent." | "2. Base and bounds: add, check" + "+ <" glyph. |
| 4 | "The hardware needs modes, registers, privileged instructions and exceptions; the OS needs a free list, a save and restore at context switch, and exception handlers set at boot." | "3. Hardware support + OS jobs" + mini MMU box. |
| 5 | "Protection: a process can only touch its own address space." | "4. Protection: only its own space" + `Padlock`. |
| 6 | "The cost is internal fragmentation." | "5. Cost: internal fragmentation" + hatched slot. Hold 1.5 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux strip | S02 | #1 | `FadeOut` |
| Header, 5 lines, 5 icons | #1–#6 | stays → hand-off (out S21 #1) | — |

**Characters:** both neutral.
**Bridge:** "We need something more flexible" → "So, today:" sums up first.
**Ends with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.

### S21 — Teaser: slice it up   (beats: B16) · ~0:25
**Purpose:** hook into 16: one base/bounds pair per segment.
**Starts with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.
**Layout:** dialogue mode. AS16 (A, scale 0.6, no addresses) at (−0.9, 1.0); a slim physical column (1.0 × 2.8) at (1.0, 1.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The stack and the heap are tiny. Why give them a whole sixteen-kilobyte slot?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. AS16 `FadeIn` (out: #4). |
| 2 | "What if we didn't? What if the code, the heap and the stack each got their own base and bounds?" | Professor → happy. The physical column `FadeIn` (out: #4). Code, heap and stack slide out of AS16 as three pieces and land at three different heights of the physical column, each with a tiny "base/bounds" tag (all out: #4). |
| 3 | "Three pairs of registers, three little slots!" | Student → excited. |
| 4 | "That's the next episode: segmentation." | Professor → proud. Everything (pieces, tags, columns, hosts, badge) `FadeOut`. End card: `VIRT` dot + "Next: 16 · Segmentation" (stays, episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S20 | #1 | `FadeOut` |
| AS16 (emptied as pieces leave) | #1 | #4 | `FadeOut` |
| Physical column | #2 | #4 | `FadeOut` |
| Pieces ×3 + tags | #2 | #4 | `FadeOut` |
| Hosts, badge | S01 | #4 | `FadeOut` |
| End card | #4 | stays (episode end) | — |

**Characters:** Student curious → excited; Professor happy → proud.
**Bridge:** the recap's "the cost is internal fragmentation" → the Student: "The stack and the heap are tiny."
**Ends with:** end card alone ("Next: 16 · Segmentation").

## New assets needed
- **`ostep_lib/props/p15_mmu.py`** (shared, owner 15; reused by 16+):
  - `MMU(width=2.9, height=1.5, base=None, bounds=None, show_bounds=True)`: the box, a bounds cell and a base cell (`RegisterBank`-like
    cells with a name and a value), a comparator circle "<", an adder circle "+", wires. `.set_base(text)`, `.set_bounds(text)` (animations),
    `.show_bounds_parts()` (animation revealing the bounds cell and comparator), `.label_on()` (writes "MMU"), `.path_points(start, end)`,
    `.translate(chip, start, end, new_text, ok=True)` → animation moving an `AddressChip` from `start` through the comparator and the
    adder to `end`, retexting it (blue) after the adder; `ok=False` bounces it off the comparator with a red flash.
  - `AddressChip(text, kind="virtual"|"physical", color=None)`: small pill; `.retext(text, kind)` animation.
  - `physical_64kb(slots=("OS", None, "A", None), ...)`: Figure 15.2's 64KB column (16KB slots, addresses 0KB…64KB),
    `.slot(i)`, `.fill_slot(i, name)`, `.clear_slot(i)`.
  - `TranslationStage()`: builds AS16 (A), CPU + A, MMU, PHYS64 and the formula at the stage positions (S08–S11).
- Reused: AS16 / `memory_copy_fly` (p13), `ProtocolChart`, `TrapTable`, `KernelToken` (p06), `PCBCard`, `RegisterBank`, `RoboticArm` (p04),
  `Padlock` (p07), `EyeIcon` (p10), `AlarmClock`, `IllusionSplit`, `hatch_rect`, `ep_tag`.

## Open questions
- **Examples:** the stage uses A at 32KB (Figure 15.2); S11 switches to the book's tiny 4KB process at 16KB (shown as gold C on the CPU), then back to A.
- **Figures 15.5/15.6** are full-width `ProtocolChart`s with a small base/bounds readout instead of a stage thumbnail, so nothing crowds the chart.
- **S18's right column** holds B, C, A in three 16KB slots (the 64KB machine has room for exactly three).
- **Length ~16:00** is above the regular range; candidates to trim: S14's "move an address space" half, S07, S11's table.
