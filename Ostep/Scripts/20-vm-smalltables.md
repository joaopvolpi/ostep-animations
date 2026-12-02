# 20 — Paging: Smaller Tables
> Section: Virtualization · Source: Ostep/Chapters/20-vm-smalltables.pdf · Est. duration: ~18:00 (~2,650 spoken words at 150 wpm; draft render 18.0 min)

## Logline
Paging solved fragmentation, but a plain linear page table costs four megabytes per process, mostly spent describing memory nobody uses. This episode tries bigger pages, a paging-and-segments hybrid, and finally the **multi-level page table**: a tree that simply doesn't allocate the empty parts, at the price of an extra memory access on a TLB miss.

## Learning goals
- After watching, the viewer can compute the size of a linear page table (32-bit space, 4KB pages, 4-byte PTEs → 4MB) and explain why most of it is wasted.
- Explain why bigger pages shrink the table but bring back internal fragmentation.
- Describe the hybrid of paging and segmentation (one page table per segment, base points to the table, bounds = number of valid pages) and its two problems.
- Build a two-level page table: page directory, PDEs with a valid bit and PFN, PD index and PT index taken from the VPN, and translate the book's example `0x3F80` → `0x0DC0` by hand.
- Name the **time-space trade-off** (two memory loads on a TLB miss, more complexity), and recognize deeper trees, inverted page tables and swapping page tables to disk as other points in the design space.

