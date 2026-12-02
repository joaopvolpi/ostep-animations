# 16 — Segmentation · Scene breakdown
> Script: Ostep/Scripts/16-vm-segmentation.md · Scenes: 17 · Est. duration: ~13:30

## Visual overview
- **Core visual: the segmentation stage** (S03–S10). Left, process A's address space drawn as a
  **segmented column** (`SegAddressSpace`, p16): code 0–2KB, free 2–4KB, heap 4–7KB, free 7–14KB (break mark),
  stack 14–16KB, coral frame (Figure 16.1). Top-middle, the CPU with A and the episode-15 **MMU** box. Bottom-middle,
  the new **segment register table** (`SegmentTable`, p16; Figures 16.3 → 16.4 → 16.5, gaining columns as the
  episode goes). Right, the 64KB physical memory of Figure 16.2 (`SegPhys64`, p16): OS 0–16KB, free, stack 26–28KB,
  free, code 32–34KB, heap 34–37KB, free.
- **The mechanism moves.** Segments physically fly from the virtual column to their places in physical memory (S03);
  the free part dissolves instead of flying. Every reference is an `AddressChip` (coral = virtual, blue = physical) that
  goes through the MMU, whose base/bounds cells are filled *from the lit table row*. The offset arithmetic is written on a
  "work line" between MMU and table.
- **Bits on screen.** S07–S09: a 14-cell **bit strip** (`SegAddressBits`, p16): the top two cells are the segment, the bottom twelve the offset.
- **Fragmentation column** (S13–S14, S17): Figure 16.6 as a to-scale 64KB column in 8KB units (`FragColumn`, p16), with compaction.
- **One world at a time.** Each scene clears what it built unless the next scene's first row uses it.
- **Key terms (Term unveil): *segmentation* (S03), *sparse address space* (S03, rows apart), *external fragmentation* (S13).**
  Term notes: *segment* (S03), *offset* (S05), *segmentation fault* (S06, callback from 14), *explicit approach* (S07),
  *implicit approach* (S08), *grows positive* (S09), *protection bits* (S10), *code sharing* (S10), *fine-grained* (S11),
  *compaction* (S14). *MMU*, *bounds*, *internal fragmentation* were unveiled in 15: spoken only.
- **Crux:** S02, read aloud, docks at y = 3.0, stays to S16 #1.

### Persistent assignments
| Thing | Look / place |
|---|---|
| Process A | coral (`PROCESS_COLORS[0]`): A's address space frame and its virtual chips. |
| Process B | mint (S10 sharing, S12 context switch). |
| Allocated segments in S13–S14 | coral, mint, gold (A, B, C); the 20KB request = D (`PROCESS_COLORS[3]`). |
| Segment colors | code / heap / stack use AS16's shades (code = `mix(MEM_COLOR, BG, .55)`, heap lighter, stack darker), same in the virtual column, physical column and the table's row swatches. |
| Section badge | `SectionBadge("16 · Segmentation", VIRT)` (−6.6, 3.6), S01 → S17 #4. |
| Hosts | dialogue mode in S01 and S17; corner mode S02–S16. |
| VSEG (A) | `SegAddressSpace(owner_color=coral)`: 1.0 × 3.6 centered (−4.9, 0.5) (y −1.3…2.3); addresses 0KB, 2KB, 4KB, 7KB, 14KB, 16KB on its left (font 14, x ≈ −5.7). Not to scale (heights: code 0.55, free 0.35, heap 0.75, free 1.4 + break, stack 0.55). |
| CPU + A | `CPU(size=0.8)` at (−2.8, 1.45), A (scale 0.35) on it. Chip start: CPU right + (0.3, −0.35). |
| MMU | ep-15 `MMU(width=2.6, height=1.6)` at (0.0, 1.35): bounds/base cells empty until a row feeds them; label "MMU" on. |
| Work line | centered (−0.4, 0.2), font 22, mono: one line of arithmetic at a time. |
| Segment table | `SegmentTable` (p16) top-centered at (−0.6, −0.1): header row + Code / Heap / Stack rows, row height 0.42. Columns: Segment 1.1, Base 0.8, Size 0.8 (S04); + "Grows +?" 0.9 (S09); + "Protection" 1.5 (S10). Re-centred on x = −0.6 when it widens. |
| PHYS (Fig 16.2) | `SegPhys64` (p16) 1.2 × 4.2 centered (4.0, 0.35): regions OS 0–16 (h 0.9), free 16–26 (0.55), stack 26–28 (0.45), free 28–32 (0.35), code 32–34 (0.45), heap 34–37 (0.6), free 37–64 (0.9). Not to scale. Addresses left: 0KB, 16KB, 28KB, 32KB, 34KB, 64KB (26KB / 37KB added when needed). |
| Address chip | `AddressChip(text)` (p15): coral = virtual, blue = physical. |

- Props used: AS16 (p13, S01 callback), `MMU`, `AddressChip` (p15), CPU, Process, `CodeWalker` (p05), `Terminal` (ov), `AsideCard`,
  `TipCard`, `PCBCard`, `KernelToken`, `Padlock` (p07), `IllusionSplit`, `stopwatch`, `hatch_rect`, `x_mark`, `tick_mark`, `bolt_glyph`,
  CruxCard, TermHighlight, SectionBadge. New (p16): `SegAddressSpace`, `SegPhys64`, `SegmentTable`, `SegAddressBits`, `FragColumn`.

## Scenes

