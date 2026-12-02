# 19 — Paging: Faster Translations (TLBs) · Scene breakdown
> Script: Ostep/Scripts/19-vm-tlbs.md · Scenes: 18 · Est. duration: ~14:00

## Visual overview
- **Core visual: the translation stage with a TLB inside the MMU** (S01, S03–S05, back in S09–S10, S16).
  Left, the CPU; center, an **MMU box** (the episode-15 box, now holding a small **TLB table**); right,
  physical memory with the **page table** in a kernel-tinted region at its top. Every memory reference is
  an `AddressChip` split into **VPN | offset**. On a hit the TLB row flashes green and the chip goes
  straight to memory (one trip). On a miss the TLB flashes red, the chip detours to the page table and
  back (the extra trip), the translation is written into a TLB row, and the instruction replays.
  The mechanism *moves*; the trip counter shows the cost.
- **The TLB grows up through the episode:** 4 rows VPN → PFN (S03–S08) → 8 rows with valid / prot
  columns (S11) → + ASID column (S13) → the MIPS 64-bit entry (S15).
- **Figure 19.2** (the 16 × 16-byte page grid with a[0]…a[9]) is the centerpiece of S06–S08, with a
  10-mark **hit/miss strip** under it.
- **One world at a time.** Each scene clears what it built unless the next scene's first row uses it.
- **Key terms (Term unveil): *TLB* (S03), *spatial locality* (S08), *ASID* (S13).** Term notes:
  *TLB hit* (S04), *TLB miss* (S05), *hit rate* (S07), *temporal locality* (S08), *hardware-managed TLB* (S09),
  *software-managed TLB* (S10), *wired* (S10), *fully associative* (S11), *flush* (S12), *LRU* (S14),
  *TLB coverage* (S16). (*VPN, PFN, page table, PTE, valid bit* were taught in 18: spoken only.)
- **Cruxes:** crux 1 in S02 (read, docks at y = 3.0); swapped in the strip for crux 2 in S12 and crux 3 in
  S14 (each read aloud while the card writes, then docks in place of the old strip); the strip
  leaves at S17 #1.

### Persistent assignments
| Thing | Look / place |
|---|---|
| Section badge | `SectionBadge("19 · TLBs", VIRT)` at (−6.6, 3.6), S01 → S18 #4. |
| Hosts | dialogue mode in S01 and S18; corner mode S02–S17. |
| Process P1 | coral (`PROCESS_COLORS[0]`), label "P1"; ASID 1. |
| Process P2 | mint (`PROCESS_COLORS[1]`), label "P2"; ASID 2. |
| Hit / miss | `HIT_COLOR` (green, = `OK_FLASH` of p15) / `MISS_COLOR` (red, `KERNEL_COLOR`-like) from `p19_tlb`. |
| CPU | `CPU(size=0.9)` at (−4.6, 1.1). |
| MMU + TLB | `TLBBox` (p19): rounded box 3.4 × 2.3 centered (−0.7, 1.0), "MMU" tag top-left inside; a `TLB` table (4 rows, VPN \| PFN) centered (−0.7, 0.85). Entry point left edge (−2.4, 1.0), exit right edge (1.0, 1.0). |
| Physical memory | p18 paged physical memory (column 1.5 × 3.8) at (4.4, 0.3): top two frames tinted `KERNEL_COLOR` = "page table" (PTE rows readable), the rest data frames. |
| Address chip | `AddressChip` (p15) whose text is split by p18's VPN \| offset style: coral = virtual, blue = physical. |
| Trip counter | `TripCounter` (p19): "memory trips: n" (font 24) at (−0.7, −1.0). |

- Props used: p15 `AddressChip`, `MMU` styling; p18 page table / paged memory / VPN|offset chip (imported from
  `p18_paging.py`); p10 `CacheCPU` (callback), `EyeIcon`; core `CPU`, `Memory`, `CruxCard`, `TipCard`, `AsideCard`,
  `TermHighlight`, `SectionBadge`, `Computer`, `Process`; ov `UserKernelBoundary`, `PrivilegeGauge`, `loop_arrow`;
  p06 `KernelToken`, `handler_box` (p05); p07 `Padlock`; core `Spotlight`; new p19: `TLB`, `TLBBox`, `HitMissStrip`,
  `TripCounter`, `MipsEntry`.

## Scenes

