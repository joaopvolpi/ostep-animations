# 20 — Paging: Smaller Tables · Scene breakdown
> Script: Ostep/Scripts/20-vm-smalltables.md · Scenes: 23 · Est. duration: ~18:00 (draft render)

## Visual overview
- **Core visual: the page table as a physical object that we cut up.** It starts as episode 18's
  linear page table (a tall column of PTE rows, indexed by VPN), with invalid rows dimmed grey. Every
  solution in the episode is a way of *not storing the grey rows*: bigger pages shrink the column
  (S04), the hybrid gives each segment a short column of its own (S07–S08), and the multi-level table
  cuts the column into page-sized pieces, throws away the all-grey pieces and puts a **page directory**
  on top (S10–S16). The same three-table picture (directory + two pieces, Figures 20.3 and 20.5) is the
  episode's anchor.
- **"The bill."** The crux asks what inefficiencies each idea brings. A small **bill card** (a receipt)
  slides in at the right whenever a cost is named (S04, S09, S13), listing the costs so far (older lines
  dim), and slides out at the end of that scene. It's never persistent.
- **Address bars.** Every address is a row of bit cells with braces (episode 18 style): 32-bit
  (S01, S04, S08), 14-bit (S14–S16), 30-bit (S17). The VPN braces split into colored index fields:
  **PD index = `VIRT` orange**, **PT index = `USER_COLOR` light blue**, offset = `DIM`. The matching
  table (directory / page of PTEs) is outlined in the same color when indexed.