## Concepts covered
| Term | Definition (book's wording or faithful paraphrase) | Beat |
|---|---|---|
| Linear page table | A simple array of PTEs indexed by VPN, one per process; 2^20 entries × 4 bytes = 4MB for a 32-bit space with 4KB pages. | B01, B03 |
| Bigger pages | Use larger pages (16KB) so there are fewer VPNs and fewer PTEs; table shrinks by the same factor. | B04 |
| Internal fragmentation (callback) | Waste *within* each page, because programs use only bits of each big page. | B04 |
| Multiple page sizes (aside) | Architectures supporting e.g. 4MB pages next to 4KB ones; mainly to reduce TLB pressure, not table size. | B04 |
| Invalid entries | PTEs with valid = 0: most of a linear table for a sparse address space. | B05 |
| Hybrid | Combining two good but different approaches to get the best of both (paging + segments, Multics / Jack Dennis). | B06 |
| Per-segment page table | One page table per segment (code, heap, stack); the segment's base register holds the physical address of that table, the bounds register the number of valid pages. | B06, B07 |
| Segment bits (SN) | Top two bits of the virtual address select the segment (01 code, 10 heap, 11 stack). | B07 |
| Multi-level page table | Chop the linear table into page-sized units; don't allocate pages of PTEs that are entirely invalid; track the rest with a page directory. It turns the table into a tree. | B09 |
| Page directory | A table with one entry per page of the page table, saying where that page is, or that it holds no valid PTEs. | B09 |
| Page directory entry (PDE) | Minimally a valid bit and a PFN; valid means at least one PTE in the page it points to is valid. | B10 |
| Level of indirection | The directory points to pieces of the page table, so those pieces can live anywhere in physical memory. | B11 |
| Time-space trade-off | A smaller table costs time: two memory loads on a TLB miss instead of one (and more complexity). | B12 |
| Page-directory index / page-table index | The top bits of the VPN index the directory; the next bits index the chosen page of PTEs. | B14 |
| Deeper trees | When the directory itself spans many pages, split it and add another level on top. | B16 |
| Inverted page table | One table for the whole system, one entry per physical page: which process and which virtual page uses it; searched with a hash table. | B18 |
| Kernel virtual memory / swapping page tables | Page tables placed in kernel virtual memory so parts can be swapped to disk under memory pressure. | B19 |

## Script

### B01 — Four megabytes of nothing  `cold open` (~0:45)
**Student** (excited): Paging is great. Fixed-size pages, no external fragmentation, any page can go anywhere. And now the TLB makes it fast.

**Professor** (thinking): It is great. But let's redo the arithmetic from two episodes ago. A thirty-two bit address space. Four-kilobyte pages. That's about one million virtual pages.

**Student** (curious): One million entries in the page table.

**Professor** (explaining): Four bytes per entry. So the page table of a single process is four megabytes.

**Student** (surprised): Per process?

**Professor** (worried): Per process. Run a hundred processes, which is not unusual on a modern system, and you've spent hundreds of megabytes of memory just on page tables. Before a single byte of anyone's actual data.

**Narrator (V.O.):** Paging left us two problems. Last episode the TLB took care of the first one: speed. Today we tackle the second: page tables are too big. Megabytes of nothing.

*Visual idea:* A 32-bit address splits into VPN (20 bits) | offset (12 bits). The 2^20 · 4 B = 4 MB product writes under it. A tall linear page table (episode-18 prop) grows off the bottom of the screen, then multiplies into a stack of a hundred tables, and a "hundreds of MB" readout ticks up in red. The Computer looks overwhelmed.

### B02 — The Crux  `crux` (~0:30)
> **THE CRUX: HOW TO MAKE PAGE TABLES SMALLER?**
> Simple array-based page tables are too big. What are the key ideas? What inefficiencies arise as a result?

**Narrator (V.O.):** So here's what we need to figure out: How to make page tables smaller? Simple array-based page tables are too big. What are the key ideas? What inefficiencies arise as a result?

**Narrator (V.O.):** Notice that last question. Every trick we're about to see will cost us something. Keep an eye on the bill.

*Visual idea:* Crux card (VIRT accent), read aloud, docks to the strip. A small receipt icon slides in beside it for "the bill" and stays as a running tab through the episode.

### B03 — Where the four megabytes go  `build-up` (~0:40)
**Narrator (V.O.):** Before we fix it, let's be sure we understand the problem. Understand the problem first, and the solution often follows by itself.

**Narrator (V.O.):** A **linear page table** is just an array. Entry zero describes virtual page zero, entry one describes virtual page one, all the way up to the last virtual page. Every virtual page gets an entry, used or not. The array has to exist in full, for every process, the moment the process exists.

**Student** (frustrated): Even for pages the program never touches?

**Professor** (explaining): Even those. Hold that thought. It's the whole episode.

*Visual idea:* The linear page table prop, indexed by VPN on the left; a highlight sweeps down it, entry by entry. Each entry is a fixed slot, whether or not it maps anything.

### B04 — Simple fix: bigger pages  `build-up` (~1:10)
**Student** (excited): Easy. Fewer pages means fewer entries. Make the pages bigger!

**Professor** (happy): Let's try it. Same thirty-two bit space, but sixteen-kilobyte pages. The offset grows to fourteen bits, the VPN shrinks to eighteen bits. Two to the eighteen entries, four bytes each: one megabyte per page table.

**Student** (excited): Four times smaller!

**Professor** (explaining): Exactly as much as the page grew. Pages four times bigger, table four times smaller. But here's the bill.

**Narrator (V.O.):** Programs allocate pages, and then use only little bits and pieces of each one. With big pages, each page holds more space nobody uses. That's our old enemy from episode fifteen, **internal fragmentation**: waste *inside* the unit of allocation. Memory fills up with half-empty big pages. That's why most systems stick to small pages in the common case: four kilobytes on x86, eight on SPARC.

**Narrator (V.O.):** A quick aside. Many processors do support several page sizes, say a few four-megabyte pages next to the four-kilobyte ones. But the reason is not to shrink page tables. It's to let a big, busy data structure fit under a single TLB entry, and so suffer fewer TLB misses. Databases love this.

**Professor** (worried): So bigger pages are not the answer. Our problem won't be solved so simply, alas.

*Visual idea:* The VPN | offset bar slides its divider two bits left (20|12 → 18|14); the page table shrinks to a quarter. Then a few big page frames in physical memory show a small used sliver and a large hatched unused interior (the episode-15 hatch). A receipt line prints: "internal fragmentation". Aside card slides in from the right for the multiple-page-sizes note.

### B05 — A table full of zeros  `build-up` (~1:00)
**Narrator (V.O.):** So let's look harder at what's actually inside a page table. Take a tiny example: a sixteen-kilobyte address space with one-kilobyte pages. That's sixteen virtual pages.

**Narrator (V.O.):** The code uses virtual page zero, mapped to physical page ten. The heap uses page four, mapped to twenty-three. The stack uses the last two pages, fourteen and fifteen, mapped to twenty-eight and four.

**Narrator (V.O.):** Now the page table. Four valid entries. And twelve **invalid** ones, valid bit zero, describing pages nobody uses.

**Student** (sad): Three quarters of the table is about nothing.

**Professor** (worried): And this is a tiny sixteen-kilobyte address space. Imagine a thirty-two bit one, and all the wasted entries in there. Actually, don't imagine it. It's far too gruesome.

*Visual idea:* Figure 20.1/20.2: a 16-page address space column (code, heap, stack, hatched free) on the left, a 32-frame physical memory on the right, four mapping arrows. Then the 16-row page table (PFN | valid | prot) writes in; the twelve invalid rows dim to grey.

### B06 — Hybrid: one table per segment  `build-up` (~1:00)
**Narrator (V.O.):** Most of those invalid entries sit in one place: the big gap between the heap and the stack. We've met that gap before.

**Student** (curious): Segmentation! It never stored the gap at all.

**Professor** (proud): Right. When you have two good but different ideas, always see whether you can combine them into something with the best of both. That's a **hybrid**. Why eat just chocolate or just peanut butter, when you can have a peanut butter cup?

**Narrator (V.O.):** Years ago, Jack Dennis had exactly this idea while building the Multics system: combine paging and segmentation to cut the memory cost of page tables. Instead of one page table for the whole address space, have one page table *per segment*. Here: three of them, for code, heap and stack.

*Visual idea:* The address space column splits into its three segments (episode-16 callback). Under each segment, a short page table of its own appears, and the gap between heap and stack gets no table at all. Term note: hybrid. Tip card: "Use hybrids" (corn, and the zonkey, as a joke silhouette is optional).

### B07 — Base and bounds, re-hired  `build-up` (~1:15)
**Narrator (V.O.):** How does the hardware find those three tables? With the segment registers we already have, but with a new job.

**Narrator (V.O.):** In segmentation, the **base** register said where the segment lived in physical memory. In the hybrid, it holds the physical address of *the page table* of that segment. And the **bounds** register says where that page table ends: how many valid pages the segment has. If the code uses pages zero, one and two, its table has exactly three entries and its bounds is three. Go past it, and you get an exception.

**Narrator (V.O.):** Take a thirty-two bit address with four-kilobyte pages. The top two bits pick the segment: zero-one for code, one-zero for heap, one-one for the stack. The next bits are the VPN, then the offset.

**Narrator (V.O.):** On a TLB miss, the hardware uses the segment bits to choose a base-and-bounds pair, and computes the address of the entry: the base of that segment, plus the VPN times the size of an entry.

**Student** (curious): That's the same formula as a linear page table!

**Professor** (happy): Almost character for character. The only change is that there are three base registers instead of one. And on a context switch, the OS must reload all three, to point at the new process's tables.

*Visual idea:* An MMU (episode-15 prop) now with three base/bounds pairs (code / heap / stack). A 32-bit address bar: Seg (2) | VPN | offset. An address chip with seg bits `10` lights the heap pair; an arrow from the heap base lands on the heap's page table; `Base[SN] + VPN × sizeof(PTE)` writes and the entry lights. The code bounds reads 3, and an address for code page 4 bounces off the comparator.

### B08 — The hybrid's bill  `build-up` (~0:50)
**Narrator (V.O.):** Unallocated pages between stack and heap no longer take up space in a page table. A real saving. But look at the bill.

**Narrator (V.O.):** First, we still need segmentation, and segmentation isn't as flexible as we'd like. It assumes a certain shape of address space. A large heap that's only sparsely used still gets a long page table full of invalid entries.

**Narrator (V.O.):** Second, external fragmentation is back. Memory is mostly managed in page-sized units, but page tables can now be any number of entries long. Finding a free spot for each one is the old free-space problem of episode seventeen all over again.

**Professor** (thinking): So people kept looking.

*Visual idea:* The heap grows into a long, mostly dim (invalid) page table. Then three tables of odd lengths try to fit into page-sized holes of physical memory; one doesn't fit and bumps. Two receipt lines print: "still segmentation", "external fragmentation".

### B09 — Multi-level: don't allocate the empty parts  `build-up` (~1:05)
**Narrator (V.O.):** A different approach doesn't rely on segments at all. It attacks the problem directly: how do we get rid of all those invalid entries, instead of keeping them all in memory?

**Narrator (V.O.):** Here's the idea. Chop the linear page table into page-sized pieces. Now, if an entire page of the page table holds nothing but invalid entries, don't allocate that page at all.

**Student** (confused): But then how does the hardware know which pieces exist and where they are?

**Professor** (explaining): With a new structure on top, a small table of contents for the page table. It's called the **page directory**.

**Narrator (V.O.):** The page directory has one entry per page of the page table. Each entry says either "this piece of the page table lives in this physical page", or "this whole piece holds no valid entries". The result is a tree, and so this is called a **multi-level page table**. It works so well that modern systems, x86 among them, use it.

*Visual idea:* Figure 20.3. Left: the linear page table, cut by dashed lines into four page-sized pieces (PFN 201–204); the middle two pieces are entirely invalid. Right: those two pieces dissolve; a small page directory appears above, with four entries: two arrows to the surviving pieces, two marked invalid. Term unveil: page directory. At the end of the beat, term unveil: multi-level page table (separated from the first by the directory's explanation).

### B10 — The page directory entry  `build-up` (~0:45)
**Narrator (V.O.):** Each entry in the directory is a **page directory entry**, a **PDE**. Minimally, it has a valid bit and a page frame number, just like a page table entry.

**Narrator (V.O.):** But its valid bit means something slightly different. A valid PDE says: at least one of the entries in the page it points to is valid. An invalid PDE says the whole page is empty, and the rest of the PDE means nothing.

**Student** (excited): So one invalid PDE replaces a whole page of zeros.

**Professor** (proud): That's the trick.

*Visual idea:* Zoom on one PDE row: [valid | PFN]. The valid PDE's arrow lands on a page of PTEs where at least one row glows; the invalid PDE has no arrow, and a faint ghost of a page of grey rows behind it fades away.

### B11 — What we gain  `build-up` (~0:50)
**Narrator (V.O.):** Multi-level page tables have two clear advantages.

**Narrator (V.O.):** First, the table only takes space in proportion to the address space you're actually using. A sparse address space gets a compact table.

**Narrator (V.O.):** Second, every piece of the table fits neatly inside one page. When the table needs to grow, the OS grabs the next free page. Compare that with a linear table, which must sit in physical memory as one contiguous block: finding four free megabytes in a row can be a real challenge.

**Narrator (V.O.):** The directory adds a **level of indirection**: it points to the pieces, so the pieces can live anywhere in physical memory.

*Visual idea:* Physical memory as a grid of frames. A 4MB contiguous slab tries to land and finds no gap big enough. Then the multi-level pieces drop one by one into scattered free frames, each reached by a directory arrow. Term note: level of indirection.

### B12 — The bill: a trade-off  `build-up` (~0:55)
**Student** (curious): So what does it cost? There's always a bill.

**Professor** (explaining): Time. On a TLB miss, a linear table needs one memory load to fetch the entry. A two-level table needs two: one for the page directory entry, one for the page table entry itself.

**Narrator (V.O.):** This is a small example of a **time-space trade-off**. We wanted smaller tables and we got them, but not for free. If the TLB hits, nothing changes. When it misses, the miss costs more.

**Narrator (V.O.):** The other cost is complexity. Whether hardware or OS handles the lookup, it is more involved than a simple array index. We accept more complexity to save valuable memory. But be wary of complexity you don't need: perfection is reached not when there's nothing left to add, but when there's nothing left to take away.

*Visual idea:* A balance scale: "space" pan goes up as the table shrinks, a "time" pan goes down with two memory-access tokens instead of one. The receipt prints "+1 memory load per TLB miss" and "complexity". Term unveil: time-space trade-off. Tip card: "Be wary of complexity" with the Saint-Exupéry line.

### B13 — A detailed example: setting up  `build-up` (~0:55)
**Narrator (V.O.):** Let's make it concrete, with the book's numbers. A tiny address space of sixteen kilobytes, with sixty-four-byte pages. That's a fourteen-bit virtual address: eight bits of VPN, and six bits of offset.

**Narrator (V.O.):** Virtual pages zero and one hold code. Pages four and five, the heap. Pages two hundred fifty-four and two hundred fifty-five, the stack. Everything else is unused.

**Narrator (V.O.):** A linear table would have two to the eight, two hundred fifty-six entries, four bytes each: one kilobyte. Chop it into sixty-four-byte pages, and you get sixteen pages of page table, each holding sixteen entries.

*Visual idea:* Figure 20.4: the 256-page address space as a column with binary VPNs (0000 0000 …), code / free / heap / free / "… all free …" / free / stack. Then the 1KB linear table splits into a 4 × 4 grid of sixteen small page-of-PTEs tiles, 16 entries each.

### B14 — Two indexes from one VPN  `build-up` (~1:00)
**Narrator (V.O.):** Now: how do we take a VPN, and use it to find the right entry? We have to index the directory first, then a page of the page table. So we need two indexes, both cut out of the VPN.

**Narrator (V.O.):** The directory needs one entry for each of the sixteen pages of the page table. Sixteen entries means four bits. So the top four bits of the VPN are the **page-directory index**. The hardware finds the PDE at the directory's base plus that index times the size of a PDE.

**Narrator (V.O.):** If that PDE is invalid, the access is invalid: raise an exception. If it's valid, we go one level down. The remaining four bits of the VPN are the **page-table index**. The PDE's frame number, shifted into place, plus the page-table index times the size of a PTE, gives the address of the page table entry.

*Visual idea:* The 14-bit address bar (bits 13…0) with VPN | offset braces; the VPN splits into "Page Directory Index" (bits 13–10) and "Page Table Index" (bits 9–6). Two formula lines write: `PDEAddr = PageDirBase + PDIndex × sizeof(PDE)` and `PTEAddr = (PDE.PFN << SHIFT) + PTIndex × sizeof(PTE)`, each colored to match its bit field.

### B15 — Translating 0x3F80  `build-up` (~1:25)
**Narrator (V.O.):** Now fill in real values. The page directory has sixteen entries, and only two are valid. The first points to physical page one hundred: the page of the page table for virtual pages zero through fifteen. There, entries zero and one are valid, the code, and four and five, the heap. The last PDE points to physical page one hundred one: the page for the last sixteen virtual pages, where the final two entries, the stack, are valid.

**Narrator (V.O.):** Let's translate an address: the very first byte of virtual page two hundred fifty-four. In hex, three-F-eight-zero. In binary: one-one, one-one-one-one, one-zero, zero-zero-zero-zero-zero-zero.

**Narrator (V.O.):** The top four bits, one-one-one-one, pick entry fifteen of the directory, the last one. It's valid, and points to the page of the page table at frame one hundred one. The next four bits, one-one-one-zero, are fourteen: the next-to-last entry on that page. It's valid, and says virtual page two hundred fifty-four lives in physical page fifty-five.

**Narrator (V.O.):** Physical frame fifty-five, shifted left six bits, combined with the offset zero: physical address zero-D-C-zero.

**Student** (excited): And we only allocated three pages instead of sixteen!

**Professor** (proud): One for the directory, two for the pieces of the table that hold valid mappings. For a thirty-two or sixty-four bit address space, the savings are far bigger.

*Visual idea:* Figure 20.5 as three side-by-side tables: Page Directory (PFN | valid), Page of PT @ PFN 100, Page of PT @ PFN 101. The address chip `0x3F80` expands into its bits; `1111` slides to the directory and lights row 15; an arrow jumps to PFN 101; `1110` lights row 14 (PFN 55); then `55 << 6 | 000000` assembles into `0x0DC0` and the chip turns blue (episode-15 address chip). A counter: "pages allocated: 3 / 16".

### B16 — More than two levels  `build-up` (~1:10)
**Student** (curious): Is two levels always enough?

**Professor** (thinking): Not always. Remember the goal: every piece of the table should fit in one page. That includes the directory.

**Narrator (V.O.):** Take a thirty-bit address space with small, five-hundred-twelve-byte pages: a twenty-one bit VPN, and a nine-bit offset. A page holds five-hundred-twelve bytes divided by four: one hundred twenty-eight entries. So the page-table index needs seven bits.

**Narrator (V.O.):** That leaves fourteen bits for the directory. Two to the fourteen directory entries. That directory doesn't fit in one page. It spans a hundred twenty-eight of them, and our goal vanishes.

**Narrator (V.O.):** The fix: do it again. Split the directory into pages, and put another directory on top to point to them. Now the VPN splits three ways: PD index zero for the top level, PD index one for the next, then the page-table index. A deeper tree.

**Professor** (worried): And yes, on a TLB miss, every extra level is one more memory load.

*Visual idea:* The 30-bit address bar (29…0). VPN | offset, then VPN split into PD Index (14) | PT Index (7). The directory drawn at that size overflows its page frame (a page outline with a 128× label). Then the 14-bit field splits into PD Index 0 | PD Index 1, and a three-level tree grows: one top directory → pages of directory → pages of PTEs.

### B17 — Remember the TLB  `big picture` (~0:55)
**Narrator (V.O.):** Let's put the whole translation back together, with the TLB from last episode.

**Narrator (V.O.):** On *every* memory reference, the hardware first checks the TLB. On a hit, it forms the physical address directly, without touching the page table at all. Exactly as before. Only on a TLB miss does it walk the tree: fetch the page directory entry; if it's invalid, raise a fault. Then fetch the page table entry; if it's invalid, fault; if the protection bits forbid the access, fault. Otherwise, insert the translation in the TLB, and retry the instruction.

**Student** (curious): So the TLB hides the extra cost most of the time.

**Professor** (happy): Most of the time. The two extra memory accesses only show up on a miss.

*Visual idea:* A flow along a horizontal path: address chip → TLB (cache-CPU / TLB prop from 19). Hit: a short green path straight to physical memory. Miss: the path detours down through the page directory (memory access 1) and the page of PTEs (memory access 2), each with a fault exit (red bolt), then back up to "TLB insert" and "retry". Lines 11–28 of Figure 20.6 are not shown as code; the diagram replaces them.

### B18 — Inverted page tables  `big picture` (~0:50)
**Narrator (V.O.):** Multi-level tables aren't the only way out. For even more extreme savings, flip the whole thing around.

**Narrator (V.O.):** Instead of one page table per process, keep a single table for the whole system, with one entry per *physical* page. Each entry says which process is using that page, and which of its virtual pages maps there. That's an **inverted page table**.

**Student** (confused): But then to translate, you'd have to search the whole table for the right process and page.

**Professor** (explaining): A linear scan would be far too slow. So a hash table is built on top to speed up the lookup. The PowerPC is one example of this design.

**Narrator (V.O.):** More generally, this is the lesson: page tables are just data structures. You can make them smaller or bigger, faster or slower. Multi-level and inverted tables are just two of the many things one could do.

*Visual idea:* Many per-process page tables (coral, mint, gold) collapse into one table next to physical memory, one row per frame, each row tagged with a process color and a VPN. A hash function icon points into it for the lookup.

### B19 — When even that is too big  `big picture` (~0:35)
**Narrator (V.O.):** One last assumption to relax. So far we've assumed page tables live in kernel-owned physical memory. Even with all our tricks, they might still be too big to fit in memory at once.

**Narrator (V.O.):** So some systems place page tables in **kernel virtual memory**. Then, when memory gets tight, parts of the page tables themselves can be **swapped** out to disk. We'll come back to this once we know how to move pages in and out of memory.

*Visual idea:* A page of PTEs slides from the physical memory column toward a green Disk cylinder and back. The disk stays for the teaser.

### B20 — The big picture  `big picture` (~0:40)
**Narrator (V.O.):** Step back. Real page tables aren't necessarily simple arrays. They're data structures, built to trade time against space. The bigger the table, the faster a TLB miss can be serviced. The smaller the table, the slower. And the right choice depends on the machine.

**Narrator (V.O.):** A memory-constrained system wants small tables. A system with plenty of memory, running programs that use lots of pages, might choose a bigger table that speeds up misses. And when the OS handles TLB misses in software, the whole space of data structures is open. To the operating-system innovator. That's you.

*Visual idea:* A horizontal spectrum, "small & slower on a miss" ← → "big & faster on a miss": inverted table, multi-level tree (and deeper), hybrid, linear table sit along it. The balance scale from B12 rocks slightly as the marker slides.

### B21 — Recap  `recap` (~0:35)
**Narrator (V.O.):** So, today:
1. A **linear page table** costs four megabytes per process, mostly spent on invalid entries.
2. **Bigger pages** shrink it, but bring back internal fragmentation.
3. The **hybrid** gives each segment its own page table, but keeps segmentation's rigidity and external fragmentation.
4. A **multi-level page table** chops the table into pages and doesn't allocate the empty ones; a page directory tracks the rest.
5. It's a **time-space trade-off**: smaller tables, but an extra memory load on every TLB miss.

*Visual idea:* Five-item recap list with small icons: a tall table with "4 MB", a big hatched page, three per-segment tables, a directory-and-pieces tree, the balance scale.

### B22 — Teaser  `teaser` (~0:25)
**Student** (curious): You said page tables can be swapped to disk. Can normal pages go to disk too?

**Professor** (happy): They can. And then a process can use more memory than the machine physically has.

**Student** (surprised): More memory than there is?

**Professor** (proud): That's the next episode: **beyond physical memory**. Swapping.

*Visual idea:* An address space column taller than the physical memory column; the overflow pages drift down into the Disk cylinder. End card: "Next: 21 · Swapping: Mechanisms".

## Cut / deferred material
- **Homework (`paging-multilevel-translate.py`) and its questions:** cut. Question 1 (how many registers locate a two- or three-level table) is implicitly answered by the PDBR in B14/B16.
- **References** (BOH10, JM98, LL82, M28, N+02, M07): cut. Jack Dennis / Multics (M07) and the peanut butter cup (M28) kept as one line each in B06.
- **Superpages paper detail (N+02)** in the multiple-page-sizes aside: reduced to "databases love this"; the OS-complexity remark is cut.
- **The zonkey** (Tip: Use Hybrids): optional joke in the visual only.
- **Figure 20.6 as code:** replaced by a diagram (B17); the line-by-line code is not shown.
- **Footnote 1 & 2:** footnote 1's advice ("understand the problem first") becomes a line in B03; footnote 2 (page tables assumed in physical memory) is B19.
- **VAX/VMS case study** for page tables in kernel virtual memory: deferred to episode 23 (Complete VM Systems), named only as "we'll come back to this".
- **Hybrid PTE-address formula with masks/shifts** (`SN = (VA & SEG_MASK) >> SN_SHIFT`): shown in words, formula only as `Base[SN] + VPN × sizeof(PTE)`.

## Callbacks & setups
- Callbacks to earlier episodes:
  - **18 (paging):** linear page table, VPN | offset, PTE fields (valid, prot), PFN, the page-table base register; "paging has two problems: too slow, too big" (B01).
  - **19 (TLBs):** the TLB fixes speed (B01); TLB hit/miss control flow, extended with the two-level walk (B17); multiple page sizes reduce TLB pressure (B04).
  - **15 (address translation):** internal fragmentation (B04), MMU with base/bounds and exceptions (B07), address chips turning blue (B15).
  - **16 (segmentation):** code/heap/stack segments, segment bits in the address, base/bounds per segment (B06–B07).
  - **17 (free-space management):** external fragmentation of variable-size page tables (B08).
  - Process colors A coral / B mint / C gold carried over for the inverted table (B18).
- Setups paid off in later episodes:
  - **21–22 (swapping):** page tables in kernel virtual memory and swapping (B19, B22).
  - **23 (complete VM systems):** VAX/VMS and the x86-64 multi-level tables.

## Open questions
- **Episodes 16–19 scripts were written in parallel** (read after drafting: 18 computes the 4MB table and notes *linear page table*; 19 ends "Megabytes of nothing… advanced page tables", which B01 now echoes). I assumed 18 introduced the linear page table (VPN | offset, PTE, PFN, valid/prot bits, page-table base register) and 19 the TLB (hit/miss, hardware-managed control flow), and 16 the segment bits (top two bits). Recheck the callbacks in B01, B04, B06–B07 and B17 once those scripts land, especially the segment-bit encoding (the book's ch. 20 uses 00 = unused, 01 code, 10 heap, 11 stack).
- **Unveil budget:** the chapter has many new terms. I'd unveil *page directory*, *multi-level page table* (B09, not back to back: the directory is introduced through the Student's question, the tree name lands at the end), *time-space trade-off* (B12) and *inverted page table* (B18). Everything else (hybrid, PDE, level of indirection, PD/PT index, kernel virtual memory) is a note or just spoken. If two unveils in B09 feel too close, make *multi-level page table* a note.
- **"The bill" device** (a running receipt of costs) is my invention to carry the crux's last question; drop it if it crowds the screen.
- **Length:** the draft render runs 18:00 (2,650 words), above the 8–15 range. Candidate cuts if needed: the multiple-page-sizes aside (B04), B19 (could fold into B18), or the Saint-Exupéry tip in B12.