### S01 — Four gigabytes of air   (beats: B01) · ~0:45
**Purpose:** base and bounds wastes the gap between heap and stack; in a real address space, the gap is almost everything.
**Starts with:** empty (cut from 15's end card "Next: 16 · Segmentation").
**Layout:** dialogue mode. A's AS16 (`address_space_16kb(owner_color=coral, addresses=False)`, scale 0.55) at (0, 1.35)
(y ≈ 0.15…2.55 minus margin → use center (0, 1.3)). A size tag "16 KB" (mono 22) right of the column at (1.0, 1.3).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Last time we ended on that slot. Code and heap at the top, stack at the bottom, and a big empty middle." | Badge `Write`s, hosts `FadeIn` in dialogue mode (stay → hand-off). Student → curious. AS16 `FadeIn` (out: #6), then its hatched free region `Indicate`s. |
| 2 | "Internal fragmentation. With base and bounds, the whole address space goes into physical memory, gap and all." | Professor → explaining. Size tag "16 KB" `FadeIn` right of the column (out: #6). |
| 3 | "It's sixteen kilobytes. Who cares about a few kilobytes of air?" | Student → bored. |
| 4 | "Nobody, at sixteen kilobytes. Now imagine a thirty-two-bit address space. Four gigabytes. A typical program uses a few megabytes of it." | Professor → worried. The tag `Transform`s "16 KB" → "4 GB"; inside the column, code, heap and stack shrink to thin slivers at the ends while the free region grows to fill the column (one 1.2 s animation). A small DIM tag "a few MB used" appears right of the code sliver (out: #6). |
| 5 | "And base and bounds would still want all four gigabytes in memory?" | Student → surprised. The whole column `Indicate`s (MEM blue). |
| 6 | "All of it, resident, for a program using a sliver. That's wasteful. And if the address space doesn't fit in memory at all, the program can't even run. Base and bounds isn't as flexible as we'd like." | Column, tags `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge, hosts | #1 | stays → hand-off | — |
| AS16 (A) | #1 | #6 | `FadeOut` |
| Size tag (16 KB → 4 GB) | #2 | #6 | `FadeOut` |
| "a few MB used" tag | #4 | #6 | `FadeOut` |

**Characters:** Student curious → bored → surprised; Professor explaining → worried.
**Bridge:** 15 ended "That's the next episode: segmentation" after its slot zoom; the Student opens with "Last time we ended on that slot."
**Ends with:** badge; hosts in dialogue mode (Student surprised, Professor worried); empty center.
**Implementation notes:** the sliver morph: animate the four region cells' heights/positions (`stretch_to_fit_height` + `move_to`), plus the hatch and the region texts (fade the code/heap/stack texts out as they shrink). Simplest: build a target copy with heights (0.08, 0.08, rest, 0.08) and `Transform` cells + hatch.

### S02 — The Crux   (beats: B02) · ~0:30
**Purpose:** the crux: support a large address space with a lot of free space between stack and heap.
**Starts with:** badge; hosts in dialogue mode (Student surprised, Professor worried); empty center.
**Layout:** hosts glide to corner mode. Crux card (width 10) at (0, 0.4).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So here's what we need to figure out: How do we support a large address space with (potentially) a lot of free space between the stack and the heap?" | Hosts glide to corner mode; Student → curious. The card writes (`say_crux`, lead "So here's what we need to figure out: {q}"). |
| 2 | "Tiny pretend address spaces hide the waste. Imagine a 32-bit address space: 4 GB, while a typical program uses megabytes." | Subtitle fades in; then the card docks to the strip (stays → hand-off). Professor → thinking. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux card → strip | #1 | stays → hand-off (out S16 #1) | — |

**Characters:** Student surprised → curious; Professor worried → thinking.
**Bridge:** "Base and bounds isn't as flexible as we'd like" → "So here's what we need to figure out".
**Ends with:** badge; crux strip "How do we support a large address space with (potentially) a lot of free space between the stack and the heap?"; hosts in corner mode (Student curious, Professor thinking); empty center.
**Implementation notes:** swap the docked card for `crux_card().strip()` right after docking (as in 15). Card: question size 30, subtitle size 22 (the question is long). Script B02 narration was updated to read the subtitle verbatim.

### S03 — One base and bounds per segment   (beats: B03) · ~1:10
**Purpose:** segmentation: each segment gets its own base and bounds and is placed independently; the gap takes no physical memory.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); empty center.
**Layout:** VSEG at (−4.9, 0.5); PHYS at (4.0, 0.35), both from the persistent table. Segment labels inside the blocks (font 16).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Couldn't we just... not store the middle?" | Student stays curious. VSEG `FadeIn` (stays → hand-off). |
| 2 | "That's the whole idea, and it's an old one, from the early nineteen-sixties. It's called segmentation." | Professor → happy. Term unveil: *segmentation* (lands on "segmentation"). |
| 3 | "Here's our address space again: code from zero to two kilobytes, the heap from four to seven, the stack near the top end, from fourteen to sixteen." | Code, heap, stack blocks `Indicate` in turn as they are named; their address labels pulse with them. |
| 4 | "Three logically different pieces. Each one is a segment: just a contiguous portion of the address space, of a particular length." | A brace on VSEG's right side for each segment (three short braces, DIM) appears (out: #5). Term note: *segment*. |
| 5 | "Segmentation says: instead of one base and bounds pair in the MMU, give each segment its own pair. Now the OS can place each segment anywhere in physical memory, independently." | Braces `FadeOut`. Three tiny red "base/bounds" tags (font 12, `KERNEL_COLOR`) attach to the right of each segment (out: #7). |
| 6 | "In a physical memory of sixty-four kilobytes, with the OS in the first sixteen, the code goes to thirty-two kilobytes, the heap right after it at thirty-four, and the stack at twenty-eight." | PHYS `FadeIn` with only the OS region filled, the rest hatched (stays → hand-off). Copies of code, heap, stack (with their tags) fly along arcs to their slots (stack lands 26–28 under the "28KB" address) as each is named; on landing each PHYS region fills (`fill_region`) and the flying copy fades into it. |
| 7 | "The empty middle? It goes nowhere. Only used memory gets physical space." | The tags `FadeOut`. VSEG's two free regions shimmer (`Indicate` DIM) and a dissolve particle puff over them, but stay (they are still part of the virtual space). A green `tick_mark` flashes next to PHYS's hatched free regions (in-and-out). |
| 8 | "So an address space can be huge and mostly empty, a sparse address space, and it costs only what it uses." | Professor → proud. Term unveil: *sparse address space*. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| VSEG (A) | #1 | stays → hand-off | — |
| Docked "segmentation", "segment", "sparse address space" | #2, #4, #8 | + 2 s each | fade by themselves |
| Braces ×3 | #4 | #5 | `FadeOut` |
| base/bounds tags ×3 | #5 | #7 | `FadeOut` |
| Flying copies | #6 | #6 | fade into PHYS regions |
| PHYS | #6 | stays → hand-off | — |
| Puff, tick | #7 | #7 | in-and-out |

**Characters:** Student curious; Professor thinking → happy → proud.
**Bridge:** the crux "a lot of free space between the stack and the heap" → the Student: "Couldn't we just... not store the middle?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); VSEG (A) at (−4.9, 0.5); PHYS at (4.0, 0.35) with OS, stack, code, heap filled.
**Implementation notes:** adapts Figures 16.1 and 16.2. The two unveils are four rows apart (rows #2 and #8). Build PHYS with `filled=False` (only OS) and fill per region.

### S04 — The segment register table   (beats: B04) · ~0:40
**Purpose:** the MMU holds one base/size pair per segment (Figure 16.3).
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); VSEG (A) at (−4.9, 0.5); PHYS at (4.0, 0.35) with OS, stack, code, heap filled.
**Layout:** CPU + A at (−2.8, 1.45); MMU at (0.0, 1.35); table top-centered (−0.6, −0.1), 3 columns.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So each segment needs its own pair. What does the MMU need? Just what you'd expect: three base and bounds pairs." | CPU + A and the MMU (labelled) `FadeIn` (stay → hand-off). The table's header row "Segment · Base · Size" and three empty rows `Create` below (stays → hand-off). |
| 2 | "Code: base thirty-two K, size two K." | Code row fills: "32K", "2K"; a thin dashed link flashes from the row to PHYS's code region (in-and-out). |
| 3 | "Heap: base thirty-four K, size three K." | Heap row fills "34K", "3K"; link flash to PHYS heap. |
| 4 | "Stack: base twenty-eight K, size two K." | Stack row fills "28K", "2K"; link flash to PHYS stack. |
| 5 | "The size is exactly the bounds register from last time. It tells the hardware how many bytes of this segment are valid." | The Size column header `Indicate`s; a DIM label "= bounds" appears just under the table's bottom-right (font 16) (out: #6). |
| 6 | (pause 0.8 s) | "= bounds" `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| CPU + A, MMU | #1 | stays → hand-off | — |
| Segment table (3 cols) | #1 | stays → hand-off | — |
| Link flashes ×3 | #2–#4 | same row | `FadeOut` |
| "= bounds" | #5 | #6 | `FadeOut` |

**Characters:** Student curious; Professor proud → explaining (#5).
**Bridge:** "it costs only what it uses" → "So each segment needs its own pair. What does the MMU need?" (script B04 gains the bridge clause).
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); VSEG (A); PHYS (4 regions filled); CPU + A at (−2.8, 1.45); MMU (labelled, empty cells) at (0.0, 1.35); table (3 columns, filled) top at (−0.6, −0.1).
**Implementation notes:** the MMU's base/bounds cells stay empty here; S05 fills them from the lit row.

### S05 — Translating code and heap addresses   (beats: B05, B06) · ~1:30
**Purpose:** translate VA 100 (code) and VA 4200 (heap); the base is added to the **offset**, not to the raw address.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); VSEG (A); PHYS (4 regions filled); CPU + A at (−2.8, 1.45); MMU (labelled, empty cells) at (0.0, 1.35); table (3 columns, filled) top at (−0.6, −0.1).
**Layout:** as S04. Work line at (−0.4, 0.2). A small mark (coral tick + address, font 14) appears right of VSEG only for the address being translated.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's translate. The program fetches an instruction at virtual address one hundred. That's in the code segment, which starts at virtual zero." | Mark "100" right of VSEG's code region (out: #3). The Code row lights (out: #3). |
| 2 | "So the offset into the segment is just one hundred. Check: one hundred is less than two kilobytes, fine. Add the code base, thirty-two kilobytes: thirty-two thousand eight hundred sixty-eight. That's the physical address the memory sees." | The row's values fly up into the MMU cells: bounds "2K", base "32K" (stay; replaced in #3). Work line "offset = 100 − 0 = 100" (out: #3). Chip "100" goes `MMU.translate` → "32868" (blue) and lands near the top of PHYS's code region (out: #3). |
| 3 | "Easy. Same thing for the heap. Address 4200 plus the heap base." | Student → excited. Chip, mark, work line `FadeOut`; Code row unlights. Heap row lights (out: #9); mark "4200" right of VSEG's heap (out: #9). MMU cells take "3K" / "34K" from the row (stay → hand-off). |
| 4 | "Try it." | Professor → thinking. |
| 5 | "4200 plus thirty-four kilobytes is 39,016. And that's wrong: it's past the end of the heap block, in memory that isn't ours." | Chip "4200" skips the comparator (straight to the adder) → "39016", and lands in PHYS's free region just below the heap; it turns red with an `x_mark` beside it (both out: #7). |
| 6 | "Why didn't it work?" | Student → confused. |
| 7 | "Because the heap doesn't start at virtual zero. It starts at four kilobytes, 4096. What we need first is the offset into the heap: which byte inside the segment the address refers to. 4200 minus 4096 is 104." | Red chip and x `FadeOut`. VSEG's "4KB" address label `Indicate`s. Work line "offset = 4200 − 4096 = 104" (out: #9). Term note: *offset*. |
| 8 | "Now add the base: 104 plus thirty-four kilobytes is 34,920. Right inside the heap." | Chip "104" goes `MMU.translate` → "34920" and lands inside PHYS's heap region; green `tick_mark` beside it (both out: #9). |
| 9 | "The base is added to the offset, never to the raw virtual address. For the code it didn't matter, because the code starts at zero." | Professor → explaining. Chip, tick, work line, "4200" mark `FadeOut`; Heap row unlights. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| "100" mark | #1 | #3 | `FadeOut` |
| Code row highlight | #1 | #3 | unhighlight |
| MMU values 2K/32K | #2 | #3 | replaced (`set_bounds`/`set_base`) |
| MMU values 3K/34K | #3 | stays → hand-off | — |
| Work line (code) | #2 | #3 | `FadeOut` |
| Chip 100 → 32868 | #2 | #3 | `FadeOut` |
| Heap row highlight, "4200" mark | #3 | #9 | unhighlight / `FadeOut` |
| Red chip 39016 + x | #5 | #7 | `FadeOut` |
| Docked "offset" | #7 | + 2 s | fades by itself |
| Work line (heap) | #7 | #9 | `FadeOut` |
| Chip 34920 + tick | #8 | #9 | `FadeOut` |

**Characters:** Student curious → excited → confused; Professor explaining → thinking → explaining.
**Bridge:** "how many bytes of this segment are valid" → "Let's translate."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); VSEG (A); PHYS (4 regions filled); CPU + A; MMU with bounds "3K", base "34K"; table (3 columns) top at (−0.6, −0.1), no row lit.
**Implementation notes:** the naive path (#5) is a custom `Succession`: chip to the adder (skipping the comparator), retext to "39016", out to PHYS below the heap. 32868 lands in the code region near its top; 34920 near the heap's top.

### S06 — The segmentation fault   (beats: B07) · ~0:45
**Purpose:** an access past a segment's bounds traps: the origin of "segmentation fault".
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); VSEG (A); PHYS (4 regions filled); CPU + A; MMU with bounds "3K", base "34K"; table (3 columns) top at (−0.6, −0.1), no row lit.
**Layout:** as S05. The Terminal and the Aside card borrow the table's area (center (−0.6, −1.0), x −2.8…1.6, y −1.75…−0.25) while the table steps out.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So the heap translates. And what if the program refers to virtual address seven kilobytes, just past the end of the heap?" | Heap row lights (out: #2). Mark "7K" at VSEG's heap bottom edge (out: #2). |
| 2 | "The offset is three kilobytes, and the heap is only three kilobytes big. The bounds check fails. The hardware traps into the OS, which will likely terminate the process." | Work line "offset 3K is not < 3K" (out: #3). Chip "7K" `MMU.translate(ok=False)`: it bounces off "<" with a red flash. A red `bolt_glyph` flashes between the MMU and PHYS's OS region, which `Indicate`s red (bolt in-and-out). A on the CPU `Wiggle`s. Heap row unlights; "7K" mark `FadeOut`. |
| 3 | "Wait. Segment... violation. Segmentation fault!" | Student → surprised. Work line and table `FadeOut` (table returns in #6). A `Terminal` (4.4 × 1.3) `FadeIn` at (−0.6, −1.0) and prints `$ ./prog`, then `Segmentation fault` (red) (out: #4). Term note: *segmentation fault*. |
| 4 | "Now you know where the name comes from. An access to an illegal address on a segmented machine. And, humorously, the name stuck, even on machines with no segmentation at all." | Professor → happy. Terminal `FadeOut`; the Aside card (title "THE SEGMENTATION FAULT", body "An illegal access on a segmented machine. The name stuck, even without segments.") slides in to (−0.6, −1.0) (out: #5). |
| 5 | "Less humorous when it's my code." | Student → frustrated. Aside `slide_out`. |
| 6 | (pause 0.6 s) | The table `FadeIn` back at its place (stays → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Heap row highlight, "7K" mark | #1 | #2 | unhighlight / `FadeOut` |
| Chip 7K | #2 | #2 | bounce + `FadeOut` |
| Bolt | #2 | #2 | in-and-out |
| Work line | #2 | #3 | `FadeOut` |
| Table | S04 | #3, back #6 | `FadeOut`, then `FadeIn` (stays → hand-off) |
| Terminal | #3 | #4 | `FadeOut` |
| Docked "segmentation fault" | #3 | + 2 s | fades by itself |
| Aside card | #4 | #5 | `slide_out` |

**Characters:** Student confused → surprised → frustrated; Professor explaining → happy.
**Bridge:** "the code starts at zero" → "So the heap translates. And what if…" (script B07 gains "So the heap translates.").
**Ends with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor happy); VSEG (A); PHYS (4 regions filled); CPU + A; MMU with bounds "3K", base "34K"; table (3 columns) top at (−0.6, −0.1).
**Implementation notes:** callback to 14's Terminal.

### S07 — Which segment? The top bits   (beats: B08) · ~1:10
**Purpose:** the explicit approach: the top two of 14 bits pick the segment, the bottom twelve are the offset.
**Starts with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor happy); VSEG (A); PHYS (4 regions filled); CPU + A; MMU with bounds "3K", base "34K"; table (3 columns) top at (−0.6, −0.1).
**Layout:** CPU + A and MMU leave; the bit strip takes their place: 14 cells (0.3 × 0.42) centered (−0.6, 1.5) (x −2.7…1.5); bit numbers 13…0 above (font 12, DIM); under the strip two brackets with labels "segment" (bits 13–12) and "offset" (bits 11–0) (font 16, y ≈ 1.0). Segment cells tinted VIRT, offset cells MEM_COLOR (fill 0.15).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "But how does the hardware know that 4200 is a heap address? It just sees a number." | Student → curious. CPU + A and MMU `FadeOut`. A coral chip "4200" `FadeIn` at (−0.6, 1.5) (out: #5). |
| 2 | "One common way is the explicit approach, used by the VAX/VMS system: chop up the address space using the top few bits of the virtual address." | Term note: *explicit approach*. The chip moves left to (−3.4, 1.5). The empty bit strip `Create`s with its bit numbers (stays → hand-off). |
| 3 | "We have three segments, so we need two bits. Our virtual addresses are fourteen bits long, so the top two bits pick the segment, and the bottom twelve are the offset." | The "segment" bracket grows under bits 13–12, then "offset" under 11–0 (stay → hand-off). |
| 4 | "Zero-zero means code. Zero-one means heap. One-one, as we'll see, is the stack." | The table gains a narrow code column left of the names: "00", "01", "11" (mono 16), one per phrase (stays → hand-off; the table re-centres on x = −0.6). |
| 5 | "Take 4200 again, in binary: zero-one, then zero-zero-zero-zero, zero-one-one-zero, one-zero-zero-zero." | The parked chip `FadeOut`. The digits `01 0000 0110 1000` write into the cells group by group, synced to the spoken groups (out: S08 #9). |
| 6 | "The top two bits, zero-one: the heap." | Copies of the two segment digits fly down to the table's "01"; the Heap row lights (out: #8). |
| 7 | "The bottom twelve bits: hex zero-six-eight, which is 104." | The twelve offset cells `Indicate`; label "0x068 = 104" (mono 18) under the "offset" bracket at y 0.6 (out: #8). |
| 8 | "The same offset we computed by hand, for free, just by splitting the bits." | Professor → proud. Label and Heap highlight `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| CPU + A, MMU | S04 | #1 | `FadeOut` (rebuilt in S12) |
| Chip "4200" | #1 | #5 | `FadeOut` |
| Docked "explicit approach" | #2 | + 2 s | fades by itself |
| Bit strip + bit numbers | #2 | stays → hand-off | — |
| Brackets + labels | #3 | stays → hand-off | — |
| Table code column 00/01/11 | #4 | stays (part of the table) | — |
| Bits of 4200 | #5 | S08 #9 | `FadeOut` |
| Digit copies | #6 | #6 | fade into the table code |
| Heap highlight, "0x068 = 104" | #6, #7 | #8 | `FadeOut` |

**Characters:** Student frustrated → curious; Professor happy → proud.
**Bridge:** "Less humorous when it's my code" → the Student, recovering: "But how does the hardware know that 4200 is a heap address?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); VSEG (A); PHYS (4 regions filled); bit strip at (−0.6, 1.5) holding `01000001101000` with brackets; table (code column + 3 columns) top at (−0.6, −0.1).
**Implementation notes:** adapts the book's two bit diagrams. `SegmentTable.add_codes()` adds the code column.

### S08 — The hardware's recipe, and its limits   (beats: B09) · ~1:10
**Purpose:** the hardware's algorithm; the costs of the top-bits scheme; the implicit approach.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); VSEG (A); PHYS (4 regions filled); bit strip at (−0.6, 1.5) holding `01000001101000` with brackets; table (code column + 3 columns) top at (−0.6, −0.1).
**Layout:** VSEG and PHYS step out. The bit strip glides to (−3.0, 1.5) (x −5.1…−0.9); the table to top (−3.0, −0.1). Code block (`CodeWalker`, font 16, 9 lines) centered (2.6, 0.4) (x ≈ 0.4…4.8, y ≈ −1.1…1.9).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Written as code, here's what the hardware does on every reference." | VSEG and PHYS `FadeOut` (back in #9). Bit strip and table glide left. The code `Write`s in (out: #5). |
| 2 | "Mask and shift to get the segment number." | Bar on line 2 `Seg = (VA & SEG_MASK) >> SEG_SHIFT`; the strip's segment cells pulse. Tag "SEG_MASK 0x3000 · SEG_SHIFT 12" (font 14, DIM) under the code (out: #5). |
| 3 | "Mask to get the offset." | Bar → line 4 `Offset = VA & OFFSET_MASK`; the offset cells pulse; the tag adds "· OFFSET_MASK 0xFFF". |
| 4 | "If the offset is at least the segment's bounds, raise a protection fault. Otherwise, the physical address is the segment's base plus the offset. The offset makes the bounds check easy too." | Bar → lines 5–6, then 8–9. The table's Heap Size cell pulses on line 5, its Base cell on line 8. |
| 5 | "The top-bits trick has costs." | Code, bar and tag `FadeOut`. A "16KB virtual space" bar of four quadrants (1.0 × 0.5 each) at (2.6, 1.0): "00 code", "01 heap", "10", "11 stack" (out: #8). |
| 6 | "With two bits and only three segments, one quarter of the address space, the one-zero segment, goes unused. Some systems put code and heap in the same segment and use a single bit." | The "10" quadrant greys; "unused" (DIM, 14) under it. |
| 7 | "And each segment is capped: two bits chop sixteen kilobytes into four pieces, so a segment can be at most four kilobytes. A heap that wants to grow beyond that is out of luck." | "max 4 KB" over the heap quadrant; a heap-shade fill grows inside it to the quadrant's wall and bumps (red flash on the wall). |
| 8 | "There's also an implicit approach. The hardware looks at how the address was formed. Came from the program counter? It's an instruction fetch: code. Based off the stack or base pointer: stack. Anything else: heap." | Professor → explaining. Term note: *implicit approach*. The quadrant bar `FadeOut`; three lines at (2.6, 0.6 / 0.0 / −0.6), font 20: "PC → code", "stack / base pointer → stack", "anything else → heap", each lighting the matching table row as it appears (out: #9). |
| 9 | (pause 0.8 s) | Lines `FadeOut`; row highlights off. The strip's digits `FadeOut`. Bit strip and table glide back to (−0.6, 1.5) / top (−0.6, −0.1); VSEG and PHYS `FadeIn`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| VSEG, PHYS | S03 | #1, back #9 | `FadeOut`, then `FadeIn` (stay → hand-off) |
| Code + bar | #1 | #5 | `FadeOut` |
| Masks tag | #2 | #5 | `FadeOut` |
| Quadrant bar (+ "unused", "max 4 KB", fill) | #5 | #8 | `FadeOut` |
| Docked "implicit approach" | #8 | + 2 s | fades by itself |
| Implicit lines ×3 | #8 | #9 | `FadeOut` |
| Bits of 4200 | S07 #5 | #9 | `FadeOut` |
| Bit strip (empty) + brackets | S07 | stays → hand-off | — |
| Table | S04 | stays → hand-off | — |

**Characters:** Student curious; Professor proud → explaining.
**Bridge:** "for free, just by splitting the bits" → "Written as code, here's what the hardware does on every reference."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); VSEG (A); PHYS (4 regions filled); empty bit strip with brackets at (−0.6, 1.5); table (code column + 3 columns) top at (−0.6, −0.1).
**Implementation notes:** the book's listing with `VirtualAddress` → `VA` and `Segment` → `Seg` so it fits (9 lines incl. two comments).

### S09 — The stack grows backward   (beats: B10) · ~1:15
**Purpose:** a negative-growth segment needs a grows-positive bit and a negative offset: VA 15KB → PA 27KB.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); VSEG (A); PHYS (4 regions filled); empty bit strip with brackets at (−0.6, 1.5); table (code column + 3 columns) top at (−0.6, −0.1).
**Layout:** as S08's end. The table widens by a "Grows +?" column, re-centred on x = −0.6. Work line at (−0.4, 0.35), one form at a time.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So far the stack has just sat there, and it's special: it grows backward, toward lower addresses." | VSEG's and PHYS's stack regions `Indicate`. A short upward arrow right of VSEG's stack and a short upward arrow right of PHYS's stack (toward lower addresses) (both out: #8). |
| 2 | "In physical memory it starts at twenty-eight kilobytes and grows back down to twenty-six, which corresponds to virtual addresses sixteen down to fourteen kilobytes." | PHYS gains the address "26KB" at the stack's top edge (stays: part of PHYS from now on). VSEG's "16KB" and "14KB" labels pulse. |
| 3 | "So the hardware needs one more bit per segment: does it grow positive? One for code and heap, zero for the stack." | The table widens with a "Grows +?" column filled 1, 1, 0 (stays → hand-off). Term note: *grows positive*. |
| 4 | "Let's translate virtual address fifteen kilobytes, which should land at twenty-seven. In binary it's one-one, then one-one, followed by zeros." | Mark "15K" right of VSEG's stack (out: #9). Bits `11 1100 0000 0000` write into the strip (out: #9). |
| 5 | "Top bits one-one: the stack. The offset in the bottom twelve bits is three kilobytes." | Stack row lights (out: #9). Work line "offset = 3K" (out: #6). |
| 6 | "Three kilobytes plus twenty-eight is thirty-one. That's not twenty-seven." | Student → confused. Work line → "28K + 3K = 31K ?" in red (out: #7). |
| 7 | "Right, a backward segment needs a negative offset. Subtract the maximum segment size, four kilobytes, from the offset: three minus four is minus one kilobyte. Add that to the base: twenty-eight minus one is twenty-seven kilobytes." | Work line → "3K − 4K = −1K", then → "28K + (−1K) = 27K" (out: #9). A blue chip "27K" drops into the middle of PHYS's stack region (out: #9). |
| 8 | "And the bounds check: the size of the negative offset, one kilobyte, must be at most the segment's current size, two kilobytes. It is." | The Stack row's Size "2K" pulses; green tick right of the work line (out: #9). Growth arrows `FadeOut`. |
| 9 | "A small simplification: we say the stack 'starts' at twenty-eight kilobytes, but the first valid byte is really just below it. That keeps the math to base plus offset." | Professor → thinking. The "28KB" address label `Indicate`s. Then bits, "15K" mark, work line, chip, tick, Stack highlight, bit strip and brackets `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Growth arrows ×2 | #1 | #8 | `FadeOut` |
| PHYS "26KB" address | #2 | stays → hand-off (part of PHYS) | — |
| "Grows +?" column | #3 | stays → hand-off | — |
| Docked "grows positive" | #3 | + 2 s | fades by itself |
| "15K" mark, bits, Stack highlight | #4, #5 | #9 | `FadeOut` / unhighlight |
| Work line (forms) | #5 | #9 | `Transform` between forms, then `FadeOut` |
| Chip "27K", green tick | #7, #8 | #9 | `FadeOut` |
| Bit strip + brackets | S07 | #9 | `FadeOut` |

**Characters:** Student curious → confused; Professor explaining → thinking.
**Bridge:** "Anything else: heap" (and the stage returning) → "So far the stack has just sat there…" (script B10's first line becomes this).
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor thinking); VSEG (A); PHYS (4 regions filled, "26KB" label added); table (code column + Base, Size, Grows +?) top at (−0.6, −0.1).
**Implementation notes:** Figure 16.4; book footnote 1 is row #9.

### S10 — Protection bits and sharing   (beats: B11) · ~0:55
**Purpose:** protection bits per segment; a read-execute code segment can be shared by several address spaces.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor thinking); VSEG (A); PHYS (4 regions filled, "26KB" label added); table (code column + Base, Size, Grows +?) top at (−0.6, −0.1).
**Layout:** the table widens with a "Protection" column (1.5) and re-centres on x = −0.6 (x ≈ −3.35…2.15). B's address space: `SegAddressSpace(owner_color=mint, addresses=False)` scale 0.5 at (5.9, 1.3) (x 5.65…6.15, y 0.4…2.2), right of PHYS, above the Professor. Sharing arrows: coral, curved, from VSEG's code region right edge to PHYS's code region left edge (entering between the "32KB" and "34KB" labels); mint, from B's code region left edge to PHYS's code region right edge.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So segments can grow either way. Once segments existed, designers noticed a bonus. Sometimes it's useful to share a segment between address spaces, and code sharing especially is still common today." | Student → curious. B's address space `FadeIn` (out: #6). |
| 2 | "For that, the hardware needs a few protection bits per segment: can a program read it, write it, execute it?" | The table widens with "Protection": "Read-Execute", "Read-Write", "Read-Write" (stays → hand-off). Term note: *protection bits*. |
| 3 | "Mark the code segment read-execute, and the same physical code can be mapped into many address spaces at once." | The coral arrow, then the mint arrow `Create` into PHYS's code region (out: #6). The code region `Indicate`s. Term note: *code sharing* (lands on "mapped into many address spaces"). |
| 4 | "Each process still thinks it has its own private memory. The OS is secretly sharing it, but nobody can modify it, so the illusion holds." | Professor → happy. Both owner frames pulse (VSEG coral, B mint). |
| 5 | "The hardware check grows one more step: besides bounds, is this access allowed? Write to a read-only segment, or execute from a non-executable one, and the hardware raises an exception." | A mint chip "write" travels down B's arrow; a closed red `Padlock` (0.35) pops at the arrow's midpoint and the chip bounces back and fades; a red bolt flashes (padlock out: #6; bolt in-and-out). The Code row's "Read-Execute" cell pulses red. |
| 6 | "So ten copies of the same program keep one copy of the code!" | Student → excited. Padlock, arrows, B's address space `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| B's address space | #1 | #6 | `FadeOut` |
| Protection column | #2 | stays → hand-off | — |
| Docked "protection bits", "code sharing" | #2, #3 | + 2 s each | fade by themselves |
| Sharing arrows ×2 | #3 | #6 | `FadeOut` |
| "write" chip, bolt | #5 | #5 | `FadeOut` / in-and-out |
| Padlock | #5 | #6 | `FadeOut` |

**Characters:** Student confused → curious → excited; Professor thinking → happy.
**Bridge:** "That keeps the math to base plus offset" → "So segments can grow either way. Once segments existed…" (script B11 gains the first sentence).
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor happy); VSEG (A); PHYS (4 regions filled, "26KB"); table (code column + Base, Size, Grows +?, Protection) top at (−0.6, −0.1).
**Implementation notes:** Figure 16.5. The two docked notes are a row apart; the second waits until the first has faded (2 s).

### S11 — Coarse or fine   (beats: B12) · ~0:40
**Purpose:** a few big segments (coarse) vs many small ones (fine), which need a segment table in memory.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor happy); VSEG (A); PHYS (4 regions filled, "26KB"); table (code column + Base, Size, Grows +?, Protection) top at (−0.6, −0.1).
**Layout:** VSEG and the table leave. Center-left: a "coarse" stack of three blocks (code / heap / stack shades, 1.2 wide, heights 0.8 / 1.0 / 0.8) at (−3.0, 0.6). Center: a segment-table card (2.4 × 2.6) at (0.2, 0.6). PHYS stays.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So far we have three big segments: code, heap, stack. That's coarse-grained segmentation." | VSEG and table `FadeOut`. The three-block stack `FadeIn` (out: #6) with "coarse" (font 18, DIM) under it (out: #2). |
| 2 | "Some early systems, like Multics, went fine-grained: lots of small segments." | The three blocks split into twelve thin slices (alternating shades, 0.1 gaps) (`Transform`); "coarse" → "fine: Multics" (out: #6). Term note: *fine-grained*. |
| 3 | "That needs a segment table stored in memory." | The card `FadeIn` with rows "seg 0 · base · size", "seg 1 …", "seg 2 …", "⋮", "seg 999 …" (mono 14) (out: #3 into PHYS). Then the card shrinks and flies into PHYS's bottom free region (37–64KB), becoming a small block labelled "seg table" (font 12) (out: #6). |
| 4 | "The Burroughs B5000 supported thousands of segments, and expected the compiler to chop code and data into them." | Tag "B5000: thousands of segments" (font 18) under the slices at (−3.0, −1.2) (out: #6). |
| 5 | "The hope was that with fine-grained segments the OS could learn which ones are in use, and use main memory more effectively." | Professor → explaining. Five of the twelve slices brighten ("in use"), the rest dim to 0.3. |
| 6 | (pause 0.6 s) | Slices, label, tag and the "seg table" block `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| VSEG, table | S03 / S04 | #1 | `FadeOut` (table rebuilt in S12 #1) |
| Coarse blocks → slices | #1 | #6 | `Transform` (#2), `FadeOut` |
| "coarse" → "fine: Multics" | #1 | #6 | `Transform`, `FadeOut` |
| Docked "fine-grained" | #2 | + 2 s | fades by itself |
| Segment-table card → "seg table" block | #3 | #6 | shrinks into PHYS (#3), `FadeOut` (#6) |
| B5000 tag | #4 | #6 | `FadeOut` |

**Characters:** Student excited; Professor happy → explaining.
**Bridge:** "ten copies… one copy of the code" → "So far we have three big segments".
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor explaining); PHYS (4 regions filled, "26KB") at (4.0, 0.35).

### S12 — What the OS must do   (beats: B13) · ~1:00
**Purpose:** OS jobs: save/restore segment registers at a context switch; grow a segment on `sbrk`.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor explaining); PHYS (4 regions filled, "26KB") at (4.0, 0.35).
**Layout:** the table (full, 5 columns) back at top (−0.6, −0.1) with a small label "segment registers (MMU)" (font 16, DIM) above its left end at y 0.15. Two `PCBCard`s (A coral, B mint; width 1.9; fields code / heap / stack showing "base/size") above the table: A at (−4.3, 1.4), B at (−2.0, 1.4). Syscall chips at (0.9, 1.9) and (0.9, 1.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So that's the hardware. What new work falls on the OS? First, an old friend: the context switch." | Table + label `FadeIn` (out: #7). PCB cards A and B `FadeIn` (out: #7); A's fields empty, B's filled "16K/2K", "20K/3K", "60K/2K". |
| 2 | "Each process has its own segment registers, so the OS saves them in the process structure when it stops a process," | The table's Base/Size values fly as small copies into A's PCB fields (A's fields fill). |
| 3 | "and restores them before it runs again." | B's field values fly into the table (Base/Size cells retext to B's values); PHYS's A regions dim to 0.35 and three mint-outlined blocks appear in PHYS's free regions (16–18, 20–23 inside the 16–26 region; 60–62 inside the bottom region) (out: #4). Then the reverse: A's values fly back into the table, the mint blocks `FadeOut` and A's regions brighten. |
| 4 | "Second, segments can grow. A program calls malloc. Usually the heap has room. If not, the allocation library makes a system call to grow the heap, the traditional UNIX sbrk." | Chip `malloc(…)` (coral, mono) `FadeIn` at (0.9, 1.9) (out: #7); an arrow down to a red chip `sbrk(1K)` at (0.9, 1.0) (out: #5), which then flies to PHYS's OS region; the OS region `Indicate`s. |
| 5 | "The OS updates the segment's size register, and the library carries on. Or the OS says no: there's no physical memory left, or this process already has too much." | The table's Heap Size cell 3K → 4K; PHYS's heap region grows down a little into the free region below (address "37KB" not shown). A green `tick_mark` next to `malloc(…)` (out: #7); a DIM alternative tag "or: no" with an `x_mark` flashes under it (in-and-out). |
| 6 | "sbrk! The thing you told me never to call myself." | Student → curious. |
| 7 | "The very same. Now you see what it really does: it moves a segment's bounds." | Professor → happy. The Heap Size cell `Indicate`s; then table, label, PCB cards, chips, arrow and tick `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Table + "segment registers (MMU)" label | #1 | #7 | `FadeOut` |
| PCB cards A, B | #1 | #7 | `FadeOut` |
| Value copies | #2, #3 | same row | fade into their targets |
| Mint blocks in PHYS | #3 | #3 | `FadeOut` |
| `malloc(…)` chip + arrow | #4 | #7 | `FadeOut` |
| `sbrk(1K)` chip | #4 | #5 | fades into the OS region |
| Tick | #5 | #7 | `FadeOut` |
| "or: no" tag | #5 | #5 | in-and-out |

**Characters:** Student excited → curious; Professor explaining → happy.
**Bridge:** "use main memory more effectively" → "So that's the hardware. What new work falls on the OS?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); PHYS (heap grown to 4K, "26KB") at (4.0, 0.35).
**Implementation notes:** callback to 14's `sbrk`. PHYS's heap growth: `SegPhys64.grow_region("heap", kb=1)`.

### S13 — External fragmentation   (beats: B14, first half) · ~0:45
**Purpose:** variable-sized segments leave little holes; a 20KB request fails though 24KB are free.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); PHYS (heap grown to 4K, "26KB") at (4.0, 0.35).
**Layout:** Figure 16.6 (left): `FragColumn` (1.4 × 4.4, to scale, 8KB = 0.55) centered (−1.4, 0.2) (y −2.0…2.4), addresses every 8KB on its left (font 13). Not compacted: OS 0–8 (`KERNEL_COLOR`), free 8–16, A 16–32 (coral), free 32–40, B 40–48 (mint), free 48–56, C 56–64 (gold). Free blocks hatched. Request block D (blue-violet `PROCESS_COLORS[3]`, 1.4 × 1.375, "20KB") at (2.4, 0.9). Counter "free: 8 + 8 + 8 = 24KB" (font 22) at (2.4, −0.8).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The third job is the hardest: managing free space. Before, every address space was the same size, so memory was a row of identical slots." | PHYS `FadeOut`. Episode 15's `physical_64kb(("OS","A","B","C"))` (four equal slots) `FadeIn` at (−1.4, 0.2) (out: #2). |
| 2 | "Now every process has several segments, and each might be a different size." | The four-slot column `Transform`s into the FragColumn (stays → hand-off), blocks resizing to their places. |
| 3 | "Run for a while, and physical memory fills with little holes of free space. Here: sixty-four kilobytes, the OS in the first eight, three allocated segments, and twenty-four kilobytes free, in three chunks." | The three holes `Indicate` one by one; the counter writes term by term (out: S14 #1). |
| 4 | "A process asks for a twenty-kilobyte segment." | D `FadeIn` at (2.4, 0.9) (out: S14 #4 drops in). |
| 5 | "There are twenty-four free! Give it twenty!" | Student → frustrated. |
| 6 | "Not contiguous. No single hole is big enough, so the request fails. That's external fragmentation: free memory chopped into pieces too small to use." | D hops next to each hole in turn (right side of the column), shown against it: too tall, red `x_mark` at each (each x in-and-out), then returns to (2.4, 0.9). Term unveil: *external fragmentation* (on the term). |
| 7 | "Internal fragmentation wasted space inside an allocation. This wastes space between them." | The three holes pulse DIM → red outline and back. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| PHYS | S03 | #1 | `FadeOut` |
| Four-slot column | #1 | #2 | `Transform` into FragColumn |
| FragColumn | #2 | stays → hand-off | — |
| Counter | #3 | stays → hand-off | — |
| D (20KB) | #4 | stays → hand-off | — |
| x marks | #6 | #6 | in-and-out |
| Docked "external fragmentation" | #6 | + 2 s | fades by itself |

**Characters:** Student curious → frustrated; Professor happy → (neutral).
**Bridge:** "it moves a segment's bounds" → "The third job is the hardest: managing free space."
**Ends with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor neutral); FragColumn (not compacted) at (−1.4, 0.2); counter at (2.4, −0.8); D at (2.4, 0.9).

### S14 — Compaction, and a thousand algorithms   (beats: B14, second half) · ~0:50
**Purpose:** compaction fixes it at a high cost; free-list algorithms only minimize external fragmentation.
**Starts with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor neutral); FragColumn (not compacted) at (−1.4, 0.2); counter at (2.4, −0.8); D at (2.4, 0.9).
**Layout:** as S13. Base tags (font 14, mono) right of A, B, C blocks during compaction. Algorithm chips column at (2.6, y = 1.2 / 0.5 / −0.2 / −0.9). Tip card (width 5.0) centered (2.0, 0.3).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "One fix is compaction. Stop the processes, copy their segments into one contiguous region, update their segment registers. Now there's one big free extent." | Professor → explaining. Term note: *compaction*. Counter `FadeOut`. Base tags "16K", "40K", "56K" appear right of A, B, C (out: #2); the blocks slide up (A 16→8, B 40→24, C 56→32) as their tags tick to "8K", "24K", "32K"; the holes merge into one hatched 40–64 block. Small label "compacted" (DIM, 16) under the column (out: #4). |
| 2 | "But copying is memory-intensive and burns processor time." | Professor → worried. Tags `FadeOut`. A `stopwatch` icon (0.6) at (2.4, −0.8), in the counter's place, its hand spinning (out: #3). |
| 3 | "And, ironically, packed segments have no room to grow." | Stopwatch `FadeOut`. B's block tries to grow down 0.15 and bumps C (red flash on the seam), springs back. |
| 4 | "The other fix is a smarter free-list algorithm: best-fit, worst-fit, first-fit, the buddy algorithm, literally hundreds of them." | D drops into the 40–60 part of the merged hole and settles; then D and "compacted" `FadeOut` and the column `Transform`s back to the not-compacted layout (stays → hand-off). Four chips write in the chip column: "best-fit", "worst-fit", "first-fit", "buddy" (out: #5). |
| 5 | "No matter how smart, external fragmentation still exists. A good algorithm only minimizes it. As the book puts it: if a thousand solutions exist, no great one does." | Chips `FadeOut`. Tip card slides in (title "TIP", body "If 1000 solutions exist, no great one does.") (out: #6). |
| 6 | (pause 0.8 s) | Tip card `slide_out`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Counter | S13 #3 | #1 | `FadeOut` |
| Docked "compaction" | #1 | + 2 s | fades by itself |
| Base tags | #1 | #2 | `FadeOut` |
| "compacted" label | #1 | #4 | `FadeOut` |
| Stopwatch | #2 | #3 | `FadeOut` |
| D | S13 #4 | #4 | drops in, then `FadeOut` |
| FragColumn | S13 | stays → hand-off (back to not-compacted in #4) | — |
| Algorithm chips ×4 | #4 | #5 | `FadeOut` |
| Tip card | #5 | #6 | `slide_out` |

**Characters:** Student frustrated; Professor neutral → explaining → worried.
**Bridge:** "This wastes space between them" → the Professor: "One fix is compaction."
**Ends with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor worried); FragColumn (not compacted) at (−1.4, 0.2).
**Implementation notes:** Figure 16.6 (right) for the compacted state. In #4: D drops into the merged hole first (0.8 s, showing the request now succeeds), then D fades and the column un-compacts as the chips come in — the next scenes reuse the fragmented picture.

### S15 — The big picture   (beats: B15) · ~0:45
**Purpose:** segmentation's wins (sparse address spaces, fast, sharing) and its two problems.
**Starts with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor worried); FragColumn (not compacted) at (−1.4, 0.2).
**Layout:** `IllusionSplit` vertical: titles at y = 2.25, "what the process sees" (left) / "what really happens" (right). Left: VSEG (A) at (−3.4, 0.2). Right: PHYS at (3.0, 0.2) (A's 3 regions filled). Later two problem panels: left (−2.6, 0.2) a mini FragColumn (scale 0.5) with caption "external fragmentation"; right (2.6, 0.2) a tall heap block (0.9 × 2.4) with 3 of 12 cells lit and the rest hatched, caption "sparse heap: all of it in memory".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Step back. Segmentation generalizes base and bounds. It supports sparse address spaces, because the gap between the segments never touches physical memory." | FragColumn `FadeOut`. The split `draw`s: titles + divider (out: #3); VSEG and PHYS `FadeIn`; three dashed mapping arrows from each VSEG segment to its PHYS region (out: #3). |
| 2 | "It's fast: the arithmetic is easy and well suited to hardware. And it brings a fringe benefit: code sharing." | A small "+" adder glyph and a tiny `Padlock` (open, green) appear on the divider at y 0.8 and −0.4 (out: #3). |
| 3 | "But two problems remain. First, external fragmentation: variable-sized segments chop free memory into odd-sized pieces." | Split, arrows, glyphs, VSEG, PHYS `FadeOut`. Left problem panel `FadeIn` (out: #6). |
| 4 | "Second, and maybe worse, it still isn't flexible enough. A big heap that's only sparsely used is still one segment, and the whole segment must be in memory." | Right problem panel `FadeIn` (out: #6); its hatched cells `Indicate`. |
| 5 | "So we fixed the hole between the segments, but not the holes inside them." | Student → sad. |
| 6 | "Exactly. If the program doesn't use memory the way the segments expect, segmentation doesn't work very well." | Professor → thinking. Both panels `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| FragColumn | S13 | #1 | `FadeOut` |
| Split titles + divider | #1 | #3 | `FadeOut` |
| VSEG, PHYS, mapping arrows | #1 | #3 | `FadeOut` |
| Adder glyph, padlock | #2 | #3 | `FadeOut` |
| Problem panels ×2 | #3, #4 | #6 | `FadeOut` |

**Characters:** Student frustrated → sad; Professor worried → thinking.
**Bridge:** "if a thousand solutions exist, no great one does" → "Step back."
**Ends with:** badge; crux strip; hosts in corner mode (Student sad, Professor thinking); empty center.

### S16 — Recap   (beats: B16) · ~0:30
**Purpose:** four takeaways.
**Starts with:** badge; crux strip; hosts in corner mode (Student sad, Professor thinking); empty center.
**Layout:** header "Recap" (34, VIRT) at (−3.6, 2.2); four lines (font 24) left-aligned at x = −5.0, y = 1.3 / 0.4 / −0.5 / −1.4; icons at x = 4.0 on the same rows.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, today:" | Crux strip `FadeOut`. Header `Write`s (out: S17 #1). Hosts → neutral. |
| 2 | "Segmentation: one base and bounds per segment, so only the used parts of an address space take physical memory." | Line 1 "1. One base/bounds per segment" + icon: three small blocks (out: S17 #1). |
| 3 | "Translation: the top bits pick the segment, the rest is the offset; check the offset against the bounds, add the base. The stack uses a negative offset." | Line 2 "2. Top bits: segment · rest: offset" + icon: a 14-cell mini bit strip (out: S17 #1). |
| 4 | "Extra bits: grows-positive for the stack, protection bits for sharing code." | Line 3 "3. Grows +? and protection bits" + icon: `Padlock` (out: S17 #1). |
| 5 | "The OS saves segment registers at a context switch, grows segments with sbrk, and fights external fragmentation." | Line 4 "4. OS: switch, sbrk, free space" + icon: mini fragmented column (out: S17 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux strip | S02 | #1 | `FadeOut` |
| Header, lines ×4, icons ×4 | #1–#5 | S17 #1 | `FadeOut` |

**Characters:** both neutral.
**Bridge:** "segmentation doesn't work very well" → "So, today:".
**Ends with:** badge; hosts in corner mode (both neutral); recap header, four lines, four icons.

### S17 — Teaser: the little holes   (beats: B17) · ~0:25
**Purpose:** hook into 17: managing free space.
**Starts with:** badge; hosts in corner mode (both neutral); recap header, four lines, four icons.
**Layout:** dialogue mode. FragColumn (not compacted, scale 0.55, no addresses) at (0, 1.3) (y ≈ 0.1…2.5).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Those little holes. Best-fit, first-fit, buddy... how do they actually decide where a segment goes?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. FragColumn `FadeIn` (out: #3). |
| 2 | "That's a problem the OS shares with every malloc library. Keeping track of free space, splitting it, merging it back." | Professor → happy. A dotted free-list arrow chain threads the three holes, from a "head" dot left of the column (out: #3). |
| 3 | "Next time: free-space management." | Professor → proud. Column, chain, hosts, badge `FadeOut`. End card: `VIRT` dot + "Next: 17 · Free-Space Management" (stays, episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S16 | #1 | `FadeOut` |
| FragColumn | #1 | #3 | `FadeOut` |
| Free-list chain | #2 | #3 | `FadeOut` |
| Hosts, badge | S01 | #3 | `FadeOut` |
| End card | #3 | stays (episode end) | — |

**Characters:** Student curious; Professor happy → proud.
**Bridge:** the recap's "fights external fragmentation" → the Student: "Those little holes."
**Ends with:** end card alone ("Next: 17 · Free-Space Management").

## New assets needed
All in **`ostep_lib/props/p16_segments.py`** (owner 16; segmentation-specific names, nothing shared edited):
- `SegAddressSpace(owner_color, addresses=True, width=1.0, height=3.6)`: Figure 16.1 as a not-to-scale segmented column
  (code 0–2, free 2–4, heap 4–7, free 7–14 with break mark, stack 14–16), AS16 shades, hatched free, owner frame; address labels
  0KB/2KB/4KB/7KB/14KB/16KB. Parts `code`, `heap`, `stack`, `frees`, `frame`, `addr(label)`, `region(name)`.
- `SegPhys64(width=1.2, height=4.2, filled=True)`: Figure 16.2's 64KB column with a piecewise KB→y map (`kb_y(kb)`); regions
  OS / free / stack / free / code / heap / free; `fill_region(name)`, `region(name)`, `add_address(label)`, `block_at(kb0, kb1, color)`,
  `grow_region("heap", kb)`.
- `SegmentTable(rows, columns)`: header + rows, colored row swatches; `fill_row(i, values)`, `highlight_row(i)`, `unhighlight()`,
  `cell(i, col)`, `add_codes(codes)`, `add_column(name, values, width)` (animations that widen and re-centre the table).
- `SegAddressBits(n=14, seg_bits=2)`: bit strip with bit numbers, segment / offset brackets; `write_bits(str, groups)`, `clear_bits()`,
  `seg_cells`, `off_cells`.
- `FragColumn(blocks, total_kb=64, unit_kb=8, width=1.4, height=4.4)`: to-scale column with labelled allocated blocks and hatched holes;
  `compact()` / `uncompact()` animations, `hole(i)`, `block(name)`.
- Reused: AS16 (p13), `MMU`, `AddressChip`, `physical_64kb` (p15), `CodeWalker` (p05), `Terminal` (ov), `PCBCard` (p04), `Padlock` (p07),
  `IllusionSplit`, `AsideCard`, `TipCard`, `bolt_glyph`, `stopwatch`, `tick_mark`, `x_mark`, `hatch_rect`.

## Open questions
- **Not to scale:** the virtual and physical columns are not to scale (as AS16 already is); only the fragmentation column (S13–S14) is to scale.
- **Figure 16.6 chunk positions:** chosen as holes at 8–16, 32–40, 48–56 (three 8KB chunks), allocations A 16–32, B 40–48, C 56–64; compacted A 8–24, B 24–32, C 32–40.
- **B's segment values in S12** (16K/2K, 20K/3K, 60K/2K) are invented for the context-switch demo; the book gives none.
- **Pseudocode abbreviations** (`VA`, `Seg`) in S08 to fit the screen.
- **Script changes from bridges:** B04, B07, B10, B11 gained a bridge clause (applied to the script).