- **One world at a time.** Each scene clears what it built unless the next scene's first row uses it.
- **Key terms (Term unveil): *page directory* (S10 #5), *multi-level page table* (S10 #8),
  *time-space trade-off* (S13 #3), *inverted page table* (S19 #3).** Term notes: *hybrid* (S07),
  *PDE* (S11), *level of indirection* (S12), *page-directory index* (S15), *page-table index* (S15),
  *kernel virtual memory* (S20). Spoken only (taught earlier): linear page table, PTE, PFN, VPN, valid
  bit, internal / external fragmentation, TLB.
- **Crux:** S02, read aloud, docks at y = 3.0, stays to S21 #4.

### Persistent assignments
| Thing | Look / place |
|---|---|
| Section badge | `SectionBadge("20 · Smaller Page Tables", VIRT)` at (−6.6, 3.6), S01 → S23 #4. |
| Hosts | dialogue mode in S01 and S23; corner mode S02–S22. |
| Linear page table | episode 18's page-table prop (`p18_paging.py`): rows of PTE fields, invalid rows `DIM` grey, VPN index labels on its left. |
| Page directory | p20 `PageDirectory`: same row look as the page table but with fields `valid │ PFN`, an orange (`VIRT`) frame, header "Page Directory", optional "PDBR" cell above. |
| Page of PTEs | p20 `PTEPage`: a page-sized chunk of the p18 page table (16 or 4 rows) with a light-blue frame and a header "PT @ PFN n". |
| Address bar | p18 VPN │ offset address bar (bit cells + braces); p20 `split_field` splits the VPN brace into PD / PT index braces. |
| Segment colors | code / heap / stack use AS16's region colors (p13). |
| Bill card | p20 `BillCard`: 2.3 × 1.9 receipt (zig-zag bottom edge, header "THE BILL", lines font 18) at (5.0, 1.15); slides in from the right. |
| Physical memory | plain `Memory` columns / frame grids, `MEM_COLOR`. |
| Processes (S19) | A coral, B mint, C gold (`PROCESS_COLORS[0..2]`), as in 13–19. |

- Props used: p18 page table / address bar / PTE rows, p15 `AddressChip`, `MMU` style, p13 AS16 colors, `Memory`, `Disk`,
  `AsideCard`, `TipCard`, `CruxCard`, `TermHighlight`, `SectionBadge`, `bolt_glyph`, `magnifier_icon`, `ep_tag`, `hatch_rect`,
  `tick_mark`, `x_mark`, p09 `Seesaw`; new p20 props listed under "New assets needed".

## Scenes

### S01 — Four megabytes of nothing   (beats: B01) · ~0:45
**Purpose:** a linear page table is 4MB per process; a hundred processes waste hundreds of MB.
**Starts with:** empty (cut from 19's end card "Next: 20 · Advanced Page Tables").
**Layout:** dialogue mode (hosts at (±2.6, −1.2), scale 1). 32-bit address bar (32 cells, width 6.4) at (0, 2.0), braces below it
(labels at y 1.45). Formula (font 30) at (0, 0.85). Tall linear-table column (0.8 wide, from y 1.2 down to y −3.4, ending in a "⋮"
fade) at (−5.2, −1.1). Fan of five table outlines at (5.2, −0.4) with a "×100" tag above and a red readout below.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Paging is great. Fixed-size pages, no external fragmentation, any page can go anywhere. And now the TLB makes it fast." | Badge `Write`s, hosts `FadeIn` in dialogue mode (stay → hand-off). Student → excited, Professor neutral. |
| 2 | "It is great. But let's redo the arithmetic from two episodes ago. A thirty-two bit address space. Four-kilobyte pages. That's about one million virtual pages." | Professor → thinking. The address bar writes (out: #7); braces "VPN · 20 bits" and "offset · 12 bits" grow under it (out: #7). Text "2²⁰ ≈ 1 million pages" writes at the formula spot (out: #4, transformed). |
| 3 | "One million entries in the page table." | Student → curious. The tall column grows down from the top at the left, rows flickering past, label "2²⁰ PTEs" above it (out: #7). |
| 4 | "Four bytes per entry. So the page table of a single process is four megabytes." | Professor → explaining. The text `TransformMatchingTex`es into "2²⁰ × 4 B = 4 MB" (out: #7); a red "4 MB" tag lands on the column (out: #7). |
| 5 | "Per process?" | Student → surprised. |
| 6 | "Per process. Run a hundred processes, which is not unusual on a modern system, and you've spent hundreds of megabytes of memory just on page tables. Before a single byte of anyone's actual data." | Professor → worried. Five outlines fan out at the right (`LaggedStart`) with "×100" above (out: #7); red readout "hundreds of MB" counts up under them (out: #7). |
| 7 | "Paging left us two problems. Last episode the TLB took care of the first one: speed. Today we tackle the second: page tables are too big. Megabytes of nothing." | Bar, braces, formula, column, tag, fan and readout `FadeOut`. Two tags write at (0, 1.5) and (0, 0.8): "too slow" with a green `tick_mark` and `ep_tag("TLB → Ep. 19")`, and "too big" in red; on "Megabytes of nothing" the "too big" tag pulses, then both `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge, hosts | #1 | stays → hand-off | — |
| Address bar + braces | #2 | #7 | `FadeOut` |
| Formula text | #2 (→ #4) | #7 | `FadeOut` |
| Tall column + label + "4 MB" tag | #3, #4 | #7 | `FadeOut` |
| Fan ×5, "×100", readout | #6 | #7 | `FadeOut` |
| "too slow" / "too big" tags (+ tick, ep tag) | #7 | #7 | `FadeOut` |

**Characters:** Student excited → curious → surprised; Professor neutral → thinking → explaining → worried.
**Bridge:** 19 ended "Megabytes of nothing… Next time we shrink them"; the Student opens by praising paging, and #7 echoes "Megabytes of nothing".
**Ends with:** badge; hosts in dialogue mode (Student surprised, Professor worried); empty center.
**Implementation notes:** the column must not cross the frame edge: stop at y −3.4 and fade its last rows. Process count is a fan of outlines, not 100 objects.

### S02 — The Crux   (beats: B02) · ~0:35
**Purpose:** pose the crux, including "what inefficiencies arise".
**Starts with:** badge; hosts in dialogue mode (Student surprised, Professor worried); empty center.
**Layout:** hosts glide to corner mode. Crux card (width 10) at (0, 0.4). Then an empty bill card at (0, 0.2) for row 3.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So here's what we need to figure out: How to make page tables smaller?" | Hosts glide to corner mode (`host_mode_anims`). The card writes (`say_crux`, lead "So here's what we need to figure out: {q}"). Student → curious. |
| 2 | "Simple array-based page tables are too big. What are the key ideas? What inefficiencies arise as a result?" | Subtitle fades in; the card docks to the strip (stays → hand-off). |
| 3 | "Notice that last question. Every trick we're about to see will cost us something. Keep an eye on the bill." | Professor → explaining. An empty bill card (header "THE BILL") pops at center (out: #3); on "the bill" it wiggles, then shrinks away (`FadeOut` scale 0.5) toward the right edge. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux card → strip | #1 | stays → hand-off (out S21 #4) | — |
| Empty bill card | #3 | #3 | `FadeOut` (shrink to the right) |

**Characters:** Student surprised → curious; Professor worried → explaining.
**Bridge:** "Megabytes of nothing" → "So here's what we need to figure out".
**Ends with:** badge; crux strip "How to make page tables smaller?"; hosts in corner mode (Student curious, Professor explaining); empty center.
**Implementation notes:** card question = "How to make page tables smaller?"; subtitle = "Simple array-based page tables are too big. What are the key ideas? What inefficiencies arise as a result?" (abridged from the book).

### S03 — Where the four megabytes go   (beats: B03) · ~0:40
**Purpose:** a linear table has one fixed entry per virtual page, used or not.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** p18 linear page table, 16 rows (row height 0.25), fields `PFN │ valid │ prot`, at (−0.6, −0.1) (y −2.1…1.9), VPN labels 0…15
on its left. A 16-page address-space column (0.9 wide, same row height, aligned row for row) at (2.6, −0.1): code rows 0–1, heap 4–5,
stack 14–15 colored; the rest hatched free. "VPN" header above the labels, "virtual pages" header above the column (font 20, y 2.15).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Before we fix it, let's be sure we understand the problem. Understand the problem first, and the solution often follows by itself." | Professor → thinking. The table (empty fields) and the address-space column `FadeIn` with their headers (out: #4). |
| 2 | "A linear page table is just an array. Entry zero describes virtual page zero, entry one describes virtual page one, all the way up to the last virtual page." | A highlight bar sweeps down the table row by row; thin guide lines flash from each table row to the matching page (in-and-out, each fades as the bar moves on). |
| 3 | "Every virtual page gets an entry, used or not. The array has to exist in full, for every process, the moment the process exists." | The rows next to hatched pages turn `DIM` grey (invalid); the whole table `Indicate`s. |
| 4 | "Even for pages the program never touches?" / "Even those. Hold that thought. It's the whole episode." | Student → frustrated, then Professor → explaining. The grey rows pulse once; then table, column, headers `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Linear table (16 rows) + VPN labels | #1 | #4 | `FadeOut` |
| Address-space column + headers | #1 | #4 | `FadeOut` |
| Highlight bar, guide lines | #2 | #2 | `FadeOut` as the sweep passes |

**Characters:** Student curious → frustrated; Professor explaining → thinking → explaining.
**Bridge:** "Keep an eye on the bill" → "Before we fix it, let's be sure we understand the problem."
**Ends with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor explaining); empty center.

### S04 — Simple fix: bigger pages   (beats: B04, first part) · ~1:00
**Purpose:** 16KB pages → 18-bit VPN → 1MB table (÷4), but internal fragmentation.
**Starts with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor explaining); empty center.
**Layout:** 32-bit address bar (width 7.2) at (−0.8, 1.9), braces below (labels at y 1.35). Table column (0.8 wide, 3.0 tall) at (−3.6, −0.6)
with a label under it. Three big page frames (1.1 × 1.5) at x = 0.0, 1.3, 2.6, y = −0.5. Bill card at (5.0, 1.15). Small-pages tag (font 20) at (−0.6, −2.3).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Easy. Fewer pages means fewer entries. Make the pages bigger!" | Student → excited. The bar `FadeIn` with braces "VPN · 20" / "offset · 12" (out: #9); the column with "2²⁰ PTEs · 4 MB" (out: #9). |
| 2 | "Let's try it. Same thirty-two bit space, but sixteen-kilobyte pages. The offset grows to fourteen bits, the VPN shrinks to eighteen bits." | Professor → happy. The VPN│offset divider slides two cells left; the brace labels retext to "VPN · 18" / "offset · 14". |
| 3 | "Two to the eighteen entries, four bytes each: one megabyte per page table." | The column shrinks to a quarter of its height (anchored at the top); label → "2¹⁸ PTEs · 1 MB". |
| 4 | "Four times smaller!" | Student → excited. A green "÷ 4" tag pops beside the column (out: #9). |
| 5 | "Exactly as much as the page grew. Pages four times bigger, table four times smaller. But here's the bill." | Professor → explaining. Bar, column and tag dim to 0.4. |
| 6 | "Programs allocate pages, and then use only little bits and pieces of each one. With big pages, each page holds more space nobody uses." | The three frames `FadeIn` (out: #9); in each, a small used sliver fills at the top and the rest hatches (`hatch_rect`). |
| 7 | "That's our old enemy from episode fifteen, internal fragmentation: waste inside the unit of allocation. Memory fills up with half-empty big pages." | A `DIM` label "unused inside each page" writes under the frames (out: #9). The bill card slides in from the right with line 1 "bigger pages → internal fragmentation" (out: #9). |
| 8 | "That's why most systems stick to small pages in the common case: four kilobytes on x86, eight on SPARC." | The tag "4 KB (x86) · 8 KB (SPARC)" writes at (−0.6, −2.3) (out: #9). |
| 9 | (pause 0.6 s) | Bar, braces, column, labels, frames, tag and bill card `FadeOut` (the bill slides out right). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Address bar + braces | #1 | #9 | `FadeOut` |
| Table column + label | #1 | #9 | `FadeOut` |
| "÷ 4" tag | #4 | #9 | `FadeOut` |
| Big frames ×3 (+ hatch) | #6 | #9 | `FadeOut` |
| "unused inside each page" | #7 | #9 | `FadeOut` |
| Bill card | #7 | #9 | slide out right |
| Small-pages tag | #8 | #9 | `FadeOut` |

**Characters:** Student frustrated → excited; Professor explaining → happy → explaining.
**Bridge:** "Hold that thought. It's the whole episode." → the Student's naive fix "Make the pages bigger!"
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor explaining); empty center.

### S05 — Aside: multiple page sizes   (beats: B04, end) · ~0:30
**Purpose:** mixed page sizes exist to reduce TLB pressure, not table size; bigger pages are not the answer.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor explaining); empty center.
**Layout:** `AsideCard` (width 7.4) at (0, 1.1). Below it a mini diagram at y −1.0: a "TLB entry" pill at (−2.2, −1.0), an arrow to a big
rectangle "one 4 MB page" (2.6 × 1.0) at (1.0, −1.0) holding a small "DB table" chip.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "A quick aside. Many processors do support several page sizes, say a few four-megabyte pages next to the four-kilobyte ones." | The aside card slides in: title "ASIDE: MULTIPLE PAGE SIZES", body "A few 4 MB pages next to the 4 KB ones." (out: #3). |
| 2 | "But the reason is not to shrink page tables. It's to let a big, busy data structure fit under a single TLB entry, and so suffer fewer TLB misses. Databases love this." | The card body gains a second line "Goal: fewer TLB misses, not smaller tables." The mini diagram builds left to right (out: #3). |
| 3 | "So bigger pages are not the answer. Our problem won't be solved so simply, alas." | Professor → worried. The card slides out; the diagram `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Aside card | #1 | #3 | `slide_out` |
| Mini diagram (pill, arrow, big page, chip) | #2 | #3 | `FadeOut` |

**Characters:** Student excited; Professor explaining → worried.
**Bridge:** "four kilobytes on x86, eight on SPARC" → "A quick aside. Many processors do support several page sizes".
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); empty center.

### S06 — A table full of zeros   (beats: B05) · ~1:00
**Purpose:** Figures 20.1/20.2: in a 16-page space, 12 of 16 PTEs are invalid.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor worried); empty center.
**Layout:** address-space column, 16 pages (0.9 × 4.0, row h 0.25) at (−4.0, 0.0) (y −2.0…2.0): VPN labels 0–15 (font 14) on its left,
region labels "code", "heap", "stack" (font 18) left of the VPN labels at x −5.4. Physical memory: 32 frames
(0.7 × 4.0, frame h 0.125) at (−1.2, 0.0), only frames 4, 10, 23, 28 labelled (font 12) on its right. Page table (p18, 16 rows, fields
`PFN │ valid │ prot`, 2.6 wide) at (2.6, 0.0), VPN labels on its left at x 1.1, header "page table" above (y 2.25).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So let's look harder at what's actually inside a page table. Take a tiny example: a sixteen-kilobyte address space with one-kilobyte pages. That's sixteen virtual pages." | The address-space column `FadeIn` with VPN labels (stays → hand-off). |
| 2 | "The code uses virtual page zero, mapped to physical page ten." | The physical column `FadeIn` (out: #8). Page 0 fills in the code color with label "code" (stays → hand-off); arrow 0 → frame 10 (out: #8), frame 10 fills. |
| 3 | "The heap uses page four, mapped to twenty-three." | Page 4 fills (heap color, label "heap", stays); arrow 4 → 23 (out: #8). |
| 4 | "The stack uses the last two pages, fourteen and fifteen, mapped to twenty-eight and four." | Pages 14–15 fill (stack color, label "stack", stays); arrows 14 → 28, 15 → 4 (out: #8). The other 12 pages hatch. |
| 5 | "Now the page table. Four valid entries." | The table writes (stays → hand-off): rows 0, 4, 14, 15 = `10 1 r-x`, `23 1 rw-`, `28 1 rw-`, `4 1 rw-`; these rows glow briefly. |
| 6 | "And twelve invalid ones, valid bit zero, describing pages nobody uses." | The other 12 rows write as `— 0 —` in `DIM` grey. A brace "12 invalid" on the table's right (out: #8). |
| 7 | "Three quarters of the table is about nothing." | Student → sad. |
| 8 | "And this is a tiny sixteen-kilobyte address space. Imagine a thirty-two bit one, and all the wasted entries in there. Actually, don't imagine it. It's far too gruesome." | Professor → worried. The brace, the arrows and the physical column `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Address-space column + VPN labels + region labels | #1–#4 | stays → hand-off (out S08 #1) | — |
| Physical column (32 frames) | #2 | #8 | `FadeOut` |
| Mapping arrows ×4 | #2–#4 | #8 | `FadeOut` |
| Page table (16 rows) | #5, #6 | stays → hand-off (out S07 #5) | — |
| "12 invalid" brace | #6 | #8 | `FadeOut` |

**Characters:** Student excited → sad; Professor worried.
**Bridge:** "Our problem won't be solved so simply, alas." → "So let's look harder at what's actually inside a page table."
**Ends with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); address-space column (16 pages, code/heap/stack filled, rest hatched, labels) at (−4.0, 0.0); page table (16 rows, 4 valid, 12 grey) at (2.6, 0.0).
**Implementation notes:** Figures 20.1 and 20.2. Use the p18 page table for the table.

### S07 — Hybrid: one table per segment   (beats: B06) · ~1:00
**Purpose:** combine paging and segmentation: one page table per segment, no table for the gap.
**Starts with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); address-space column at (−4.0, 0.0); page table (16 rows) at (2.6, 0.0).
**Layout:** tip card (width 4.4) at (−1.1, 1.1) between column and table. Tag "Multics · Jack Dennis" (font 20) at (−1.1, 1.1). Per-segment
tables (p20 `SegmentTables`) replace the big table: "code PT" (1 row) at (2.6, 1.5), "heap PT" (1 row) at (2.6, 0.4), "stack PT" (2 rows)
at (2.6, −0.9), each framed in its segment color with the label on its left.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Most of those invalid entries sit in one place: the big gap between the heap and the stack. We've met that gap before." | Pages 5–13 of the column and table rows 5–13 get a `DIM` dashed outline (`Create`) (out: #5). |
| 2 | "Segmentation! It never stored the gap at all." | Student → curious. The code, heap and stack pages slide 0.3 left out of the column and get segment-colored frames (stay → hand-off). |
| 3 | "Right. When you have two good but different ideas, always see whether you can combine them into something with the best of both. That's a hybrid. Why eat just chocolate or just peanut butter, when you can have a peanut butter cup?" | Professor → proud. Term note: *hybrid* (on "hybrid"). The tip card slides in: "TIP: USE HYBRIDS" / "Two good, opposing ideas? Combine them." (out: #4). |
| 4 | "Years ago, Jack Dennis had exactly this idea while building the Multics system: combine paging and segmentation to cut the memory cost of page tables." | Tip card slides out. Tag "Multics · Jack Dennis" `FadeIn` (out: #5). |
| 5 | "Instead of one page table for the whole address space, have one page table *per segment*. Here: three of them, for code, heap and stack." | Tag and dashed outlines `FadeOut`. The big table splits: rows 0, 4 and 14–15 `ReplacementTransform` into the three segment tables; the 12 grey rows shrink and `FadeOut`. The gap pages in the column `Indicate` with no table beside them. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Dashed gap outlines | #1 | #5 | `FadeOut` |
| Segment frames on the column | #2 | stays → hand-off (out S08 #1 with the column) | — |
| Tip card | #3 | #4 | `slide_out` |
| Docked term "hybrid" | #3 | + 2 s | fades by itself |
| Multics tag | #4 | #5 | `FadeOut` |
| Big page table | S06 | #5 | `ReplacementTransform` / `FadeOut` (grey rows) |
| Segment tables ×3 | #5 | stays → hand-off | — |

**Characters:** Student sad → curious; Professor worried → proud.
**Bridge:** "It's far too gruesome." → "Most of those invalid entries sit in one place".
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); address-space column with segment frames at (−4.0, 0.0); segment tables code (2.6, 1.5), heap (2.6, 0.4), stack (2.6, −0.9).

### S08 — Base and bounds, re-hired   (beats: B07) · ~1:15
**Purpose:** in the hybrid, each segment's base holds its page table's address and bounds its length; SN bits pick the pair.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); address-space column with segment frames at (−4.0, 0.0); segment tables code (2.6, 1.5), heap (2.6, 0.4), stack (2.6, −0.9).
**Layout:** p20 `SegmentMMU` (3.6 × 2.2) at (−2.6, 0.9): three rows "code / heap / stack", each with a `base` cell and a `bounds` cell
(p15 MMU look). Segment tables move to x 2.9 and are rebuilt for the book's 32-bit example: code 3 rows (y 1.6), heap 2 rows (y 0.3),
stack 2 rows (y −0.9). Address bar (32-bit, width 5.2) at (−1.8, −1.15): `Seg 2 │ VPN 18 │ offset 12`, braces below (labels y −1.6).
Legend "01 code · 10 heap · 11 stack" (font 18) above the bar at (−1.8, −0.6). Formula `Base[SN] + VPN × sizeof(PTE)` (mono 22) at
(−1.0, −2.2).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "How does the hardware find those three tables? With the segment registers we already have, but with a new job." | Address-space column (with segment frames and labels) `FadeOut`. The MMU `FadeIn` (out: #8). The segment tables slide to x 2.9 and `Transform` to their new sizes (stay → hand-off). |
| 2 | "In segmentation, the base register said where the segment lived in physical memory. In the hybrid, it holds the physical address of *the page table* of that segment." | Each base cell gets a value; an arrow grows from each base cell to the top of its table (out: #8). |
| 3 | "And the bounds register says where that page table ends: how many valid pages the segment has." | Bounds cells fill: 3, 2, 2. |
| 4 | "If the code uses pages zero, one and two, its table has exactly three entries and its bounds is three. Go past it, and you get an exception." | Code bounds "3" `Indicate`s, brace "3" on the code table's right (out: #8). A small chip "code · VPN 4" (out: #4) slides at the code row and bounces off its bounds cell with a red flash and a tiny bolt, then `FadeOut`. |
| 5 | "Take a thirty-two bit address with four-kilobyte pages. The top two bits pick the segment: zero-one for code, one-zero for heap, one-one for the stack. The next bits are the VPN, then the offset." | Address bar with braces `FadeIn` (out: #8); the legend writes (out: #8). |
| 6 | "On a TLB miss, the hardware uses the segment bits to choose a base-and-bounds pair, and computes the address of the entry: the base of that segment, plus the VPN times the size of an entry." | The Seg cells show "10"; they glow and the heap row of the MMU lights. The formula writes (out: #8); the heap arrow pulses and the heap table's row 1 lights. |
| 7 | "That's the same formula as a linear page table!" | Student → curious. |
| 8 | "Almost character for character. The only change is that there are three base registers instead of one. And on a context switch, the OS must reload all three, to point at the new process's tables." | Professor → happy. The three base cells flicker to new values. Then MMU, arrows, brace, bar, legend and formula `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Address-space column (+ frames, labels) | S06/S07 | #1 | `FadeOut` |
| Segment MMU | #1 | #8 | `FadeOut` |
| Base → table arrows | #2 | #8 | `FadeOut` |
| Code-bounds brace | #4 | #8 | `FadeOut` |
| "VPN 4" chip + bolt | #4 | #4 | `FadeOut` |
| Address bar + braces, legend | #5 | #8 | `FadeOut` |
| Formula | #6 | #8 | `FadeOut` |
| Segment tables ×3 | S07 | stays → hand-off | — |

**Characters:** Student curious; Professor proud → happy.
**Bridge:** "one page table per segment… three of them" → "How does the hardware find those three tables?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); segment tables code (3 rows, 2.9, 1.6), heap (2 rows, 2.9, 0.3), stack (2 rows, 2.9, −0.9).
**Implementation notes:** the book's hybrid encoding: 00 unused, 01 code, 10 heap, 11 stack.

### S09 — The hybrid's bill   (beats: B08) · ~0:50
**Purpose:** the hybrid still needs rigid segments, and variable-length tables bring external fragmentation back.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); segment tables code (3 rows, 2.9, 1.6), heap (2 rows, 2.9, 0.3), stack (2 rows, 2.9, −0.9).
**Layout:** segment tables slide to x −3.4 (same heights). Physical memory column (1.1 × 4.0, eight page-sized frames of 0.5) at (1.6, 0.0):
frames 0, 2, 3, 5, 7 grey "used", holes at 1, 4, 6. Bill card at (5.0, 1.15).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Unallocated pages between stack and heap no longer take up space in a page table. A real saving. But look at the bill." | The tables slide to x −3.4. The bill card slides in with line 1 (dim) "bigger pages → internal fragmentation" (out: #6). |
| 2 | "First, we still need segmentation, and segmentation isn't as flexible as we'd like. It assumes a certain shape of address space." | Professor → thinking. The three tables `Indicate` one after the other. |
| 3 | "A large heap that's only sparsely used still gets a long page table full of invalid entries." | The heap table grows downward to 8 rows (the stack table slides down to y −1.7); 6 of its rows grey. Bill line 2 "hybrid → rigid segments". |
| 4 | "Second, external fragmentation is back. Memory is mostly managed in page-sized units, but page tables can now be any number of entries long." | The physical column `FadeIn` (out: #6). A copy of the code table (3 rows, 0.45 tall) flies into hole 1 and fits; a copy of the long heap table flies at hole 4, is too tall, bumps back with a red flash and `FadeOut`. |
| 5 | "Finding a free spot for each one is the old free-space problem of episode seventeen all over again." | Bill line 3 "hybrid → external fragmentation". `ep_tag("→ Ep. 17")` under the bill card (out: #6). |
| 6 | "So people kept looking." | Tables, the code-table copy, physical column, bill card and tag `FadeOut` (bill slides out right). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Segment tables ×3 | S07 | #6 | `FadeOut` |
| Bill card (lines 1–3) | #1 | #6 | slide out right |
| Physical column | #4 | #6 | `FadeOut` |
| Code-table copy (fitted) | #4 | #6 | `FadeOut` |
| Heap-table copy (bumped) | #4 | #4 | `FadeOut` |
| `ep_tag` | #5 | #6 | `FadeOut` |

**Characters:** Student curious; Professor happy → thinking.
**Bridge:** "the OS must reload all three" → "Unallocated pages between stack and heap no longer take up space… But look at the bill."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); empty center.

### S10 — Multi-level: don't allocate the empty parts   (beats: B09) · ~1:10
**Purpose:** Figure 20.3: chop the linear table into pages, drop the all-invalid pages, add a page directory.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); empty center.
**Layout:** Figure 20.3. Left: linear table (p18, 16 rows of 0.25, fields `valid │ prot │ PFN`) at (−3.8, −0.1) (y −2.1…1.9), values from the
book (rows 0–1 `1 rx 12/13`, row 3 `1 rw 100`, rows 14–15 `1 rw 86/15`, rest `0 – –`); dashed cut lines after rows 3, 7, 11, piece labels
"PFN 201…204" (font 14) on its right. Center: page directory (4 rows of 0.3, `valid │ PFN`) at (0.4, 1.1), "PDBR 200" cell above it at
(0.4, 2.0). Right: pieces "PT @ PFN 201" at (3.5, 1.2) and "PT @ PFN 204" at (3.5, −1.1) (4 rows each); "[not allocated]" tags (`DIM`,
font 18) at (3.5, 0.3) and (3.5, −0.25).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "A different approach doesn't rely on segments at all. It attacks the problem directly: how do we get rid of all those invalid entries, instead of keeping them all in memory?" | The linear table writes (out: #8); its invalid rows are grey. |
| 2 | "Here's the idea. Chop the linear page table into page-sized pieces." | Dashed cut lines `Create` across it, piece labels write (out: #8). |
| 3 | "Now, if an entire page of the page table holds nothing but invalid entries, don't allocate that page at all." | Pieces 202 and 203 flash red and get an `x_mark` each (out: #8). Copies of pieces 201 and 204 slide right to their places (stay → hand-off). |
| 4 | "But then how does the hardware know which pieces exist and where they are?" | Student → confused. |
| 5 | "With a new structure on top, a small table of contents for the page table. It's called the page directory." | Professor → explaining. The directory (rows `1 201`, `0 –`, `0 –`, `1 204`) and the PDBR cell `FadeIn` (stay → hand-off). Term unveil: *page directory* (on "page directory"). |
| 6 | "The page directory has one entry per page of the page table. Each entry says either 'this piece of the page table lives in this physical page'," | Arrows grow from directory rows 0 and 3 to the pieces 201 and 204 (stay → hand-off). |
| 7 | "or 'this whole piece holds no valid entries'." | Directory rows 1 and 2 `Indicate`; the two "[not allocated]" tags write (stay → hand-off, out S12 #1). |
| 8 | "The result is a tree, and so this is called a multi-level page table. It works so well that modern systems, x86 among them, use it." | The left linear table, cut lines, labels and `x_mark`s `FadeOut`. Term unveil: *multi-level page table* (on its words). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Linear table (left) | #1 | #8 | `FadeOut` |
| Cut lines + piece labels | #2 | #8 | `FadeOut` |
| `x_mark` ×2 | #3 | #8 | `FadeOut` |
| Pieces 201, 204 (right) | #3 | stays → hand-off | — |
| Directory + PDBR | #5 | stays → hand-off | — |
| Docked term "page directory" | #5 | + 2 s | fades by itself |
| Directory → piece arrows ×2 | #6 | stays → hand-off | — |
| "[not allocated]" tags ×2 | #7 | stays → hand-off (out S12 #1) | — |
| Docked term "multi-level page table" | #8 | + 2 s | fades by itself |

**Characters:** Student curious → confused; Professor thinking → explaining.
**Bridge:** "So people kept looking." → "A different approach doesn't rely on segments at all."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); directory (4 rows) at (0.4, 1.1) + "PDBR 200" at (0.4, 2.0); pieces "PT @ PFN 201" (3.5, 1.2) and "PT @ PFN 204" (3.5, −1.1); two arrows; two "[not allocated]" tags at (3.5, 0.3) and (3.5, −0.25).
**Implementation notes:** Figure 20.3. Two unveils in this scene, separated by rows #6–#7. Unveil the second term after the left table has faded, so the veil covers only the tree.

### S11 — The page directory entry   (beats: B10) · ~0:45
**Purpose:** a PDE = valid bit + PFN; valid means "at least one valid PTE in that page".
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); directory (4 rows) at (0.4, 1.1) + "PDBR 200" at (0.4, 2.0); pieces 201 (3.5, 1.2) and 204 (3.5, −1.1); two arrows; two "[not allocated]" tags.
**Layout:** an enlarged PDE callout (2.6 × 0.6, cells `valid │ PFN`) at (−3.2, −0.6), field labels "valid bit" and "PFN" under it (font 18),
connected to directory row 0 by a thin dashed leader.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Each entry in the directory is a page directory entry, a PDE. Minimally, it has a valid bit and a page frame number, just like a page table entry." | Term note: *PDE*. A copy of directory row 0 grows into the callout with its leader and field labels (out: #4). |
| 2 | "But its valid bit means something slightly different. A valid PDE says: at least one of the entries in the page it points to is valid." | The callout's "1" glows; the row-0 arrow pulses; the valid rows of piece 201 glow (rows 0, 1, 3). |
| 3 | "An invalid PDE says the whole page is empty, and the rest of the PDE means nothing." | Directory row 1 `Indicate`s; a ghost page of grey rows fades in behind the first "[not allocated]" tag and fades away again (in-and-out). |
| 4 | "So one invalid PDE replaces a whole page of zeros." | Student → excited. Callout, leader and labels `FadeOut`. |
| 5 | "That's the trick." | Professor → proud. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Docked term "PDE" | #1 | + 2 s | fades by itself |
| PDE callout + leader + labels | #1 | #4 | `FadeOut` |
| Ghost page | #3 | #3 | `FadeOut` |
| Tree (directory, PDBR, pieces, arrows, tags) | S10 | stays → hand-off | — |

**Characters:** Student confused → excited; Professor explaining → proud.
**Bridge:** "this is called a multi-level page table" → "Each entry in the directory is a page directory entry".
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); directory (4 rows) at (0.4, 1.1) + "PDBR 200" at (0.4, 2.0); pieces 201 (3.5, 1.2) and 204 (3.5, −1.1); two arrows; two "[not allocated]" tags.

### S12 — What we gain   (beats: B11) · ~0:50
**Purpose:** compact in proportion to use; every piece fits in a page; a level of indirection lets pieces live anywhere.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); directory (4 rows) at (0.4, 1.1) + "PDBR 200" at (0.4, 2.0); pieces 201 (3.5, 1.2) and 204 (3.5, −1.1); two arrows; two "[not allocated]" tags.
**Layout:** the tree (directory, PDBR, pieces, arrows) shrinks ×0.6 into the left half, centered (−3.4, 0.7). Physical memory as a 6 × 4
grid of frames (3.6 × 2.4) at (2.6, 0.4); frames 1, 3, 4, 8, 9, 13, 14, 19, 22 grey "used". Under the tree, two small bar rows at
(−3.4, −1.3) and (−3.4, −1.8): "linear: ■■■■" and "multi-level: ■■■" (squares drawn, font 18 labels).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Multi-level page tables have two clear advantages." | The "[not allocated]" tags `FadeOut`; the tree shrinks and slides left (out: #6). The frame grid `FadeIn` (out: #6). |
| 2 | "First, the table only takes space in proportion to the address space you're actually using. A sparse address space gets a compact table." | The two bar rows write (out: #6); the multi-level row's squares pulse green. |
| 3 | "Second, every piece of the table fits neatly inside one page. When the table needs to grow, the OS grabs the next free page." | Copies of the directory and the two pieces shrink into single frames and drop into scattered free frames (0, 11, 20) (out: #6). |
| 4 | "Compare that with a linear table, which must sit in physical memory as one contiguous block: finding four free megabytes in a row can be a real challenge." | A long slab "4 MB" (one grid row wide) drops toward the grid, finds no free row, bumps with a red flash and `FadeOut` (in-and-out). |
| 5 | "The directory adds a level of indirection: it points to the pieces, so the pieces can live anywhere in physical memory." | Term note: *level of indirection*. Curved arrows from the directory frame to the two piece frames inside the grid (out: #6). |
| 6 | (pause 0.6 s) | Tree, grid, frame copies, arrows and bar rows `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| "[not allocated]" tags | S10 | #1 | `FadeOut` |
| Tree (shrunk) | S10 | #6 | `FadeOut` |
| Frame grid | #1 | #6 | `FadeOut` |
| Bar rows | #2 | #6 | `FadeOut` |
| Frame copies ×3 | #3 | #6 | `FadeOut` |
| "4 MB" slab | #4 | #4 | `FadeOut` |
| Docked term "level of indirection" | #5 | + 2 s | fades by itself |
| Grid arrows | #5 | #6 | `FadeOut` |

**Characters:** Student excited; Professor proud.
**Bridge:** "That's the trick." → "Multi-level page tables have two clear advantages."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.

### S13 — The bill: a trade-off   (beats: B12) · ~0:55
**Purpose:** two loads per TLB miss and more complexity: a time-space trade-off.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.
**Layout:** two load rows at (−2.2, 1.7) and (−2.2, 0.9): "linear:" + one token `[load PTE]`; "multi-level:" + `[load PDE] [load PTE]`
(tokens 1.3 × 0.45, `MEM_COLOR` outline, font 18). `Seesaw` (p09, width 3.4) at (−1.4, −1.0), pans "space" (left) and "time" (right).
Bill card at (5.0, 1.15). Tip card (width 8) at (0, 0.3) for row 6.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So what does it cost? There's always a bill." | Student → curious. The bill card slides in with lines 1–3 dim (out: #6). |
| 2 | "Time. On a TLB miss, a linear table needs one memory load to fetch the entry. A two-level table needs two: one for the page directory entry, one for the page table entry itself." | Professor → explaining. The linear row writes, then the multi-level row, its tokens popping in one by one (out: #6). |
| 3 | "This is a small example of a time-space trade-off. We wanted smaller tables and we got them, but not for free." | The seesaw `FadeIn` level (out: #6), then tilts: "space" up, "time" down. Bill line 4 "multi-level → +1 load per TLB miss". Term unveil: *time-space trade-off* (on its words). |
| 4 | "If the TLB hits, nothing changes. When it misses, the miss costs more." | The extra `[load PDE]` token flashes red. |
| 5 | "The other cost is complexity. Whether hardware or OS handles the lookup, it is more involved than a simple array index. We accept more complexity to save valuable memory." | Bill line 5 "multi-level → complexity". |
| 6 | "But be wary of complexity you don't need: perfection is reached not when there's nothing left to add, but when there's nothing left to take away." | Load rows, seesaw and bill card `FadeOut` (bill slides out). The tip card slides in: "TIP: BE WARY OF COMPLEXITY" / "Perfection is attained not when there is no longer anything to add, but when there is no longer anything to take away. — Saint-Exupéry"; holds 1.5 s, slides out (in-and-out). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Bill card (lines 1–5) | #1 | #6 | slide out right |
| Load rows + tokens | #2 | #6 | `FadeOut` |
| Seesaw | #3 | #6 | `FadeOut` |
| Docked term "time-space trade-off" | #3 | + 2 s | fades by itself |
| Tip card | #6 | #6 | `slide_out` |

**Characters:** Student excited → curious; Professor proud → explaining.
**Bridge:** "the pieces can live anywhere in physical memory" → the Student: "So what does it cost? There's always a bill."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.

### S14 — A detailed example: setting up   (beats: B13) · ~0:55
**Purpose:** Figure 20.4: 16KB space, 64-byte pages, 8-bit VPN, 256 PTEs = 1KB = 16 pages of 16 PTEs.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** 14-bit address bar (14 cells of 0.4, numbered 13…0 under the cells, font 12) at (0, 1.9), braces *above* it ("VPN" over 13–6,
"offset" over 5–0; labels at y 2.35, font 20). Figure 20.4 column (13 rows of 0.24, 1.7 wide) at (−3.4, −0.4) (y −1.95…1.15): rows
`0000 0000` code, `0000 0001` code, `0000 0010` (free), `0000 0011` (free), `0000 0100` heap, `0000 0101` heap, `0000 0110` (free),
`0000 0111` (free), "… all free …", `1111 1100` (free), `1111 1101` (free), `1111 1110` stack, `1111 1111` stack; binary labels (mono 14) on
its left. Right: slab "linear PT · 256 × 4 B = 1 KB" (1.0 × 2.6) at (2.6, −0.3), later a 4 × 4 grid of tiles (each 0.7 × 0.55) at the same
place, caption "16 pages × 16 PTEs" (font 20) under it at (2.6, −2.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's make it concrete, with the book's numbers. A tiny address space of sixteen kilobytes, with sixty-four-byte pages." | The column frame and binary labels `FadeIn` (out: S15 #1). |
| 2 | "That's a fourteen-bit virtual address: eight bits of VPN, and six bits of offset." | The address bar writes, braces grow above it (stay → hand-off). |
| 3 | "Virtual pages zero and one hold code. Pages four and five, the heap. Pages two hundred fifty-four and two hundred fifty-five, the stack. Everything else is unused." | Rows fill in AS16 colors as named (code, heap, stack); the free rows hatch. |
| 4 | "A linear table would have two to the eight, two hundred fifty-six entries, four bytes each: one kilobyte." | The slab grows at the right with its label (out: #5, transformed). |
| 5 | "Chop it into sixty-four-byte pages, and you get sixteen pages of page table, each holding sixteen entries." | The slab `ReplacementTransform`s into the 4 × 4 tile grid (out: S15 #1); caption writes (out: S15 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Figure 20.4 column + labels | #1, #3 | S15 #1 | `FadeOut` |
| 14-bit bar + braces | #2 | stays → hand-off | — |
| Slab | #4 | #5 | `ReplacementTransform` into the grid |
| Tile grid + caption | #5 | S15 #1 | `FadeOut` |

**Characters:** Student curious; Professor explaining.
**Bridge:** "nothing left to take away" → "Let's make it concrete, with the book's numbers."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 14-bit bar + braces at (0, 1.9); Figure 20.4 column at (−3.4, −0.4); tile grid + caption at (2.6, −0.3).

### S15 — Two indexes from one VPN   (beats: B14) · ~1:00
**Purpose:** PD index = top 4 VPN bits; PT index = next 4; the two address formulas.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 14-bit bar + braces at (0, 1.9); Figure 20.4 column at (−3.4, −0.4); tile grid + caption at (2.6, −0.3).
**Layout:** under the bar, two index braces (labels at y 1.3, font 18): "Page Directory Index" (bits 13–10, `VIRT`) and "Page Table Index"
(bits 9–6, `USER_COLOR`). Formulas (mono 22) at (0, 0.65) `PDEAddr = PageDirBase + PDIndex × sizeof(PDE)` and (0, 0.05)
`PTEAddr = (PDE.PFN << SHIFT) + PTIndex × sizeof(PTE)`, each index word colored like its brace. Mini directory (16 rows of 0.1, 0.9 wide,
`VIRT` frame) at (−2.6, −1.35); mini page of PTEs (same size, `USER_COLOR` frame) at (1.6, −1.35); "16 entries → 4 bits" tag (font 18)
at (−0.6, −1.35).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now: how do we take a VPN, and use it to find the right entry? We have to index the directory first, then a page of the page table. So we need two indexes, both cut out of the VPN." | The Figure 20.4 column, tile grid and caption `FadeOut`. The mini directory and the mini page `FadeIn` (out: #6). |
| 2 | "The directory needs one entry for each of the sixteen pages of the page table. Sixteen entries means four bits." | The mini directory `Indicate`s; the tag writes (out: #3). |
| 3 | "So the top four bits of the VPN are the page-directory index. The hardware finds the PDE at the directory's base plus that index times the size of a PDE." | Tag `FadeOut`. Bits 13–10 tint orange; the PD index brace grows (stays → hand-off). Term note: *page-directory index*. Formula 1 writes (out: #6); one row of the mini directory lights orange. |
| 4 | "If that PDE is invalid, the access is invalid: raise an exception. If it's valid, we go one level down." | A red bolt flickers off the mini directory (in-and-out). Then an arrow grows from the lit row to the mini page (out: #6). |
| 5 | "The remaining four bits of the VPN are the page-table index. The PDE's frame number, shifted into place, plus the page-table index times the size of a PTE, gives the address of the page table entry." | Bits 9–6 tint light blue; the PT index brace grows (stays → hand-off). Term note: *page-table index*. Formula 2 writes (out: #6); one row of the mini page lights. |
| 6 | (pause 0.6 s) | Formulas, minis and arrow `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Figure 20.4 column, tile grid, caption | S14 | #1 | `FadeOut` |
| Mini directory, mini page | #1 | #6 | `FadeOut` |
| "16 entries → 4 bits" tag | #2 | #3 | `FadeOut` |
| PD / PT index braces (+ bit tints) | #3, #5 | stays → hand-off | — |
| Docked terms "page-directory index", "page-table index" | #3, #5 | + 2 s each | fade by themselves |
| Formula 1, formula 2 | #3, #5 | #6 | `FadeOut` |
| Bolt | #4 | #4 | `FadeOut` |
| Arrow | #4 | #6 | `FadeOut` |

**Characters:** Student curious; Professor explaining.
**Bridge:** "sixteen pages of page table, each holding sixteen entries" → "how do we take a VPN, and use it to find the right entry?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 14-bit bar at (0, 1.9) with VPN/offset braces above and PD/PT index braces below (labels at y 1.3).
**Implementation notes:** the formulas are short mono `Text` lines, not `MathTex`.

### S16 — Translating 0x3F80   (beats: B15) · ~1:25
**Purpose:** Figure 20.5 and the worked translation `0x3F80` → PFN 55 → `0x0DC0`; 3 pages instead of 16.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 14-bit bar at (0, 1.9) with VPN/offset braces above and PD/PT index braces below (labels at y 1.3).
**Layout:** Figure 20.5 as three tables, 16 rows of 0.16 (y −1.9…0.66), headers at y 0.86 (font 18): "Page Directory" (`PFN │ valid`, 1.4
wide, `VIRT` frame) at (−3.4, −0.6); "PT @ PFN 100" (`PFN │ valid │ prot`, 2.0 wide, `USER_COLOR` frame) at (0.0, −0.6); "PT @ PFN 101" at
(3.3, −0.6). Values from the book: directory row 0 `100 1`, row 15 `101 1`, rest `— 0`; PT@100 rows 0–1 `10 1 r-x`, `23 1 r-x`, rows 4–5
`80 1 rw-`, `59 1 rw-`; PT@101 rows 14–15 `55 1 rw-`, `45 1 rw-`; other rows `— 0 —` grey. Input chip (`AddressChip`, virtual) at (−4.5, 1.9);
result chip (physical) at (4.4, 1.9). Counter "pages allocated: 3 / 16" (font 22) at (0, −2.35).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now fill in real values. The page directory has sixteen entries, and only two are valid." | The directory writes (out: #10); rows 0 and 15 glow. |
| 2 | "The first points to physical page one hundred: the page of the page table for virtual pages zero through fifteen." | PT@100 writes (out: #10); an arrow from directory row 0 to its header (out: #10). |
| 3 | "There, entries zero and one are valid, the code, and four and five, the heap." | Rows 0–1, then 4–5 of PT@100 `Indicate`. |
| 4 | "The last PDE points to physical page one hundred one: the page for the last sixteen virtual pages, where the final two entries, the stack, are valid." | PT@101 writes (out: #10); an arrow from directory row 15 to its header (out: #10); rows 14–15 `Indicate`. |
| 5 | "Let's translate an address: the very first byte of virtual page two hundred fifty-four. In hex, three-F-eight-zero. In binary: one-one, one-one-one-one, one-zero, zero-zero-zero-zero-zero-zero." | The input chip "0x3F80" pops left of the bar (out: #10); the bits `11 1111 1000 0000` write into the bar's cells (out: #10, with the bar). |
| 6 | "The top four bits, one-one-one-one, pick entry fifteen of the directory, the last one. It's valid, and points to the page of the page table at frame one hundred one." | Bits 13–10 glow orange; a copy "1111 = 15" flies down to directory row 15, which lights orange; the row-15 arrow pulses. |
| 7 | "The next four bits, one-one-one-zero, are fourteen: the next-to-last entry on that page. It's valid, and says virtual page two hundred fifty-four lives in physical page fifty-five." | Bits 9–6 glow blue; "1110 = 14" flies to PT@101 row 14, which lights; its PFN "55" pulses. |
| 8 | "Physical frame fifty-five, shifted left six bits, combined with the offset zero: physical address zero-D-C-zero." | A copy of "55" flies up beside the bar's right end, becomes "110111 │ 000000" and then the blue result chip "0x0DC0" (out: #10). |
| 9 | "And we only allocated three pages instead of sixteen!" | Student → excited. The counter writes (out: #10). |
| 10 | "One for the directory, two for the pieces of the table that hold valid mappings. For a thirty-two or sixty-four bit address space, the savings are far bigger." | Professor → proud. The directory and the two pages `Indicate` in turn; then tables, arrows, bar (+ all braces), chips and counter `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| 14-bit bar + all braces (+ bit values) | S14/S15 | #10 | `FadeOut` |
| Directory, PT@100, PT@101 | #1, #2, #4 | #10 | `FadeOut` |
| Arrows ×2 | #2, #4 | #10 | `FadeOut` |
| Input chip | #5 | #10 | `FadeOut` |
| Flying index copies ("1111 = 15", "1110 = 14") | #6, #7 | same row | `FadeOut` on arrival |
| "55" copy → result chip | #8 | #10 | `FadeOut` |
| Counter | #9 | #10 | `FadeOut` |

**Characters:** Student curious → excited; Professor explaining → proud.
**Bridge:** "gives the address of the page table entry" → "Now fill in real values."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.
**Implementation notes:** Figure 20.5. Row height 0.16 is tight: font 13 for table values.

### S17 — More than two levels   (beats: B16) · ~1:10
**Purpose:** when the directory spans many pages, add another level: PD index 0 │ PD index 1 │ PT index.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); empty center.
**Layout:** 30-bit address bar (30 cells of 0.3, bit numbers 29…0 inside, font 10) at (0, 1.9); VPN/offset braces above (labels y 2.35);
index braces below (labels y 1.3). Calc text "512 B ÷ 4 B = 128 PTEs per page" (font 24) at (0, 0.6). Directory overflow picture at (−1.0,
−0.7): a page outline (1.0 × 1.3) labelled "one page" and a fan of page outlines behind it labelled "2¹⁴ PDEs = 128 pages" (red).
Three-level tree at y −0.8: top directory box (0.9 × 0.6) at (−3.2, −0.8); three directory-page boxes at (−0.6, 0.0 / −0.8 / −1.6);
three page-of-PTE boxes at (2.2, 0.0 / −0.8 / −1.6); boxes framed in the color of the index field that selects them.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Is two levels always enough?" | Student → curious. |
| 2 | "Not always. Remember the goal: every piece of the table should fit in one page. That includes the directory." | Professor → thinking. |
| 3 | "Take a thirty-bit address space with small, five-hundred-twelve-byte pages: a twenty-one bit VPN, and a nine-bit offset." | The bar writes with its VPN/offset braces (out: #9). |
| 4 | "A page holds five-hundred-twelve bytes divided by four: one hundred twenty-eight entries. So the page-table index needs seven bits." | The calc text writes (out: #6). Bits 15–9 tint light blue; brace "Page Table Index" (out: #9). |
| 5 | "That leaves fourteen bits for the directory. Two to the fourteen directory entries." | Bits 29–16 tint orange; brace "Page Directory Index" (out: #8, split). |
| 6 | "That directory doesn't fit in one page. It spans a hundred twenty-eight of them, and our goal vanishes." | Calc text `FadeOut`. The overflow picture builds: the single page outline, then the fan spreading out of it with a red flash (out: #7). |
| 7 | "The fix: do it again. Split the directory into pages, and put another directory on top to point to them." | The overflow picture `FadeOut`. The tree grows left to right: top directory, arrows to three directory pages, arrows to three pages of PTEs (out: #9). |
| 8 | "Now the VPN splits three ways: PD index zero for the top level, PD index one for the next, then the page-table index. A deeper tree." | The PD brace splits into "PD Index 0" (29–23, orange) and "PD Index 1" (22–16, light orange: a lighter VIRT tint); the top directory and the directory pages `Indicate` with the matching brace. |
| 9 | "And yes, on a TLB miss, every extra level is one more memory load." | Professor → worried. Three small "load" tokens pop over the three tree levels; then bar, braces, tree and tokens `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| 30-bit bar + VPN/offset braces | #3 | #9 | `FadeOut` |
| Calc text | #4 | #6 | `FadeOut` |
| PT index brace | #4 | #9 | `FadeOut` |
| PD index brace → PD0 / PD1 braces | #5, #8 | #9 | `FadeOut` |
| Overflow picture | #6 | #7 | `FadeOut` |
| Three-level tree + arrows | #7 | #9 | `FadeOut` |
| Load tokens ×3 | #9 | #9 | `FadeOut` |

**Characters:** Student excited → curious; Professor proud → thinking → worried.
**Bridge:** "the savings are far bigger" → the Student: "Is two levels always enough?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor worried); empty center.
**Implementation notes:** "More than two levels" section of the book; the tree is schematic (boxes, not rows).

### S18 — Remember the TLB   (beats: B17) · ~0:55
**Purpose:** the full translation: TLB first; only on a miss, the two-level walk with its fault exits, then insert and retry.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor worried); empty center.
**Layout:** a left-to-right flow along y = 1.5. Address chip start at (−5.2, 1.5). TLB box (p20 `TLBBox`: 4 rows `VPN │ PFN`, 1.6 × 1.3,
header "TLB") at (−2.8, 1.5). Physical memory column (0.9 × 1.8) at (4.6, 1.5). Hit path: straight line TLB → memory at y 1.5. Miss path
(dashed): from the TLB down to a mini page directory (`VIRT` frame, 0.9 × 1.0) at (−0.6, −0.8), across to a mini page of PTEs (`USER_COLOR`,
0.9 × 1.0) at (1.9, −0.8), then back up to the TLB (curved arrow labelled "TLB insert", font 18, above the path). "load 1" / "load 2" tokens
(font 18) above each mini table. Fault exits: short red arrows with `bolt_glyph` + "fault" (font 16) under each mini table at y −1.75.
"retry" loop arrow (font 18) over the chip start.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's put the whole translation back together, with the TLB from last episode." | TLB box and physical column `FadeIn` (out: #8). |
| 2 | "On *every* memory reference, the hardware first checks the TLB. On a hit, it forms the physical address directly, without touching the page table at all. Exactly as before." | A virtual chip moves into the TLB; a row flashes green; the chip turns blue and runs the hit path into memory (`FadeOut` on arrival). |
| 3 | "Only on a TLB miss does it walk the tree: fetch the page directory entry; if it's invalid, raise a fault." | A second chip (out: #5) enters; the TLB flashes red. The miss path draws to the mini directory, which `FadeIn`s with "load 1" (out: #8); a fault arrow + bolt flickers under it (in-and-out). |
| 4 | "Then fetch the page table entry; if it's invalid, fault; if the protection bits forbid the access, fault." | The path continues to the mini page of PTEs, which `FadeIn`s with "load 2" (out: #8); its fault arrow + bolt flickers twice (in-and-out). |
| 5 | "Otherwise, insert the translation in the TLB, and retry the instruction." | The "TLB insert" arrow draws back up (out: #8); a TLB row writes in green. The "retry" loop flashes (in-and-out); the chip goes through the TLB again as a hit, turns blue, lands in memory (`FadeOut`). |
| 6 | "So the TLB hides the extra cost most of the time." | Student → curious. |
| 7 | "Most of the time. The two extra memory accesses only show up on a miss." | Professor → happy. "load 1" and "load 2" `Indicate`. |
| 8 | (pause 0.5 s) | TLB, memory, paths, mini tables, tokens `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| TLB box, physical column | #1 | #8 | `FadeOut` |
| Hit chip | #2 | #2 | `FadeOut` on arrival |
| Miss chip | #3 | #5 | `FadeOut` on arrival |
| Miss path + mini directory + "load 1" | #3 | #8 | `FadeOut` |
| Mini page + "load 2" | #4 | #8 | `FadeOut` |
| Fault arrows + bolts | #3, #4 | same row | `FadeOut` |
| "TLB insert" arrow | #5 | #8 | `FadeOut` |
| "retry" loop | #5 | #5 | `FadeOut` |

**Characters:** Student curious; Professor worried → happy.
**Bridge:** "every extra level is one more memory load" → "Let's put the whole translation back together, with the TLB".
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); empty center.
**Implementation notes:** Figure 20.6, shown as a flow, not as code. Use episode 19's TLB prop if a `p19_*` module exists by then; otherwise p20 `TLBBox`.

### S19 — Inverted page tables   (beats: B18) · ~0:50
**Purpose:** one system-wide table, one entry per physical frame (process, VPN), searched through a hash.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); empty center.
**Layout:** three per-process tables (0.8 × 2.6, coral / mint / gold frames, labels A, B, C above) at x = −4.6, −3.6, −2.6, y 0.2. Inverted
table (p20 `InvertedTable`, 8 rows of 0.4, 2.0 wide, each row = process-color dot + "VPN n") at (0.8, 0.2); physical column (8 frames of
0.4, 0.9 wide, frame numbers on its right) at (3.4, 0.2), with faint guide lines row ↔ frame. Hash box "hash(PID, VPN)" (font 20) at (−3.2,
0.2); "PowerPC" tag (font 18) under it at (−3.2, −0.6). Magnifier (`magnifier_icon`, 0.5) for the scan.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Multi-level tables aren't the only way out. For even more extreme savings, flip the whole thing around." | The three process tables `FadeIn` (out: #2). |
| 2 | "Instead of one page table per process, keep a single table for the whole system, with one entry per *physical* page." | The three tables `ReplacementTransform` into the empty 8-row inverted table (stays; out #6); the physical column and guide lines `FadeIn` (column stays → hand-off; guides out #6). |
| 3 | "Each entry says which process is using that page, and which of its virtual pages maps there. That's an inverted page table." | Rows fill: dot + "VPN n" (A, B, C mixed). Term unveil: *inverted page table* (on its words). |
| 4 | "But then to translate, you'd have to search the whole table for the right process and page." | Student → confused. The magnifier slides down the rows one by one and `FadeOut` (in-and-out). |
| 5 | "A linear scan would be far too slow. So a hash table is built on top to speed up the lookup. The PowerPC is one example of this design." | Professor → explaining. The hash box `FadeIn` with an arrow jumping straight to one row (row lights) (out: #6); "PowerPC" tag (out: #6). |
| 6 | "More generally, this is the lesson: page tables are just data structures. You can make them smaller or bigger, faster or slower. Multi-level and inverted tables are just two of the many things one could do." | Inverted table, guides, hash box, arrow and tag `FadeOut`. The physical column slides to (3.0, 0.2). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Process tables ×3 | #1 | #2 | `ReplacementTransform` into the inverted table |
| Inverted table | #2 | #6 | `FadeOut` |
| Physical column | #2 | stays → hand-off | — |
| Guide lines | #2 | #6 | `FadeOut` |
| Docked term "inverted page table" | #3 | + 2 s | fades by itself |
| Magnifier | #4 | #4 | `FadeOut` |
| Hash box + arrow, "PowerPC" tag | #5 | #6 | `FadeOut` |

**Characters:** Student curious → confused; Professor happy → explaining.
**Bridge:** "The two extra memory accesses only show up on a miss" → "Multi-level tables aren't the only way out."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); physical column (8 frames) at (3.0, 0.2).

### S20 — When even that is too big   (beats: B19) · ~0:35
**Purpose:** page tables can live in kernel virtual memory and be swapped to disk.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); physical column (8 frames) at (3.0, 0.2).
**Layout:** `Disk` (1.6 × 1.4) at (−1.6, −0.2). "PT" frames inside the physical column in `KERNEL_COLOR` outline. `ep_tag("→ Ep. 21")` at
(−1.6, −1.5).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "One last assumption to relax. So far we've assumed page tables live in kernel-owned physical memory." | Frames 1 and 2 of the column relabel "PT" (red outline). |
| 2 | "Even with all our tricks, they might still be too big to fit in memory at once." | Frames 4, 5, 6 also turn "PT"; the column flashes red. |
| 3 | "So some systems place page tables in kernel virtual memory." | Term note: *kernel virtual memory*. The disk `FadeIn` (out: #5). |
| 4 | "Then, when memory gets tight, parts of the page tables themselves can be swapped out to disk. We'll come back to this once we know how to move pages in and out of memory." | A copy of frame 5 slides into the disk (`FadeOut` into it), frame 5 empties; the disk spins once; `ep_tag` writes (out: #5). |
| 5 | (pause 0.5 s) | Column, disk and tag `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Physical column (+ "PT" labels) | S19 | #5 | `FadeOut` |
| Docked term "kernel virtual memory" | #3 | + 2 s | fades by itself |
| Disk | #3 | #5 | `FadeOut` |
| Swapped frame copy | #4 | #4 | `FadeOut` into the disk |
| `ep_tag` | #4 | #5 | `FadeOut` |

**Characters:** Student confused; Professor explaining.
**Bridge:** "just two of the many things one could do" → "One last assumption to relax."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); empty center.

### S21 — The big picture   (beats: B20) · ~0:40
**Purpose:** page tables are data structures on a time-space spectrum; the right one depends on the machine.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); empty center.
**Layout:** a horizontal spectrum arrow from (−4.6, 0.3) to (4.6, 0.3); end labels (font 20) under the ends at y −0.3: left "small table ·
slower miss", right "big table · faster miss". Four mini glyphs above it at y 1.3, x = −3.4 (inverted table), −1.1 (tree), 1.1 (three
segment tables), 3.4 (linear column), each with a label (font 18) at y 0.75. Marker triangle on the arrow.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Step back. Real page tables aren't necessarily simple arrays. They're data structures, built to trade time against space." | The spectrum arrow and end labels `FadeIn`; the four glyphs + labels pop in left to right (all out: #4). |
| 2 | "The bigger the table, the faster a TLB miss can be serviced. The smaller the table, the slower. And the right choice depends on the machine." | The marker `FadeIn` at the right end (out: #4), slides to the left end. |
| 3 | "A memory-constrained system wants small tables. A system with plenty of memory, running programs that use lots of pages, might choose a bigger table that speeds up misses." | The marker slides left (inverted/tree glyphs glow), then right (linear glyph glows). |
| 4 | "And when the OS handles TLB misses in software, the whole space of data structures is open. To the operating-system innovator. That's you." | Student → excited (looks at the viewer). Spectrum, labels, glyphs, marker and the crux strip `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux strip | S02 | #4 | `FadeOut` |
| Spectrum arrow + end labels | #1 | #4 | `FadeOut` |
| Glyphs ×4 + labels | #1 | #4 | `FadeOut` |
| Marker | #2 | #4 | `FadeOut` |

**Characters:** Student confused → excited; Professor explaining.
**Bridge:** "We'll come back to this" → "Step back."
**Ends with:** badge; hosts in corner mode (Student excited, Professor explaining); empty center.

### S22 — Recap   (beats: B21) · ~0:35
**Purpose:** the five takeaways.
**Starts with:** badge; hosts in corner mode (Student excited, Professor explaining); empty center.
**Layout:** header "Today" (font 34) at (0, 2.1). Five lines (font 24) left-aligned at x −3.6, y = 1.3, 0.55, −0.2, −0.95, −1.7; a small icon
(≈ 0.45 tall) left of each at x −4.3: tall table with "4 MB", big hatched page, three tiny segment tables, mini tree, mini seesaw.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, today:" | Both hosts → neutral. Header writes (stays → hand-off). |
| 2 | "A linear page table costs four megabytes per process, mostly spent on invalid entries." | "1. Linear table: 4 MB, mostly invalid" + icon. |
| 3 | "Bigger pages shrink it, but bring back internal fragmentation." | "2. Bigger pages → internal fragmentation" + icon. |
| 4 | "The hybrid gives each segment its own page table, but keeps segmentation's rigidity and external fragmentation." | "3. Hybrid: a page table per segment" + icon. |
| 5 | "A multi-level page table chops the table into pages and doesn't allocate the empty ones; a page directory tracks the rest." | "4. Multi-level: directory + pages of PTEs" + icon. |
| 6 | "It's a time-space trade-off: smaller tables, but an extra memory load on every TLB miss." | "5. Trade-off: +1 load per TLB miss" + icon. Hold 1.5 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Header, 5 lines, 5 icons | #1–#6 | stays → hand-off (out S23 #1) | — |

**Characters:** both neutral.
**Bridge:** "That's you." → "So, today:" sums up first.
**Ends with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.

### S23 — Teaser: beyond physical memory   (beats: B22) · ~0:25
**Purpose:** hook into 21: pages (not just tables) can live on disk; more memory than the machine has.
**Starts with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.
**Layout:** dialogue mode. A tall address-space column (0.8 × 3.0, 12 page cells) at (−0.9, 1.0); a short physical column (0.8 × 1.6, 6
frames) at (0.9, 1.6); a `Disk` (1.2 × 1.0) at (0.9, 0.1) under it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "You said page tables can be swapped to disk. Can normal pages go to disk too?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. The tall column `FadeIn` (out: #4). |
| 2 | "They can. And then a process can use more memory than the machine physically has." | Professor → happy. The physical column and disk `FadeIn` (out: #4). Six pages fly into the six frames; the remaining six drift down into the disk. |
| 3 | "More memory than there is?" | Student → surprised. |
| 4 | "That's the next episode: beyond physical memory. Swapping." | Professor → proud. Everything (columns, disk, pages, hosts, badge) `FadeOut`. End card: `VIRT` dot + "Next: 21 · Swapping: Mechanisms" (stays, episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S22 | #1 | `FadeOut` |
| Tall column (+ pages) | #1 | #4 | `FadeOut` |
| Physical column, disk | #2 | #4 | `FadeOut` |
| Hosts, badge | S01 | #4 | `FadeOut` |
| End card | #4 | stays (episode end) | — |

**Characters:** Student curious → surprised; Professor happy → proud.
**Bridge:** the recap's "an extra memory load on every TLB miss" → the Student picks up S20's open thread: "You said page tables can be swapped to disk."
**Ends with:** end card alone ("Next: 21 · Swapping: Mechanisms").

## New assets needed
- **From episode 18 (`p18_paging.py`, not owned here):** the linear page table (rows of PTE fields, invalid rows grey, VPN labels), the
  VPN │ offset address bar with braces. Used in S01, S03, S04, S06, S08, S10, S14–S17. If its API differs, wrap it in p20 rather than editing it.
- **`ostep_lib/props/p20_tables.py`** (owner 20):
  - `PageDirectory(entries, row_h, width, pdbr=None)`: rows `valid │ PFN` in an orange (`VIRT`) frame with a header; `row(i)`, `arrow_to(i, target)`, `light(i)`.
  - `PTEPage(entries, title, fields, row_h, width)`: a page of PTEs (light-blue frame, header "PT @ PFN n"); `row(i)`, `light(i)`.
  - `SegmentTables`/`segment_table(seg, entries)`: short per-segment tables framed in the AS16 segment colors.
  - `SegmentMMU(rows=("code","heap","stack"))`: p15-MMU-styled box with a base and a bounds cell per segment; `set_base(i, t)`, `set_bounds(i, t)`, `light(i)`, `base_cell(i)`.
  - `BillCard(lines)`: receipt card; `slide_in()`, `add_line(text)`, `slide_out()`; older lines dim.
  - `split_field(bar, lo, hi, label, color)`: brace + tint of a bit range of an address bar (if p18's bar lacks it).
  - `TLBBox(rows)` (only if no episode-19 prop exists): small `VPN │ PFN` table with header "TLB"; `flash(i, color)`, `write_row(i, vpn, pfn)`.
  - `InvertedTable(entries)`: rows of (process-color dot, "VPN n"); `row(i)`.
  - Mini glyphs for S21/S22: `mini_linear()`, `mini_tree()`, `mini_segments()`, `mini_inverted()`.
- Reused: p15 `AddressChip`, p13 AS16 colors, `Memory`, `Disk`, `AsideCard`, `TipCard`, p09 `Seesaw`, `bolt_glyph`, `magnifier_icon`, `x_mark`, `ep_tag`, `hatch_rect`.

## Open questions
- **Episode 18/19 props:** layouts assume a p18 page-table row of ~0.25 height can carry 3 fields; if the p18 prop is bulkier, S06/S10 use
  fewer visible rows or scale it.
- **Hybrid example:** S07 keeps Figure 20.1's numbers; S08 switches to the book's 32-bit hybrid example (code uses pages 0–2, bounds 3), so
  the segment tables change size in S08 #1.
- **The bill card** is a series-new device (my addition to carry the crux's last question).
- **S21's spectrum** places the hybrid between multi-level and linear: a simplification (the book doesn't rank them).
- **Teaser** names episode 21 "Swapping: Mechanisms" per INDEX.md, spoken as "beyond physical memory".
