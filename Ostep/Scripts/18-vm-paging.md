# 18 — Paging: Introduction
> Section: Virtualization · Source: Ostep/Chapters/18-vm-paging.pdf · Est. duration: ~13:30 (~1,850 spoken words ≈ 12:20 of speech, plus pauses)

## Logline
Segments come in all sizes, and all sizes leave holes. Paging chops the address space and physical memory into one fixed size, and keeps a per-process **page table** that says where every page went. Translation becomes a lookup: keep the offset, swap the page number. The catch: the tables are huge, and every memory reference now costs two.

## Learning goals
- After watching, the viewer can explain **paging**: address spaces split into fixed-size **pages**, physical memory into **page frames**, and why that kills external fragmentation and gives flexibility.
- Split a virtual address into **VPN** and **offset**, look the VPN up in a **page table**, and form the physical address by hand (the book's 21 → 117).
- Estimate the size of a linear page table (32-bit, 4KB pages → 4MB per process) and say why it lives in memory, not in the MMU.
- Name the bits of a **page-table entry**: valid, protection, present, dirty, reference, and read the x86 PTE.
- Explain why naive paging is slow (one extra memory reference per reference) by tracing the book's `array.c` loop.

## Concepts covered
| Term | Definition (book's wording or faithful paraphrase) | Beat |
|---|---|---|
| Paging | Chopping up space into fixed-sized pieces; in virtual memory, the address space is divided into fixed-size units. Goes back to the Atlas. | B01, B03 |
| Page | One fixed-size unit of a process's address space. | B03 |
| Page frame | One fixed-size slot of physical memory; each frame can hold a single virtual page. | B03 |
| Free list (of frames) | The OS's list of all free page frames; it just grabs the first ones it needs. | B04 |
| Page table | Per-process data structure that stores address translations: where in physical memory each virtual page resides. | B05 |
| Inverted page table | An exception to "one table per process" (mentioned only). | B05 |
| Virtual page number (VPN) / offset | The two parts of a virtual address: which page, and which byte within the page. | B06 |
| Physical frame number (PFN) / physical page number (PPN) | The frame a virtual page lives in; it replaces the VPN during translation. | B07 |
| Page-table entry (PTE) | One entry of the page table: the physical translation plus other useful bits. | B08 |
| Linear page table | The simplest page table: an array, indexed by the VPN. | B09 |
| Valid bit | Says whether a translation is valid; unused pages are marked invalid, an access to them traps to the OS. Supports sparse address spaces. | B09 |
| Protection bits | Whether the page can be read, written, or executed; a disallowed access traps. | B09 |
| Present bit / swapped out | Whether the page is in physical memory or on disk. | B10 |
| Dirty bit | Whether the page has been modified since it was brought into memory. | B10 |
| Reference (accessed) bit | Whether the page has been accessed; useful for page replacement. | B10 |
| Page-table base register (PTBR) | Holds the physical address where the running process's page table starts. | B11 |
| Memory trace | The full list of virtual and physical memory references a program makes. | B12 |

## Script

### B01 — Holes everywhere  `cold open` (~0:45)
**Student** (frustrated): I've got a problem. After segmentation, my physical memory looks like Swiss cheese. Twenty kilobytes free in total, in little holes, and a request for fifteen still fails.

**Professor** (explaining): That's **fragmentation**, and it comes from one choice: chopping memory into pieces of *different* sizes. Variable-sized pieces leave variable-sized holes.

**Student** (curious): Is there another choice?

**Professor** (happy): The other classic one. They say the OS solves almost every space problem in one of two ways. Variable-sized pieces, like segments. Or *fixed-sized* pieces. Every piece the same size, so every hole is exactly the size of a piece.

**Narrator (V.O.):** In virtual memory, that second idea is called **paging**. It goes back to an early and important machine, the Atlas, from the early nineteen-sixties.

*Visual idea:* A physical-memory column with segments of odd sizes and odd-sized hatched holes between them; a "15 KB" block tries every hole and bounces. Then the column re-draws as a neat grid of equal slots; a block drops cleanly into any empty slot.

### B02 — The Crux  `crux` (~0:30)
> **THE CRUX: HOW TO VIRTUALIZE MEMORY WITH PAGES**
> How can we virtualize memory with pages, so as to avoid the problems of segmentation? What are the basic techniques? How do we make those techniques work well, with minimal space and time overheads?

**Narrator (V.O.):** So here's what we need to figure out: How can we virtualize memory with pages, so as to avoid the problems of segmentation? What are the basic techniques? How do we make those techniques work well, with minimal space and time overheads?

**Narrator (V.O.):** Keep an eye on those last words, space and time. We'll pay for both before the episode is over.

*Visual idea:* Crux card (VIRT accent), read aloud, then it docks to the strip.

### B03 — Pages and frames  `build-up` (~0:55)
**Narrator (V.O.):** Let's start tiny, as the book does. Here's an address space of only sixty-four bytes. Cut it into four equal pieces of sixteen bytes. Each piece is a **page**: virtual pages zero, one, two and three.

**Student** (surprised): Sixty-four *bytes*? My phone has more than that in a single emoji.

**Professor** (happy): Real address spaces are thirty-two or sixty-four bits. If a thirty-two-bit address space were a tennis court, a sixty-four-bit one would be the size of Europe. Tiny examples are easier to digest.

**Narrator (V.O.):** Physical memory gets the same treatment. Here it is a hundred and twenty-eight bytes, also ridiculously small, cut into eight slots of sixteen bytes. Each slot is a **page frame**, and each frame can hold exactly one virtual page.

*Visual idea:* A 4-page address-space column (process A, coral) with page numbers 0–3 and byte addresses 0/16/32/48/64. Next to it, an 8-frame physical column with frame numbers 0–7 and addresses every 16 bytes. Term unveil: page; note: page frame.

### B04 — Placing the pages  `build-up` (~1:00)
**Narrator (V.O.):** Now the OS places the process. Frame zero is reserved for the OS itself. The OS needs four free frames, and finding them is easy: it keeps a **free list** of all free frames, and grabs the first four off it.

**Narrator (V.O.):** Virtual page zero goes to frame three. Page one to frame seven. Page two to frame five. Page three to frame two. Frames one, four and six stay free.

**Student** (excited): And they're all scrambled! Page one is way down at the bottom.

**Professor** (proud): Doesn't matter. Any page fits in any frame. That's the first advantage: **simplicity** of free-space management. No hunting for a hole that's big enough. Every hole is big enough.

**Narrator (V.O.):** The second advantage is **flexibility**. Paging makes no assumptions about how the process uses its address space, like which way the heap and stack grow. Each page is placed on its own.

*Visual idea:* A free-list card of frame numbers [1, 2, 3, 4, 5, 6, 7]; four entries pop off as pages fly from the address space into frames 3, 7, 5, 2 (Figure 18.2). The remaining frames hatched "(unused)", frame 0 grey "OS".

### B05 — The page table  `build-up` (~0:55)
**Student** (confused): But if the pages are scrambled, how does anybody find them again?

**Narrator (V.O.):** The OS writes it down. For each process it keeps a data structure called a **page table**. Its job is to store **address translations**: for every virtual page, where in physical memory it lives. For our process, four entries. Page zero, frame three. Page one, frame seven. Page two, frame five. Page three, frame two.

**Narrator (V.O.):** Notice: it's a *per-process* table. If another process ran, the OS would keep a different page table for it, because its virtual pages map to different frames. There is one exception we'll touch on later, the inverted page table, but for now: one process, one table.

*Visual idea:* Arrows from the pages to their frames collapse into a 4-row table VPN → PFN (0→3, 1→7, 2→5, 3→2) in A's color. A second process B (mint) appears with its own, different table. Term unveil: page table.

### B06 — Splitting the address  `build-up` (~1:00)
**Narrator (V.O.):** Now let's translate. Our process runs one instruction: load from some virtual address into the register `eax`. We only look at that explicit load, not at the instruction fetch.

**Narrator (V.O.):** First, we split the virtual address in two. The address space is sixty-four bytes, and two to the six is sixty-four, so a virtual address has six bits. With four pages, the top two bits pick the page: that's the **virtual page number**, or **VPN**. The remaining four bits pick a byte inside the sixteen-byte page: that's the **offset**.

**Student** (curious): So the address is really two numbers glued together. Which page, and where in the page.

**Professor** (happy): Exactly. And only one of them needs translating.

*Visual idea:* A 6-bit address chip, bits Va5 … Va0; a brace groups the top two as "VPN", the bottom four as "offset". Term unveil: virtual page number.

### B07 — Translating 21  `build-up` (~1:10)
**Narrator (V.O.):** Let's say the load is from virtual address twenty-one. In binary, twenty-one is zero-one-zero-one-zero-one. The VPN is zero-one: page one. The offset is zero-one-zero-one: the fifth byte of the page.

**Narrator (V.O.):** With the VPN we index the page table. Page one lives in frame seven. That number is the **physical frame number**, the **PFN**, sometimes called the physical page number. Seven in binary is one-one-one.

**Narrator (V.O.):** Now the translation: replace the VPN with the PFN, and keep the offset exactly as it is. One-one-one, zero-one-zero-one. That's one hundred and seventeen.

**Student** (surprised): The offset just walks straight through?

**Professor** (explaining): It tells us which byte *within* the page, and the page keeps its shape when it moves. Only the page number changes. And look: physical address one-seventeen is byte five of frame seven, exactly where page one lives.

*Visual idea:* Figure 18.3. The chip shows 0 1 | 0 1 0 1; the VPN bits drop into an "address translation" box (the page table, row 1 glows), out come 1 1 1; the offset bits fall straight down beside them. Result chip 1 1 1 0 1 0 1 = 117; an arrow lands in frame 7, byte 5. Note: PFN.

### B08 — Where do page tables live?  `build-up` (~1:15)
**Narrator (V.O.):** Our tiny table had four entries. Real ones are a different story. Take a typical thirty-two-bit address space with four-kilobyte pages. The offset needs twelve bits, since four kilobytes is two to the twelve. That leaves twenty bits of VPN.

**Narrator (V.O.):** Twenty bits means two to the twenty translations: roughly a million, for *each* process. Each **page-table entry**, or **PTE**, needs about four bytes for the frame number plus some useful extras. A million times four bytes: four megabytes per page table.

**Student** (surprised): Per process?

**Professor** (worried): Per process. Run a hundred processes and that's four hundred megabytes just for translations. And we won't even think about a sixty-four-bit address space. Too gruesome.

**Narrator (V.O.):** So page tables are far too big for special on-chip hardware in the MMU, the way base and bounds were. Instead, each process's page table lives in **memory**. For now, assume it sits in physical memory that the OS manages. In our tiny example, the OS keeps the table in its own frame zero: three, seven, five, two.

*Visual idea:* The address chip widens to 32 bits: 20-bit VPN | 12-bit offset. A table grows into a towering column (≈1 million rows), labelled "4 MB"; it multiplies ×100 into "400 MB" stacks. Then back to the tiny world: the 4-row table shrinks and slides into frame 0 of physical memory (Figure 18.4). Note: PTE.

### B09 — What's in a PTE: valid and protection  `build-up` (~1:10)
**Narrator (V.O.):** So what exactly is in the table? The simplest form is a **linear page table**: just an array. The OS indexes it by the VPN, and finds the page-table entry with the frame number. We'll stick with this simple structure for now; better ones come in two episodes.

**Narrator (V.O.):** Each PTE also carries a few bits. The first is the **valid bit**. Remember the address space from episode thirteen: code and heap at one end, stack at the other, and a big unused gap in the middle. Those unused pages are marked *invalid*. If the process touches one, the hardware traps to the OS, which will likely terminate it.

**Student** (excited): And an invalid page doesn't need a frame at all!

**Professor** (proud): Right. That's how paging supports a **sparse** address space: mark the gap invalid, and save a great deal of memory.

**Narrator (V.O.):** Next, **protection bits**: can this page be read, written, or executed? Access a page in a way they don't allow, and that's a trap to the OS too.

*Visual idea:* The page table as rows VPN | PFN | V | R W X. A 16-page address space beside it (code, heap, big gap, stack); gap rows flip to V = 0, greyed; a store into the gap hits a red row and bolts to the OS. A write to the code page hits "R-X" and is refused. Note: linear page table, valid bit.

### B10 — More bits, and a real PTE  `build-up` (~1:05)
**Narrator (V.O.):** A few more bits matter later, so let's just name them. The **present bit** says whether the page is in physical memory or out on disk: **swapped out**. Swapping lets the OS free memory by moving rarely used pages to disk; that's coming in a few episodes. The **dirty bit** says whether the page was modified since it came into memory. And the **reference bit**, also called the accessed bit, says whether it was accessed recently, which helps pick which pages to keep in memory, a topic called page replacement.

**Narrator (V.O.):** Here's a real one: a PTE from the x86. A present bit, P. A read/write bit. A user/supervisor bit, so user-mode code can be kept out of a page. A few bits for how the hardware caches the page. The accessed bit, A, and the dirty bit, D. And the frame number itself.

**Student** (confused): Wait. Where's the valid bit?

**Professor** (thinking): There isn't one. On x86, if P is zero, the page may be valid but on disk, or not valid at all. The access traps, and the OS checks its own records to tell which. Hardware often gives the minimum, and the OS builds the full service on top.

*Visual idea:* The row grows bit cells: P (present), D (dirty), A (reference), each lighting as named. Then Figure 18.5: a 32-bit x86 PTE bar, PFN in bits 31–12, then G PAT D A PCD PWT U/S R/W P; groups light as narrated. A "?" over the missing valid bit, then P = 0 forks into "on disk" and "invalid".

### B11 — Paging is also too slow  `build-up` (~1:30)
**Narrator (V.O.):** The tables are big. Now the second problem: they're slow. Back to `movl 21, %eax`. Before the hardware can fetch from 117, it has to fetch the right PTE from the page table, *in memory*.

**Narrator (V.O.):** To find the table, the hardware needs a **page-table base register**, holding the physical address where the running process's table starts. Then it computes. Mask the address with `0x30`, binary one-one-zero-zero-zero-zero, to keep the VPN bits: 21 becomes zero-one-zero-zero-zero-zero. Shift right by four, the offset's width: page one. The PTE's address is the base register plus the VPN times the size of a PTE.

**Narrator (V.O.):** Fetch that PTE from memory. If it's not valid, raise a segmentation fault. If the protection bits forbid the access, a protection fault. Otherwise, take the offset, shift the PFN left, glue them together, and *then* fetch the data.

**Student** (frustrated): So one load became two memory accesses.

**Professor** (worried): For *every* memory reference. Every instruction fetch, every load, every store. That will likely slow the process down by a factor of two or more.

*Visual idea:* Figure 18.6 as a short code block; the executing line highlight walks it. Beside it, the stage: CPU with an MMU holding the PTBR; the address chip 010101 is masked (bits 110000 overlay) and shifted; a first arrow to the page table in memory ("access 1"), then a second to frame 7 ("access 2"). Note: page-table base register.

### B12 — A memory trace  `build-up` (~1:40)
**Narrator (V.O.):** To feel the cost, let's watch a real program. A loop that sets every element of a thousand-integer array to zero. Compiled, the loop is four instructions at virtual addresses 1024 to 1036: a move that stores a zero into the array, an increment of the index, a compare with a thousand, and a jump back.

**Narrator (V.O.):** The setup: a sixty-four-kilobyte address space, one-kilobyte pages, and a linear page table at physical address one kilobyte. The code sits on virtual page one, which maps to frame four. The array is four thousand bytes, from virtual forty thousand to forty-four thousand: pages thirty-nine to forty-two, mapped to frames seven, eight, nine and ten.

**Narrator (V.O.):** Now run it. Each instruction fetch makes *two* references: one to the page table to find the code's frame, then one for the instruction itself. The move adds two more: a page-table access to translate the array address, then the store into the array.

**Student** (surprised): So one trip through the loop is…

**Professor** (explaining): Ten memory accesses. Four instruction fetches, one store into the array, and five page-table lookups. Half the traffic is just translating.

**Narrator (V.O.):** Plotted over five iterations, a pattern appears: the code addresses repeat, the array creeps upward, and underneath, the page table is hit again and again. And this is only a few lines of C. It definitely gets worse from here. The book says sorry. It isn't really sorry.

*Visual idea:* The C loop and the 4-line assembly. Then Figure 18.7 built live: three strips (page table, array, code) with time on the x axis; each access drops a tick. One iteration plays slowly with a counter 1…10, then four more iterations fill in fast. Page-table ticks light in a different shade.

### B13 — The big picture  `big picture` (~0:40)
**Narrator (V.O.):** Step back. Paging cuts address spaces into pages and memory into frames of one size. So there's no external fragmentation, and it's flexible: sparse address spaces cost nothing for their empty pages. A per-process page table records where each page went. The hardware splits every address, looks up the page number, and keeps the offset.

**Narrator (V.O.):** But we've uncovered two real problems. Done naively, page tables take up too much memory, and every reference costs an extra trip to memory. Paging is a great idea that, so far, is too big and too slow.

*Visual idea:* Illusion split: left, A's address space with numbered pages in order; right, frames scattered in physical memory with the page table between them. Two red warning tags drop in: "too big" (4 MB tower) and "too slow" (×2 accesses).

### B14 — Recap  `recap` (~0:35)
**Narrator (V.O.):** So, today:
1. **Paging**: fixed-size pages in the address space, page frames in physical memory. No external fragmentation, lots of flexibility.
2. The **page table** is per process and maps each virtual page number to a physical frame number.
3. **Translation**: split the address into VPN and offset, swap the VPN for the PFN, keep the offset.
4. Each **PTE** carries valid, protection, present, dirty and reference bits.
5. The cost: page tables are **big**, and every reference needs an **extra memory access**.

*Visual idea:* Five-item recap list with small icons: page grid, page table, address chip with braces, a PTE row of bit cells, a tower plus a ×2.

### B15 — Teaser  `teaser` (~0:25)
**Student** (curious): Half the accesses in that loop were the same page-table entries, again and again. Couldn't the hardware just remember them?

**Professor** (proud): Now you're thinking like a hardware designer. A small, fast memory of recent translations, right inside the chip. That's the next episode: the **translation lookaside buffer**, the TLB.

*Visual idea:* The repeating page-table ticks from the trace light up together; a tiny cache strip slides under the CPU chip (Cache CPU callback) and catches them. End card: "Next: 19 · TLBs".

## Cut / deferred material
- **Homework (`paging-linear-translate.py`)** and **references (Atlas papers, Intel manuals):** cut.
- **Inverted page tables:** only named (B05); covered in episode 20.
- **Page tables in virtual memory / swapped to disk:** mentioned as "for now, physical memory" (B08); comes back in 20.
- **x86 caching bits (PWT, PCD, PAT, G):** named as a group only (B10).
- **The book's question "what changes as the loop runs on?":** left implicit in B12's pattern; the TLB episode builds on it.
- **Footnote 2** (x86 instructions really are variable-sized): cut; we just say the instructions sit at 1024–1036.

## Callbacks & setups
- Callbacks: **16 (segmentation)** and **17 (free space)**, assumed: external fragmentation and variable-sized holes (B01), the free list (B04). **15:** MMU, base and bounds on chip vs. page table in memory (B08), exceptions/traps (B09, B11), process A coral, B mint. **13:** sparse address space with the gap between heap and stack (B09). **06:** traps to the OS. **10:** Cache CPU prop (B15).
- Setups: **19 (TLBs)**: the extra memory access per reference (B11–B12, B15). **20 (smaller tables)**: the 4MB linear table, inverted page tables (B05, B08). **21–22 (swapping)**: present bit, dirty and reference bits, page replacement (B10).

## Open questions
- Episodes 16 and 17 weren't written when this script was drafted. B01 assumes 16 ends on external fragmentation and 17 covers the free list. The cold-open numbers (20 KB free in holes, a 15 KB request fails) are invented for the hook; adjust them to 16/17's examples if those differ.
- "Fragmentation" is spoken in B01 but not highlighted as a term, assuming episode 16 owns it.
- The Atlas date ("early nineteen-sixties") comes from the reference year [KE+62]; the chapter itself doesn't give a year.
- B12 is the densest beat. If the episode runs long, shorten the live trace to one iteration plus a fast-forward.