### S01 — Every access, twice   (beats: B01) · ~0:45
**Purpose:** the page table lives in memory, so each memory reference costs two trips.
**Starts with:** empty (cut from 18's end card "Next: 19 · TLBs").
**Layout:** dialogue mode (hosts at (±2.6, −1.2)). CPU (size 0.8) at (−4.8, 1.5). Physical memory (p18, 1.4 × 3.2)
at (4.8, 0.9): page-table frames at its top (KERNEL tint, label "page table" left of them, font 20), a data frame
lower down holding the target value (gold cell). Trip counter at (0, 2.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Last episode I finally understood paging. Chop memory into pages, keep a page table, done." | Badge `Write`s, hosts `FadeIn` in dialogue mode (stay → hand-off). Student → frustrated. CPU and memory `FadeIn` (out: #6). |
| 2 | "Done and beautiful." | Professor → happy. |
| 3 | "Except… the page table lives in memory. So every time my program loads one number, the hardware first has to load the page-table entry to find where that number is." | Student → confused. A coral chip "load" leaves the CPU, arcs to the page-table frames (they flash), returns to the CPU, then arcs to the data cell (it flashes) and `FadeOut`. Trip counter appears and ticks 1, 2 (out: #6). |
| 4 | "Two memory accesses for every one you asked for. Including every instruction fetch." | Professor → worried. Three more chips ("fetch", "load", "fetch") repeat the detour faster, counter ticks to 8; each chip `FadeOut` on arrival. |
| 5 | "So paging makes everything twice as slow?" | Student → sad. The counter `Indicate`s in `MISS_COLOR`. |
| 6 | "If nothing else changed, roughly, yes. Memory is already slow compared to the CPU. Paying that trip twice, on every single reference, is prohibitively slow." | CPU, memory, counter `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge, hosts | #1 | stays → hand-off | — |
| CPU, memory | #1 | #6 | `FadeOut` |
| Chips | #3, #4 | same row | `FadeOut` on arrival |
| Trip counter | #3 | #6 | `FadeOut` |

**Characters:** Student frustrated → confused → sad; Professor happy → worried.
**Bridge:** 18 ended on "the translation lookaside buffer, the TLB"; this cold open steps back to *feel* the problem first ("Last episode I finally understood paging…").
**Ends with:** badge; hosts in dialogue mode (Student sad, Professor worried); empty center.

### S02 — The Crux   (beats: B02) · ~0:30
**Purpose:** pose the crux: avoid the extra memory reference; what hardware, what OS.
**Starts with:** badge; hosts in dialogue mode (Student sad, Professor worried); empty center.
**Layout:** hosts glide to corner mode. Crux card (width 10) at (0, 0.4). Computer (scale 0.8) at (0, −0.6) after the dock.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So here is what we need to figure out: how can we speed up address translation?" | Hosts glide to corner mode. Card writes (`say_crux`, custom lead-in). |
| 2 | "How can we avoid the extra memory reference that paging seems to require? What hardware support is required? What OS involvement is needed?" | Subtitle fades in; the card docks to the strip (stays → hand-off). |
| 3 | "When the OS wants something to be fast, it usually asks its old friend for help: the hardware." | Computer `FadeIn` at center (happy), blinks, then `FadeOut` (in-and-out). Professor → explaining. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux card → strip | #1 | stays → hand-off (out S12 #4, replaced) | — |
| Computer | #3 | #3 | `FadeOut` |

**Characters:** Student sad → curious; Professor worried → explaining.
**Bridge:** "prohibitively slow" → "So here is what we need to figure out".
**Ends with:** badge; crux strip "How can we speed up address translation…"; hosts in corner mode (Student curious, Professor explaining); empty center.
**Implementation notes:** card question = "How can we speed up address translation?" (short, so the docked strip stays legible); subtitle = "How can we avoid the extra memory reference that paging seems to require? What hardware support is required? What OS involvement is needed?"

### S03 — A cache for translations   (beats: B03) · ~0:50
**Purpose:** the TLB is a small cache of translations inside the MMU; the page table stays in memory.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** the translation stage (see Persistent assignments): CPU (−4.6, 1.1), `TLBBox` (−0.7, 1.0) with an empty
4-row TLB inside, physical memory (4.4, 0.3) with the page table at its top. Callback: `CacheCPU("CPU", size=0.8)` at (−0.7, −1.2) with `ep_tag("→ Ep. 10")` right of it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The help is a small piece of hardware inside the chip's memory-management unit, the MMU we met in episode fifteen." | CPU, physical memory `FadeIn`; the MMU box `FadeIn` empty with its "MMU" tag (all stay → hand-off). |
| 2 | "For historical reasons it has a terrible name: the translation-lookaside buffer, or TLB." | The empty TLB table grows inside the box (`Create` lines, header "VPN \| PFN") (stays → hand-off). Term unveil: *TLB*. |
| 3 | "Don't let the name scare you. A TLB is just a cache of popular virtual-to-physical translations. A better name would be an *address-translation cache*." | Professor → explaining. Two rows fill: "6 → 3", "7 → 6" (coral VPN, blue PFN) (stay → hand-off). |
| 4 | "On every memory reference, the hardware checks the TLB first. If the translation is there, it's done in a flash, *without* touching the page table at all." | A chip runs CPU → TLB (row "6" flashes green) → memory data frame; `FadeOut` on arrival. The page-table frames stay dim. |
| 5 | "The page table still has every translation. The TLB just keeps the ones we used recently, close to the CPU." | The page-table frames `Indicate` (KERNEL), then the TLB box pulses. |
| 6 | "Like the CPU cache from the multiprocessor episode? Same trick, different data?" | Student → curious. `CacheCPU` + ep tag `FadeIn` below the box (out: #7). |
| 7 | "Exactly the same trick. And it matters so much that, in a real sense, TLBs make virtual memory possible." | Professor → proud. `CacheCPU` and tag `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| CPU, physical memory, MMU box, TLB table | #1–#2 | stays → hand-off | — |
| TLB rows "6→3", "7→6" | #3 | stays → hand-off (out S04 #1) | — |
| Chip | #4 | #4 | `FadeOut` on arrival |
| CacheCPU + ep tag | #6 | #7 | `FadeOut` |
| Docked term "TLB" | #2 | + 2 s | fades by itself |

**Characters:** Student curious; Professor explaining → proud.
**Bridge:** "asks its old friend for help: the hardware" → "The help is a small piece of hardware…".
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); translation stage: CPU (−4.6, 1.1), MMU box with TLB rows "6→3", "7→6", physical memory (4.4, 0.3).

### S04 — Hit   (beats: B04, first half) · ~0:35
**Purpose:** split the address; a TLB hit forms the physical address from PFN + offset in one trip.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); translation stage: CPU (−4.6, 1.1), MMU box with TLB rows "6→3", "7→6", physical memory (4.4, 0.3).
**Layout:** a large VPN|offset chip (p18) "0110 \| 0100" appears above the CPU at (−4.6, 2.1), then rides into the box.
Trip counter at (−0.7, −1.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So what does the hardware actually do with it? Let's follow one virtual address. First, split it, as we did last episode: the virtual page number, the VPN, and the offset inside the page." | The address chip `FadeIn` over the CPU; a brace labels its halves "VPN" / "offset" (brace out: #2). The TLB rows stay. |
| 2 | "Then look the VPN up in the TLB. If it's there, that is a TLB hit." | Brace `FadeOut`. The chip glides to the box's entry; the VPN half detaches and sweeps down the TLB rows; row "6" flashes `HIT_COLOR`. Term note: *TLB hit*. |
| 3 | "Take the page frame number from the entry, glue the offset back on, and that's the physical address." | The PFN "3" slides out of the row and replaces the VPN half; the chip turns blue (`retext`). |
| 4 | "A quick protection check, and memory is accessed. One trip." | The chip flies to its data frame and `FadeOut`; trip counter appears at "memory trips: 1" (out: S05 #6). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Address chip | #1 | #4 | `FadeOut` on arrival |
| Brace + labels | #1 | #2 | `FadeOut` |
| Trip counter | #4 | S05 #6 | `FadeOut` |
| Docked term "TLB hit" | #2 | + 2 s | fades by itself |

**Characters:** hosts idle (Student curious, Professor proud → explaining at #1).
**Bridge:** "TLBs make virtual memory possible" → "So what does the hardware actually do with it?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); translation stage with TLB rows "6→3", "7→6"; trip counter "memory trips: 1" at (−0.7, −1.0).

### S05 — Miss   (beats: B04, second half) · ~0:55
**Purpose:** a TLB miss walks the page table (extra trip), inserts the translation, retries and hits; invalid → fault.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); translation stage with TLB rows "6→3", "7→6"; trip counter "memory trips: 1" at (−0.7, −1.0).
**Layout:** same stage. New chip "1000 \| 0100" (VPN 8). The PTE for VPN 8 is a row of the page table in memory.
The formula "PTBR + VPN × sizeof(PTE)" (font 22, mono) appears at (2.0, −0.4) under the arrow to memory.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "If the VPN is not there, that is a TLB miss." | Counter resets to 0. A new chip "8 \| 4" enters the box; its VPN sweeps the rows; the whole TLB flashes `MISS_COLOR`. Term note: *TLB miss*. |
| 2 | "Now the hardware does the slow thing: it finds the page-table entry, at the page-table base plus VPN times the size of an entry, and reads it from memory. That's the extra trip." | The formula writes (out: #4). A dashed arrow from the box to the page-table region (out: #4); the PTE row "8 → 5" lights; a copy of it flies back to the box; counter ticks 1. |
| 3 | "If the entry is valid and the access allowed, it inserts the translation into the TLB, and then retries the instruction." | The copy settles into row 3 as "8 → 5" (stays → hand-off). The chip jumps back to the CPU (replay arrow). |
| 4 | "Retries? It runs the same instruction again?" | Student → surprised. Formula and dashed arrow `FadeOut`. |
| 5 | "Yes, and this time the translation is in the TLB, so it hits. A miss is just a slow detour that ends in a hit." | Professor → explaining. The chip replays: row "8" flashes `HIT_COLOR`, chip turns blue "5 \| 4", flies to memory, `FadeOut`; counter ticks 2. |
| 6 | "If the page-table entry is invalid, or the access breaks its protection bits, the hardware raises a fault instead, and the OS takes over. Same as last episode." | A third chip "15 \| 0" misses; its PTE row shows valid 0; a red "fault" flag pops at the box (in-and-out with the chip). Counter `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Chips ×2 | #1, #6 | #5, #6 | `FadeOut` on arrival / with the fault flag |
| Formula | #2 | #4 | `FadeOut` |
| Dashed arrow | #2 | #4 | `FadeOut` |
| PTE copy → TLB row "8→5" | #2 | stays → hand-off (out S06 #1) | — |
| Fault flag | #6 | #6 | `FadeOut` |
| Trip counter (from S04) | S04 #4 | #6 | `FadeOut` |
| Docked term "TLB miss" | #1 | + 2 s | fades by itself |

**Characters:** Student surprised (#4); Professor explaining.
**Bridge:** continues the hit/miss sentence from S04 ("If the VPN is not there…").
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); translation stage with TLB rows "6→3", "7→6", "8→5".
**Implementation notes:** Figure 19.1's control flow, shown as motion, not code.

### S06 — An array on pages   (beats: B05, first half) · ~0:45
**Purpose:** set up Figure 19.2: 8-bit addresses, 16-byte pages, a[0]…a[9] from virtual address 100 on pages 6, 7, 8.
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); translation stage with TLB rows "6→3", "7→6", "8→5".
**Layout:** Figure 19.2 page grid (p18 paged address space if it fits, else `PageGrid` in p19): 16 rows × 0.22 high,
4 offset cells of 0.7 (x −3.6 … −0.8), rows from y 2.2 (VPN 00) down to y −1.3 (VPN 15); "VPN = NN" labels (font 15,
mono) right-aligned at x −3.75; offset labels "00 04 08 12 16" (font 15) under the grid at y −1.55. Array cells
a[0]…a[9] are gold (`PROCESS_COLORS[2]`) inside rows 6–8. The TLB table (4 rows VPN | PFN) moves to (2.6, 1.4) and
empties. The 8-bit address chip "0110 | 0100" sits at (2.6, −0.4) when used.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "A miss costs a trip; a hit costs almost nothing. So is the TLB worth it? That depends on how often we hit. Let's count, on a tiny example." | CPU, MMU box and physical memory `FadeOut`; the TLB table glides to (2.6, 1.4) and its rows clear (TLB stays → hand-off). |
| 2 | "A toy machine with an eight-bit virtual address space, and sixteen-byte pages." | The empty grid `Create`s row by row with VPN labels (stays → hand-off). |
| 3 | "That makes sixteen virtual pages: four bits of VPN, four bits of offset." | The address chip "VPN \| offset" with 4 + 4 bit boxes `FadeIn` at (2.6, −0.4) (out: #5); the VPN labels `Indicate`. |
| 4 | "In it, an array of ten four-byte integers, starting at virtual address one hundred." | A gold bar of 10 cells `FadeIn` at (2.6, −1.3) labelled "a[0..9]" (its cells become the grid cells in #5–#6). |
| 5 | "One hundred is on page six, offset four. Only three integers fit on that page: a zero, a one, a two." | The chip retexts to "0110 \| 0100" ("6 \| 4"), then `FadeOut`. The first three gold cells fly into row 6 at offsets 4, 8, 12 (stay → hand-off). |
| 6 | "The next four, a three to a six, sit on page seven. The last three are on page eight." | Cells a[3]–a[6] fly into row 7, a[7]–a[9] into row 8 (stay → hand-off); the bar label `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| CPU, MMU box, physical memory | S03 | #1 | `FadeOut` |
| TLB rows "6→3", "7→6", "8→5" | S03/S05 | #1 | `FadeOut` (rows clear) |
| TLB table | S03 | stays → hand-off | — |
| Page grid + labels | #2 | stays → hand-off | — |
| Address chip | #3 | #5 | `FadeOut` |
| a[0]…a[9] cells | #4 | stays → hand-off | — |
| "a[0..9]" bar label | #4 | #6 | `FadeOut` |

**Characters:** Student surprised → curious (#1).
**Bridge:** "a slow detour that ends in a hit… the OS takes over" → "A miss costs a trip; a hit costs almost nothing. So is the TLB worth it?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); page grid with a[0]…a[9] on rows 6–8; empty TLB table at (2.6, 1.4).
**Implementation notes:** adapts Figure 19.2. PFNs aren't in the book; the walk in S07 reuses 6→3, 7→6, 8→5 from S03–S05 (invented).

### S07 — Walking the array   (beats: B05, second half) · ~0:50
**Purpose:** miss, hit, hit, miss, hit, hit, hit, miss, hit, hit: hit rate 70%.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); page grid with a[0]…a[9] on rows 6–8; empty TLB table at (2.6, 1.4).
**Layout:** the loop `for (i = 0; i < 10; i++) sum += a[i];` (mono, font 18) at (2.6, −1.5). A `HitMissStrip` of 10
square marks (0.32) at (2.6, −0.5), index labels 0–9 above (font 14). A cursor (gold triangle) left of the grid points at
the current row. Readout "7 / 10 = 70%" (font 28) at (2.6, −1.4), replacing the loop.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now a loop sums the array. To keep it simple, we pretend the only memory accesses are to the array." | The loop line writes (out: #7). The empty strip `FadeIn` (stays → hand-off). |
| 2 | "a zero: page six is not in the TLB. Miss." | Cursor `FadeIn` at a[0] (out: #7); a[0] pulses; TLB flashes red; row "6 → 3" writes into the TLB; mark 0 stamps red "M". |
| 3 | "a one: same page, already loaded. Hit! a two: hit." | Cursor steps a[1], a[2]; TLB row 6 flashes green each time; marks 1–2 green "H". |
| 4 | "a three: page seven, miss. Then hit, hit, hit." | a[3]: red, row "7 → 6" writes; a[4]–a[6] green. |
| 5 | "a seven: page eight, miss. Hit, hit." | a[7]: red, row "8 → 5" writes; a[8]–a[9] green. |
| 6 | "Seven hits out of ten!" | Student → excited. The seven green marks `Indicate`. |
| 7 | "A hit rate of seventy percent: hits divided by accesses. And that's the first time the program ever touched this array." | Professor → happy. Term note: *hit rate*. Loop line and cursor `FadeOut`; readout writes "7 / 10 = 70%" (out: S08 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Loop line | #1 | #7 | `FadeOut` |
| Hit/miss strip + marks | #1–#5 | stays → hand-off | — |
| Cursor | #2 | #7 | `FadeOut` |
| TLB rows 6→3, 7→6, 8→5 | #2–#5 | stays → hand-off | — |
| Readout | #7 | S08 #1 | `FadeOut` |
| Docked term "hit rate" | #7 | + 2 s | fades by itself |

**Characters:** Student excited (#6); Professor happy (#7).
**Bridge:** continues S06: "The last three are on page eight." → "Now a loop sums the array."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor happy); page grid with a[0]…a[9]; TLB (2.6, 1.4) with rows 6→3, 7→6, 8→5; strip M H H M H H H M H H at (2.6, −0.5); readout "7 / 10 = 70%" at (2.6, −1.4).

### S08 — Locality   (beats: B06) · ~1:20
**Purpose:** spatial locality explains the hits; page size matters; temporal locality makes a second pass all hits; caches must be small.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor happy); page grid with a[0]…a[9]; TLB (2.6, 1.4) with rows 6→3, 7→6, 8→5; strip M H H M H H H M H H at (2.6, −0.5); readout "7 / 10 = 70%" at (2.6, −1.4).
**Layout:** same. Tip card (width 5.6) slides in at (2.6, 0.4) in place of the TLB and strips for the physics rows.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "But why seventy? Where do all the hits come from?" | Student → curious. Readout `FadeOut`. |
| 2 | "From the way the array is laid out. Its elements sit right next to each other, so they share pages, and only the first access to each page misses." | The strip's marks split into three groups (3, 4, 3) with small gaps; brackets under them labelled "page 6 / 7 / 8" (font 16) (out: #4); the matching grid rows glow gold one by one. |
| 3 | "That is spatial locality: if a program touches address x, it will probably soon touch memory near x." | Term unveil: *spatial locality*. |
| 4 | "Page size matters too. With pages twice as big, thirty-two bytes, the same loop would miss even less." | Brackets `FadeOut`. A frame outlines rows 6–7 together as one 32-byte page and rows 8–9 as the next (outline out: #5); the strip re-stamps: mark 3 turns green (two misses left). |
| 5 | "Real pages are more like four kilobytes, so a dense array walk misses only once per page: about one miss for every thousand integers." | The outlines `FadeOut`; mark 3 returns red. A small label "4 KB page: 1 miss per 1024 ints" (font 18) at (2.6, −1.4) (out: #6). |
| 6 | "And if the program runs the loop again soon after, every access hits. Ten out of ten. That is temporal locality: something used recently will probably be used again soon." | Label `FadeOut`. A second strip row (y −1.2) stamps ten green marks while a cursor sweeps fast (strip 2 out: #8). Term note: *temporal locality*. |
| 7 | "Every cache bets on these two habits. Many programs have them, and then the hit rate is high." | Professor → explaining. Both strips pulse green. |
| 8 | "Then why not make the TLB huge, and keep every translation in it?" | Student → curious. TLB table and both strips `FadeOut`. Tip card "Use caching when possible" slides in at (2.6, 0.4) (out: #10) with two icons: neighbouring cells ("space") and `loop_arrow` ("time"). |
| 9 | "Physics. A fast cache has to be small, close to the processor. A big one is a slow one, which defeats the purpose." | Professor → thinking. The card's body line writes: "Fast caches must be small." |
| 10 | "So we're stuck with small, fast caches, and the question is how to use them well." | Tip card slides out; page grid and a[ ] cells `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Readout | S07 | #1 | `FadeOut` |
| Page brackets | #2 | #4 | `FadeOut` |
| 32-byte page outlines | #4 | #5 | `FadeOut` |
| 4KB label | #5 | #6 | `FadeOut` |
| Strip 1 (from S07), strip 2 | S07 / #6 | #8 | `FadeOut` |
| TLB table + rows | S06 | #8 | `FadeOut` |
| Tip card | #8 | #10 | `slide_out` |
| Page grid + a[ ] cells | S06 | #10 | `FadeOut` |
| Docked term "temporal locality" | #6 | + 2 s | fades by itself |

**Characters:** Student curious; Professor explaining → thinking.
**Bridge:** "the first time the program ever touched this array" → "But why seventy?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); empty center.

### S09 — Hardware handles the miss   (beats: B07, first half) · ~0:50
**Purpose:** two options for who handles a miss; hardware-managed TLBs (CISC, x86, CR3) must know the table's place and format.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); empty center.
**Layout:** the translation stage is rebuilt (CPU (−4.6, 1.1) labelled "x86", MMU box with TLB rows "6→3", "7→6",
physical memory with page table). Inside the MMU box under the TLB: a register cell "CR3" (font 18) at (−0.7, 0.25),
with an arrow to the page-table region. Two option tags at (−0.7, −1.0): "hardware?" and "OS?" (font 24) side by side.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So far the hardware did all the work on a miss. But that's a choice, and it brings us to a question every TLB must answer: who handles a miss, the hardware or the OS?" | The stage `FadeIn` (stays → hand-off). The two option tags `FadeIn` (out: #2). |
| 2 | "In the old days, chips had big, complex instruction sets, called CISC, and their designers didn't much trust those sneaky OS people." | Tags `FadeOut`. A "CISC" tag (font 20) under the CPU (out: S10 #1). Professor → happy. |
| 3 | "So the hardware handled the miss entirely. That's a hardware-managed TLB." | Term note: *hardware-managed TLB*. A miss chip "8 \| 4" enters (TLB red); a glow crawls along a dashed path from the box into the page table (path out: #5). |
| 4 | "To do it, the hardware must know exactly *where* the page table is, through a page-table base register, and its *exact format*." | The CR3 cell `FadeIn` in the box with an arrow to the page table (out: S10 #1); a small closed `Padlock` beside the page table labelled "fixed format" (font 16) (out: S10 #1). |
| 5 | "Intel x86 works this way: the register is called CR3, and the table has a fixed format we'll see next episode." | The walk finishes: the PTE copies into the TLB (row "8 → 5", stays → hand-off); the chip replays, hits, goes on and `FadeOut`. The dashed path `FadeOut`. `ep_tag("→ Ep. 20")` flashes under the padlock (in-and-out). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Stage (CPU, MMU box, TLB with rows, memory) | #1 | stays → hand-off | — |
| Option tags | #1 | #2 | `FadeOut` |
| "CISC" tag | #2 | S10 #1 | `Transform` into "RISC" |
| Miss chip | #3 | #5 | `FadeOut` on arrival |
| Dashed walk path | #3 | #5 | `FadeOut` |
| CR3 cell + arrow | #4 | S10 #1 | `FadeOut` |
| Padlock + "fixed format" | #4 | S10 #1 | `FadeOut` |
| TLB row "8→5" | #5 | stays → hand-off | — |
| `ep_tag` | #5 | #5 | `FadeOut` |
| Docked term | #3 | + 2 s | fades by itself |

**Characters:** Student curious; Professor thinking → happy.
**Bridge:** "how to use them well" → "So far the hardware did all the work on a miss. But that's a choice…".
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); stage with CPU label "x86", "CISC" tag, CR3 cell + arrow, padlock "fixed format", TLB rows "6→3", "7→6", "8→5".

### S10 — The OS handles the miss   (beats: B07, second half) · ~1:00
**Purpose:** software-managed TLB: exception, trap handler, privileged TLB write, return-from-trap retries the *same* instruction; wired entries prevent endless misses; flexibility and simplicity.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); stage with CPU label "x86", "CISC" tag, CR3 cell + arrow, padlock "fixed format", TLB rows "6→3", "7→6", "8→5".
**Layout:** `UserKernelBoundary` at y = −0.45 from x −4.8 to 4.8 (user above, kernel below). Handler box "TLB miss
handler" (`handler_box`, 2.6 × 0.7) at (−0.7, −1.3). Later, in the same place: a 3-line listing "load / add / store"
(mono 18) with two small arrows; then a `loop_arrow` (r 0.4) with the label "miss → miss → …".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Later, simpler RISC chips, like MIPS and SPARC, made a different choice: a software-managed TLB." | "CISC" `Transform`s into "RISC"; CPU label → "MIPS"; CR3 cell, arrow, padlock `FadeOut`. Term note: *software-managed TLB*. |
| 2 | "On a miss, the hardware just raises an exception. The CPU switches to kernel mode and jumps to a trap handler, code in the OS." | The boundary draws (out: #4). A chip "9 \| 2" misses (TLB red); a red exception flag pops at the box and crosses the boundary (flag + chip out: #3); the handler box `FadeIn` (out: #4). |
| 3 | "The handler looks up the page table, updates the TLB with special privileged instructions, and returns from the trap. The hardware retries, and the instruction hits." | Arrow handler → page table (flash), then handler → TLB: row 4 writes "9 → 2" with a tiny padlock on the arrow (row stays → hand-off; arrows out: #4). A return arrow crosses back up; the chip replays and hits (green), goes to memory, `FadeOut`; the flag `FadeOut`. |
| 4 | "Wait. After a system call we return to the instruction *after* the trap. Here we go back to the same one?" | Student → curious. Boundary, handler and arrows `FadeOut`. The listing `FadeIn` at (−0.7, −1.3) (out: #6): a grey arrow "syscall" from line 1 to line 2; then a red arrow "TLB miss" curls from line 1 back to line 1. |
| 5 | "Sharp. A TLB-miss trap must resume at the instruction that *caused* it, so the hardware saves a different program counter." | Professor → proud. The red arrow pulses. |
| 6 | "And what if the miss handler itself misses in the TLB?" | Student → confused. Listing `FadeOut`; `loop_arrow` with "miss → miss → …" `FadeIn` and spins (out: #8). |
| 7 | "Then you get an infinite chain of misses. The OS avoids it: keep the handler in physical memory that is unmapped, never translated, or reserve a few permanent TLB entries for it. Those are called wired translations, and they always hit." | Professor → worried. TLB rows 1–2 get a small closed `Padlock` each and the label "wired" (font 16, right of the TLB) (out: #8). Term note: *wired*. The loop arrow stops and greys. |
| 8 | "Why bother? Flexibility: the OS can use any data structure it likes for the page table, without changing the hardware. And simplicity: on a miss, the hardware does almost nothing." | Professor → explaining. Loop arrow, padlocks, "wired" `FadeOut`. Then CPU, MMU box, memory, "RISC" tag `FadeOut`; the TLB table (with its rows) stays and glides to (−1.8, 0.6) (→ hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| "CISC" → "RISC" tag | S09 | #8 | `FadeOut` |
| CR3 cell, arrow, padlock | S09 | #1 | `FadeOut` |
| Boundary | #2 | #4 | `FadeOut` |
| Exception flag, chip | #2 | #3 | `FadeOut` |
| Handler box + its arrows | #2–#3 | #4 | `FadeOut` |
| TLB row "9→2" | #3 | stays → hand-off | — |
| Listing + arrows | #4 | #6 | `FadeOut` |
| Loop arrow + label | #6 | #8 | `FadeOut` |
| Wired padlocks + label | #7 | #8 | `FadeOut` |
| CPU, MMU box, memory | S09 | #8 | `FadeOut` |
| TLB table + 4 rows | S03 | stays → hand-off | — |
| Docked terms | #1, #7 | + 2 s | fade by themselves |

**Characters:** Student curious → confused; Professor proud → worried → explaining.
**Bridge:** "…a fixed format we'll see next episode." → "Later, simpler RISC chips… made a different choice".
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); TLB table (4 rows VPN \| PFN: 6→3, 7→6, 8→5, 9→2) at (−1.8, 0.6).

### S11 — What's in an entry   (beats: B08) · ~1:00
**Purpose:** TLB size, fully associative parallel search, entry = VPN | PFN | other bits; TLB valid ≠ PTE valid.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); TLB table (4 rows VPN \| PFN: 6→3, 7→6, 8→5, 9→2) at (−1.8, 0.6).
**Layout:** the TLB grows to 8 rows with columns VPN | PFN | valid | prot (width 4.4, x −4.0 … 0.4, rows 0.3, y −0.8 … 2.1).
"32 · 64 · 128 entries" (font 20) under the table at (−1.8, −1.15). Aside card (width 5.2) at (3.6, 0.4).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now let's open the TLB and look inside. A typical TLB has thirty-two, sixty-four, or a hundred and twenty-eight entries." | The table grows to 8 rows (new rows empty, valid 0) and gains the "valid" and "prot" columns (`Transform`) (stays → hand-off). Size label writes (out: #2). |
| 2 | "And it is fully associative: a translation can sit in any entry, and the hardware searches all of them in parallel." | Size label `FadeOut`. A VPN chip "8" arrives at the left; all 8 rows flash at once; row "8" stays green. Term note: *fully associative*. Chip `FadeOut`. |
| 3 | "That's why each entry stores both halves: the VPN *and* the PFN. Since a translation could be anywhere, the VPN is how the hardware recognizes it." | The VPN column `Indicate`s, then the PFN column. |
| 4 | "Then come the other bits. A valid bit: does this entry hold a translation at all?" | The valid column `Indicate`s (1 for rows 1–4, 0 below). |
| 5 | "Protection bits, as in the page table: code might be read and execute, heap read and write." | prot cells write "r-x", "rw-", "rw-", "rw-" for rows 1–4. |
| 6 | "And a few more we'll meet shortly, like an address-space identifier and a dirty bit." | A dashed empty column "…" appears at the right edge of the table (out: S12 #1). |
| 7 | "Valid? The page table already had a valid bit." | Student → confused. |
| 8 | "A different one, and a common mistake. An invalid page-table entry means the process never allocated that page: touching it is a bug, and the OS usually kills the process." | Professor → explaining. Aside card "TLB valid bit ≠ page-table valid bit" slides in at (3.6, 0.4) (out: #9): top half, a PTE row "valid 0" with an `x_mark` and "process killed" (font 16). |
| 9 | "An invalid TLB entry just means the slot is empty. At boot, every TLB entry starts invalid, and fills up as programs run." | Card's bottom half: a TLB row "valid 0" labelled "empty slot". Then the card slides out. The TLB's empty rows `Indicate` softly. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| TLB (8 rows, VPN \| PFN \| valid \| prot) | S03 (grown #1) | stays → hand-off | — |
| Size label | #1 | #2 | `FadeOut` |
| VPN chip | #2 | #2 | `FadeOut` |
| Dashed "…" column | #6 | S12 #1 | `FadeOut` |
| Aside card | #8 | #9 | `slide_out` |
| Docked term | #2 | + 2 s | fades by itself |

**Characters:** Student confused; Professor explaining.
**Bridge:** "…the hardware does almost nothing." → "Now let's open the TLB and look inside."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); TLB (8 rows, 4 filled, columns VPN \| PFN \| valid \| prot, dashed "…" column) at (−1.8, 0.6).

### S12 — Context switches   (beats: B09) · ~1:10
**Purpose:** two processes' VPN 10 collide in the TLB; crux 2; the flush fixes it at the cost of cold misses.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); TLB (8 rows, 4 filled, columns VPN \| PFN \| valid \| prot, dashed "…" column) at (−1.8, 0.6).
**Layout:** the TLB becomes the book's 4-row table (VPN | PFN | valid | prot, width 4.4) at (0.6, 0.8) (x −1.6 … 2.8).
P1 (coral, scale 0.6) at (−4.4, 1.3), P2 (mint, scale 0.6) at (−4.4, −0.4). A VPN chip "10" enters from the left at
(−2.4, 0.8). A small `HitMissStrip` (6 marks) at (0.6, −1.1) for the cold misses.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "That valid bit is about to be useful, because there's a new problem. The TLB holds translations that only make sense for the process that is running right now." | Dashed column `FadeOut`. The TLB `Transform`s into the 4-row book table at (0.6, 0.8), all rows "— \| — \| 0 \| —" (stays → hand-off). P1 `FadeIn` (running) (stays → hand-off). |
| 2 | "Say process one is running, and its virtual page ten lives in physical frame one hundred." | Row 1 writes "10 \| 100 \| 1 \| rwx" with a coral tint (stays → hand-off). |
| 3 | "The OS switches to process two, whose virtual page ten lives in frame one hundred seventy." | P1 → ready; P2 `FadeIn` (running) (stays → hand-off). Row 3 writes "10 \| 170 \| 1 \| rwx", mint tint (stays → hand-off). |
| 4 | "If both entries sit in the TLB, VPN ten points to frame one hundred *and* to frame one hundred seventy, and the hardware cannot tell which entry belongs to whom." | The chip "10" arrives (out: #5); rows 1 and 3 both flash; a "?" pops between them at the table's right (out: #5). |
| 5 | "Which gives us our second crux: how to manage TLB contents on a context switch? When context-switching between processes, the translations in the TLB for the last process are not meaningful to the about-to-be-run process." | Chip, "?", TLB, P1, P2 `FadeOut` (to clear the center). The old crux strip `FadeOut`. Crux card 2 writes at (0, 0.4) (`say_crux`, custom lead-in). |
| 6 | "What should the hardware or OS do in order to solve this problem?" | Subtitle fades in; the card docks to the strip (stays → hand-off). |
| 7 | "Easy. Empty the TLB on every switch." | Student → excited. TLB (rows 1, 3 filled), P1 (ready), P2 (running) `FadeIn` in their places. |
| 8 | "That works, and it's called a flush: set every valid bit to zero. A software-managed system has a privileged instruction for it; a hardware-managed one can flush whenever the page-table base register changes. No process ever sees a wrong translation." | Professor → thinking. Term note: *flush*. A wipe sweeps down the table: valid bits → 0, rows grey out. |
| 9 | "But each time a process runs, it starts cold, and misses on every page it touches. Switch often, and that adds up." | Professor → worried. The strip `FadeIn` and stamps six red misses while P2 runs (out: S13 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Dashed "…" column | S11 | #1 | `FadeOut` |
| TLB (4-row book table) | S03 | #5, back #7; stays → hand-off | `FadeOut` / `FadeIn` |
| P1, P2 | #1, #3 | #5, back #7; stays → hand-off | `FadeOut` / `FadeIn` |
| Chip "10", "?" | #4 | #5 | `FadeOut` |
| Crux strip 1 | S02 | #5 | `FadeOut` |
| Crux card 2 → strip | #5 | stays → hand-off (out S14 #2) | — |
| Cold-miss strip | #9 | S13 #1 | `FadeOut` |
| Docked term | #8 | + 2 s | fades by itself |

**Characters:** Student excited (#7); Professor thinking → worried.
**Bridge:** "every TLB entry starts invalid" → "That valid bit is about to be useful".
**Ends with:** badge; crux strip 2 "How to manage TLB contents on a context switch?"; hosts in corner mode (Student excited, Professor worried); TLB book table (all valid 0, greyed) at (0.6, 0.8); P1 (ready) (−4.4, 1.3), P2 (running) (−4.4, −0.4); strip of six red marks at (0.6, −1.1).
**Implementation notes:** card question = "How to manage TLB contents on a context switch?"; subtitle = "When context-switching between processes, the translations in the TLB for the last process are not meaningful to the about-to-be-run process. What should the hardware or OS do in order to solve this problem?" (the subtitle is read across rows 5–6: write the whole subtitle in row 6's sub_anims; row 5's lead-in reads question + first sentence). If `say_crux` can't split it that way, read the question in #5 and the full subtitle in #6 (script narration unchanged in content).

### S13 — Name tags: the ASID   (beats: B10) · ~0:55
**Purpose:** an ASID column lets processes share the TLB; a privileged register holds the current ASID; two entries may share a frame.
**Starts with:** badge; crux strip 2 "How to manage TLB contents on a context switch?"; hosts in corner mode (Student excited, Professor worried); TLB book table (all valid 0, greyed) at (0.6, 0.8); P1 (ready) (−4.4, 1.3), P2 (running) (−4.4, −0.4); strip of six red marks at (0.6, −1.1).
**Layout:** the table gains an ASID column (width 5.3, x −1.6 … 3.7). Register "current ASID: 1" (mono 20, boxed) at (−3.2, −1.45).
A small physical column (1.0 × 2.4) at (5.0, 0.9) with one frame "101" (PFN label inside) for the sharing rows.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So flushing is correct but wasteful. To share the TLB across context switches instead, some hardware adds one more field to each entry: an address space identifier, or ASID." | Cold-miss strip `FadeOut`. An ASID column slides into the table's right side. Term unveil: *ASID*. |
| 2 | "Think of it as a process ID, but shorter. Eight bits, say, instead of thirty-two." | Professor → explaining. Label "8 bits vs. a 32-bit PID" (font 18) under the table at (1.05, −0.6) (out: #3). |
| 3 | "Now the two entries are VPN ten, ASID one, frame one hundred, and VPN ten, ASID two, frame one hundred seventy. No confusion." | Label `FadeOut`. Rows 1 and 3 refill (valid 1) with ASID "1" (coral) and "2" (mint). |
| 4 | "The hardware also needs to know who is running, so on every context switch the OS sets a privileged register to the current ASID." | Register `FadeIn` reading "2" (P2 running) (out: #6); a chip "10" enters: only row 3 lights green. Then P2 → ready, P1 → running, the register flips to "1", the chip re-enters: only row 1 lights (chip out with each lookup). |
| 5 | "One more curiosity. Two entries can point to the *same* frame: process one maps its page ten, process two its page fifty, both to frame one hundred one, both read and execute." | Rows 1 and 3 `Transform` to "10 \| 101 \| 1 \| r-x \| 1" and "50 \| 101 \| 1 \| r-x \| 2". The physical column `FadeIn` (out: #6); two arrows (coral, mint) from the rows' PFN cells to frame 101 (out: #6). |
| 6 | "That is sharing: two processes using one copy of a code page, like a shared library, which saves physical memory." | Frame 101 gets the label "shared code" (font 16, left of it; out with the column). Hold 1 s, then TLB, P1, P2, register, column, arrows `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Cold-miss strip | S12 | #1 | `FadeOut` |
| TLB (+ ASID column) | S03 | #6 | `FadeOut` |
| P1, P2 | S12 | #6 | `FadeOut` |
| "8 bits" label | #2 | #3 | `FadeOut` |
| Register | #4 | #6 | `FadeOut` |
| Lookup chips | #4 | #4 | `FadeOut` |
| Physical column + "shared code" | #5 | #6 | `FadeOut` |
| Arrows ×2 | #5 | #6 | `FadeOut` |

**Characters:** Professor worried → explaining; Student excited → curious (#4).
**Bridge:** "Switch often, and that adds up." → "So flushing is correct but wasteful."
**Ends with:** badge; crux strip 2; hosts in corner mode (Student curious, Professor explaining); empty center.

### S14 — Who gets evicted?   (beats: B11) · ~1:05
**Purpose:** a full TLB must evict; crux 3; LRU vs random; the n+1 loop that defeats LRU.
**Starts with:** badge; crux strip 2; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** a 4-entry TLB (VPN | PFN, width 2.2) at (−3.4, 0.7). Five page tiles 1–5 (0.5 squares, gold outline) on a ring
(radius 0.9) centered (2.6, 1.1) with a `loop_arrow` in its middle. Two `HitMissStrip`s (10 marks, 0.3) at (0.9, −0.75)
("LRU", label left at x −1.2) and (0.9, −1.45) ("random"). A `Spotlight` (core) above the TLB for the eviction choice.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "One last issue, the one every cache has. The TLB is small. When it's full and a new translation arrives, an old one has to go. That's cache replacement." | The 4-entry TLB `FadeIn` full (rows 1–4) (out: #2); tile "5" slides toward it and bumps (out: #2). |
| 2 | "And so, a third crux: how to design TLB replacement policy?" | TLB, tile `FadeOut`. Crux strip 2 `FadeOut`. Crux card 3 writes at (0, 0.4) (`say_crux`, custom lead-in). |
| 3 | "Which TLB entry should be replaced when we add a new TLB entry? The goal, of course, being to minimize the miss rate, or increase hit rate, and thus improve performance." | Subtitle fades in; the card docks to the strip (stays → hand-off). |
| 4 | "We'll study these policies properly when we get to swapping pages to disk. For now, two classics." | TLB (rows 1–4) `FadeIn` again (out: #10); `ep_tag("→ Ep. 22")` flashes under it (in-and-out). |
| 5 | "Evict the least-recently-used entry, LRU, betting on locality." | Term note: *LRU*. The spotlight `FadeIn` above the TLB (out: #8) and its beam lands on row 1 (oldest); small age numbers "4 3 2 1" right of the rows (out: #8). |
| 6 | "Or evict one at random." | The beam hops to row 3, then row 2 (random). |
| 7 | "Random? That sounds lazy." | Student → confused. |
| 8 | "Lazy, simple, and sometimes smarter. Take a TLB with four entries, and a loop over five pages." | Professor → happy. Spotlight and ages `FadeOut`. TLB rows clear. The ring of five tiles and the loop arrow `FadeIn` (out: #10). The two empty strips with labels `FadeIn` (out: #10). |
| 9 | "LRU always throws out exactly the page we need next: every access misses." | Fast simulation: a cursor goes round the ring 1→5→1→5; each access writes into the TLB, evicting the oldest row; the LRU strip stamps ten red marks. |
| 10 | "Random does much better." | TLB rows clear; second run with fixed "random" evictions (5 evicts row 3; 3 evicts row 4; 4 evicts row 1): the random strip stamps M M M M M H H M M H. Hold 1 s; then TLB, ring, loop arrow, strips, labels `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| TLB (4 rows) | #1, back #4 | #2, #10 | `FadeOut` |
| Tile "5" (bump) | #1 | #2 | `FadeOut` |
| Crux strip 2 | S12 | #2 | `FadeOut` |
| Crux card 3 → strip | #2 | stays → hand-off (out S17 #1) | — |
| `ep_tag` | #4 | #4 | `FadeOut` |
| Spotlight + age numbers | #5 | #8 | `FadeOut` |
| Ring of tiles + loop arrow | #8 | #10 | `FadeOut` |
| Strips ×2 + labels | #8 | #10 | `FadeOut` |
| Docked term | #5 | + 2 s | fades by itself |

**Characters:** Student curious → confused; Professor explaining → happy.
**Bridge:** "…which saves physical memory." → "One last issue, the one every cache has."
**Ends with:** badge; crux strip 3 "How to design TLB replacement policy?"; hosts in corner mode (Student confused, Professor happy); empty center.
**Implementation notes:** card question = "How to design TLB replacement policy?"; subtitle = "Which TLB entry should be replaced when we add a new TLB entry? The goal: minimize the miss rate (or increase hit rate) and thus improve performance." Narration reads the script wording; keep the card text identical to what is spoken (use the script wording on the card).

### S15 — A real TLB: MIPS R4000   (beats: B12) · ~1:05
**Purpose:** Figure 19.4: the fields of a real entry, and privileged TLB instructions.
**Starts with:** badge; crux strip 3; hosts in corner mode (Student confused, Professor happy); empty center.
**Layout:** title "MIPS R4000 TLB entry" (font 24) at (0, 2.15). `MipsEntry`: two rows of 32 bit-cells (0.28 × 0.42) at
y 1.35 and 0.85 (x −4.48 … 4.48). Row 1: VPN (19 cells), G (1), unused grey (4), ASID (8). Row 2: unused (2), PFN (24),
C (3), D (1), V (1), unused (1). Bit-count tags under fields (font 16) at y 0.4. Instruction chips "TLBP", "TLBR",
"TLBWI", "TLBWR" (mono 20) along y −0.5 at x −3.0, −1.2, 0.6, 2.4, captions under them (font 14) at y −0.95, and a
`Padlock` at (4.0, −0.5). A Process (PROCESS_COLORS[3], scale 0.5) at (−4.2, −1.4) for the last row.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's see how all these pieces look in a real chip: the MIPS R4000, which uses a software-managed TLB." | Title and empty entry rows `Create` (out: #11). |
| 2 | "It has a thirty-two-bit address space with four-kilobyte pages, so you'd expect a twenty-bit VPN." | The VPN field lights coral with a tag "20?" (out: #3). |
| 3 | "But only nineteen bits: user addresses only use half the address space; the rest is for the kernel." | Tag `Transform`s to "19 bits" (out: #11). |
| 4 | "The PFN has twenty-four bits, enough for sixty-four gigabytes of physical memory." | PFN field lights blue; tag "24 bits → 64 GB" (out: #11). |
| 5 | "Then the bits we know. A global bit, for pages shared by every process: if it's set, the ASID is ignored. An eight-bit ASID." | G lights, then ASID with tag "8 bits" (out: #11). |
| 6 | "Eight bits is only two hundred fifty-six processes. What if more are running?" | Student → curious. A small "256?" tag pops by the ASID field (out: #7). |
| 7 | "Good question. I'll leave it with you." | Professor → thinking. "256?" `FadeOut`. |
| 8 | "A dirty bit, set when the page has been written. A valid bit. Three coherence bits, for how the hardware caches the page." | D, V, C light in turn (unused cells stay grey). |
| 9 | "Some slots are reserved for the OS, set with a *wired* register." | Tag "wired register" (font 18) at (0, 0.0) (out: #10). |
| 10 | "And four instructions to manage it all: probe, read, write a given entry, write a random entry. All privileged." | Tag `FadeOut`. The four chips and captions `FadeIn` one by one (out: #11); the padlock closes beside them (out: #11). |
| 11 | "Imagine what a user process could do if it could rewrite the TLB: just about anything." | The Process `FadeIn`, hops toward the chips, the padlock shakes red, the Process bounces back. Then everything (entry, tags, title, chips, padlock, Process) `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Title + entry rows + field fills | #1–#8 | #11 | `FadeOut` |
| "20?" tag | #2 | #3 | `Transform` into "19 bits" |
| Bit tags (19, 24/64 GB, 8) | #3–#5 | #11 | `FadeOut` |
| "256?" tag | #6 | #7 | `FadeOut` |
| "wired register" tag | #9 | #10 | `FadeOut` |
| Instruction chips + captions, padlock | #10 | #11 | `FadeOut` |
| Process | #11 | #11 | `FadeOut` |

**Characters:** Student curious; Professor happy → thinking.
**Bridge:** "Random does much better." → "Let's see how all these pieces look in a real chip".
**Ends with:** badge; crux strip 3; hosts in corner mode (Student curious, Professor thinking); empty center.

### S16 — RAM isn't always RAM   (beats: B13) · ~1:00
**Purpose:** the payoff (hits stream through), its limit (TLB coverage, bigger pages), Culler's Law, the cache-ordering catch.
**Starts with:** badge; crux strip 3; hosts in corner mode (Student curious, Professor thinking); empty center.
**Layout:** translation stage as in S03 (CPU, MMU box with TLB 4 rows "6→3", "7→6", "8→5", "9→2", physical memory with
page table). Coverage bracket right of the TLB inside the box. Tip card (width 6.0, height ≤ 1.2) at (−0.7, −1.2).
A small "cache" box (0.9 × 0.6, `MEM_COLOR` outline) at (2.3, 1.0) for the last rows.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So here's the big picture. With a small TLB on the chip, most memory references never touch the page table." | The stage `FadeIn` (out: #9). Five chips stream CPU → TLB (green) → memory, each `FadeOut` on arrival. |
| 2 | "In the common case, a program runs almost as if memory weren't virtualized at all." | The page-table region dims to 0.3; the TLB box glows softly. |
| 3 | "But not every program. If a program touches more pages in a short time than the TLB can hold, it misses again and again." | Chips with scattered VPNs (12, 3, 15, 1, 10…) arrive: the TLB flashes red each time and its rows churn; the page-table region lights up again with each detour. |
| 4 | "That's called exceeding the TLB coverage." | Term note: *TLB coverage*. A bracket "coverage: 4 pages" (font 16) beside the TLB rows (out: #6). |
| 5 | "One fix, for the next episode: bigger pages, so each entry covers more memory. Database systems love this." | The bracket's label `Transform`s to "4 big pages"; `ep_tag("→ Ep. 20")` flashes (in-and-out). |
| 6 | "The book has a law for it, named after David Culler: RAM isn't always RAM." | Professor → explaining. Bracket `FadeOut`. Tip card "RAM isn't always RAM (Culler's Law)" slides in at (−0.7, −1.2) (out: #8). |
| 7 | "Random-access memory sounds like every byte costs the same. With a TLB, a page that isn't mapped right now can cost you a lot." | The card's body line writes: "Unmapped pages cost a TLB miss." |
| 8 | "And one more catch: the TLB sits right in the CPU's path. If the caches are indexed by physical address, translation has to happen *before* every cache access." | Tip card slides out. The cache box `FadeIn` between the MMU and memory (out: #9); numbers "1" on the TLB and "2" on the cache light in order. |
| 9 | "There are clever ways around it, like caches indexed by virtual address, but that's a story for hardware designers." | Hold 1 s; then stage, cache box and numbers `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Stage (CPU, MMU box, TLB, memory) | #1 | #9 | `FadeOut` |
| Chips | #1, #3 | same rows | `FadeOut` on arrival |
| Coverage bracket + label | #4 | #6 | `FadeOut` |
| `ep_tag` | #5 | #5 | `FadeOut` |
| Tip card | #6 | #8 | `slide_out` |
| Cache box + order numbers | #8 | #9 | `FadeOut` |
| Docked term | #4 | + 2 s | fades by itself |

**Characters:** Student curious; Professor thinking → explaining.
**Bridge:** "…just about anything." → "So here's the big picture."
**Ends with:** badge; crux strip 3; hosts in corner mode (Student curious, Professor explaining); empty center.

### S17 — Recap   (beats: B14) · ~0:35
**Purpose:** five takeaways.
**Starts with:** badge; crux strip 3; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** header "Recap" (`VIRT`, 34) at (−3.6, 2.2). Lines left-aligned at x = −4.6 (font 22), y = 1.45, 0.75, 0.05, −0.65, −1.35. Icons at x = 4.0, same rows.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, today:" | Crux strip `FadeOut`. Hosts → neutral. Header writes (stays → hand-off). |
| 2 | "Paging needs an extra memory access per reference. A TLB, a small hardware cache of translations, removes it in the common case." | "1. TLB: a cache of translations" + mini TLB table icon. |
| 3 | "On a hit, the PFN comes straight from the TLB. On a miss, the page table is walked, the TLB is updated, and the instruction is retried." | "2. Hit: one trip. Miss: walk, insert, retry" + green/red mark pair. |
| 4 | "TLBs work because programs have spatial and temporal locality." | "3. Spatial + temporal locality" + mini page grid. |
| 5 | "Misses are handled by the hardware, or by an OS trap handler." | "4. Miss handled by hardware or OS" + red exception flag. |
| 6 | "Context switches need a flush or ASIDs; a full TLB needs a replacement policy, like LRU or random." | "5. Flush or ASIDs; LRU or random" + coral/mint ASID tags. Hold 1.5 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux strip 3 | S14 | #1 | `FadeOut` |
| Header, 5 lines, 5 icons | #1–#6 | stays → hand-off (out S18 #1) | — |

**Characters:** both neutral.
**Bridge:** "…a story for hardware designers." → "So, today:" sums up.
**Ends with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.

### S18 — Teaser: tables too big   (beats: B15) · ~0:25
**Purpose:** hook into 20: page tables are huge and mostly empty.
**Starts with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.
**Layout:** dialogue mode. A tall page-table column (p18 page table, 1.2 × 2.2) at (0, 1.1), most rows dim/invalid,
three valid rows lit. Copies (one per process, coral/mint/gold frames) stack behind it, each offset (+0.12, +0.1).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So translation is fast now. Is paging finished?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. |
| 2 | "Speed, yes. But remember how *big* a page table is: one entry for every virtual page, for every process. Most of them empty." | Professor → worried. The page-table column grows tall (out: #4); its invalid rows dim; two copies slide in behind it (out: #4). |
| 3 | "Megabytes of nothing." | Student → frustrated. The dim rows `Indicate` in `DIM`. |
| 4 | "Next time we shrink them: advanced page tables." | Professor → proud. Everything (columns, hosts, badge) `FadeOut`. End card: `VIRT` dot + "Next: 20 · Advanced Page Tables" (stays, episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S17 | #1 | `FadeOut` |
| Page-table column + copies | #2 | #4 | `FadeOut` |
| Hosts, badge | S01 | #4 | `FadeOut` |
| End card | #4 | stays (episode end) | — |

**Characters:** Student curious → frustrated; Professor worried → proud.
**Bridge:** recap's "a replacement policy, like LRU or random" → the Student: "So translation is fast now. Is paging finished?"
**Ends with:** end card alone ("Next: 20 · Advanced Page Tables").

## New assets needed
- **`ostep_lib/props/p19_tlb.py`** (owner 19):
  - `HIT_COLOR`, `MISS_COLOR`.
  - `TLB(rows=4, columns=("VPN", "PFN"), col_widths, row_h, font_size)`: a table with a header row; `set_row(i, values,
    color=None)` / `set_row_now`, `clear_row(i)`, `clear_rows()`, `flash_row(i, color)`, `flash_all(color)`,
    `search(hit_row=None)` (all rows flash in parallel, hit row stays green), `flush()` (valid → 0, rows grey),
    `add_column(name)` (animation that widens the table), `row_point(i)`, `cell(i, col)`, `entry_point()`, `exit_point()`.
  - `TLBBox(tlb)`: the MMU rounded box (episode-15 look) with an "MMU" tag, holding the TLB.
  - `HitMissStrip(n, cell)`: `stamp(i, hit)` (green "H" / red "M"), `regroup(groups)`, `pulse(hits=True)`.
  - `TripCounter()`: "memory trips: n"; `tick()`, `reset()`.
  - `MipsEntry()`: Figure 19.4's two 32-cell rows with fields; `field(name)`, `light(name, color)`.
  - `PageGrid` (Figure 19.2: 16 rows × 4 offset cells, VPN labels) only if p18 has no fitting paged-address-space prop.
- From **p18** (`p18_paging.py`, not owned here): page table / paged physical memory and the VPN | offset chip. Imported, not copied.

## Open questions
- **PFNs in the array example** (6→3, 7→6, 8→5) are invented; the book gives none.
- **Crux 2 and 3 cards** need the center: the scene is cleared under the card and restored after (S12) or the card comes first (S14). Alternative: strip-only swaps (read aloud), without a card.
- **S15 (MIPS)** is the easiest cut if the episode is too long.
- **Episode 18's props** were not known when this was written; positions of the page table/physical memory may change to fit `p18_paging.py`.
