# 19 — Paging: Faster Translations (TLBs)
> Section: Virtualization · Source: Ostep/Chapters/19-vm-tlbs.pdf · Est. duration: ~14:00 (~1,950 spoken words ≈ 13:00 of narration, plus pauses)

## Logline
Paging works, but it doubles every memory access: before the CPU can touch a byte, it has to read the page table, which also lives in memory. This episode adds a tiny on-chip cache of recent translations, the **TLB**, and then deals with what every cache brings: misses, someone to handle them, context switches, and what to throw out when it is full.

## Learning goals
- After watching, the viewer can trace the TLB control flow: extract the VPN, look it up, on a **hit** build the physical address from the PFN and offset, on a **miss** walk the page table, insert the translation and retry.
- Compute a TLB hit rate for the book's array example (70%) and explain it with **spatial** and **temporal locality**, including the role of page size.
- Compare **hardware-managed** and **software-managed** TLBs, and explain why the miss handler must not itself miss.
- Explain why a context switch breaks the TLB, and the two fixes: **flush**, or tag entries with an **ASID**.
- Name two replacement policies (**LRU**, **random**) and the loop that makes LRU miss every time; recognize **TLB coverage** and Culler's Law.

## Concepts covered
| Term | Definition (book's wording or faithful paraphrase) | Beat |
|---|---|---|
| Translation-lookaside buffer (TLB) | Part of the chip's MMU: a hardware cache of popular virtual-to-physical address translations. A better name: an address-translation cache. | B03 |
| TLB hit | The TLB holds the translation for this VPN; the physical address is formed without touching the page table. | B04 |
| TLB miss | The translation isn't in the TLB; the page table in memory must be consulted, then the TLB updated and the instruction retried. | B04 |
| Hit rate | Number of hits divided by the total number of accesses. | B05 |
| Spatial locality | If a program accesses memory at address x, it will likely soon access memory near x. | B06 |
| Temporal locality | An item recently accessed will likely be re-accessed soon. | B06 |
| Hardware-managed TLB | The hardware walks the page table on a miss; it must know where the table is (page-table base register, CR3 on x86) and its exact format. CISC-era design. | B07 |
| Software-managed TLB | On a miss the hardware raises an exception; an OS trap handler looks up the page table and updates the TLB with privileged instructions. RISC design (MIPS, SPARC). | B07 |
| Wired / unmapped | Ways to keep the miss handler from missing: run it from unmapped physical memory, or reserve permanently valid TLB entries for it. | B07 |
| Fully associative | A translation can be in any TLB entry; the hardware searches all entries in parallel. | B08 |
| TLB entry | VPN, PFN and other bits: valid, protection, ASID, dirty… | B08 |
| TLB valid bit | Says whether the entry holds a valid translation; not the same as the page-table valid bit. | B08 |
| Flush | Empty the TLB on a context switch by setting all valid bits to 0. | B09 |
| Address space identifier (ASID) | A short per-process tag (e.g. 8 bits) in each TLB entry, so translations of different processes can coexist. | B10 |
| Cache replacement | Choosing which old entry to evict when a new one is installed. | B11 |
| LRU / random | Evict the least-recently-used entry / evict a random one. | B11 |
| TLB coverage | The amount of memory the TLB can map; programs touching more pages than fit suffer many misses. | B13 |
| Culler's Law | RAM isn't always RAM: accessing a page not mapped by the TLB can be costly. | B13 |

## Script

### B01 — Every access, twice  `cold open` (~0:45)
**Student** (frustrated): Last episode I finally understood paging. Chop memory into pages, keep a page table, done.

**Professor** (happy): Done and beautiful.

**Student** (confused): Except… the page table lives in memory. So every time my program loads one number, the hardware first has to load the page-table entry to find where that number is.

**Professor** (worried): Two memory accesses for every one you asked for. Including every instruction fetch.

**Student** (sad): So paging makes everything twice as slow?

**Narrator (V.O.):** If nothing else changed, roughly, yes. Memory is already slow compared to the CPU. Paying that trip twice, on every single reference, is prohibitively slow.

*Visual idea:* A CPU and a physical memory column. One load arrow leaves the CPU, but first takes a detour to a page table inside memory, comes back, and only then goes to the data. A counter beside it reads "memory trips: 2" for each access, ticking up fast.

### B02 — The Crux  `crux` (~0:30)
> **THE CRUX: HOW TO SPEED UP ADDRESS TRANSLATION**
> How can we speed up address translation, and generally avoid the extra memory reference that paging seems to require? What hardware support is required? What OS involvement is needed?

**Narrator (V.O.):** So here is what we need to figure out: how can we speed up address translation? How can we avoid the extra memory reference that paging seems to require? What hardware support is required? What OS involvement is needed?

**Narrator (V.O.):** When the OS wants something to be fast, it usually asks its old friend for help: the hardware.

*Visual idea:* Crux card (VIRT accent), read aloud, docks to the strip. The Computer appears in a corner with a happy face.

### B03 — A cache for translations  `build-up` (~0:50)
**Narrator (V.O.):** The help is a small piece of hardware inside the chip's memory-management unit, the MMU we met in episode fifteen. For historical reasons it has a terrible name: the **translation-lookaside buffer**, or **TLB**.

**Professor** (explaining): Don't let the name scare you. A TLB is just a **cache** of popular virtual-to-physical translations. A better name would be an *address-translation cache*.

**Narrator (V.O.):** On every memory reference, the hardware checks the TLB first. If the translation is there, it's done in a flash, *without* touching the page table at all. The page table still has every translation. The TLB just keeps the ones we used recently, close to the CPU.

**Student** (curious): Like the CPU cache from the multiprocessor episode? Same trick, different data?

**Professor** (proud): Exactly the same trick. And it matters so much that, in a real sense, TLBs make virtual memory possible.

*Visual idea:* The MMU box from episode 15 opens to reveal a small table inside it, labelled TLB, with a few rows "VPN → PFN". The far page table in memory stays where it is. Term unveil: TLB.

### B04 — Hit or miss  `build-up` (~1:10)
**Narrator (V.O.):** So what does the hardware actually do with it? Let's follow one virtual address. First, split it, as we did last episode: the **virtual page number**, the VPN, and the offset inside the page.

**Narrator (V.O.):** Then look the VPN up in the TLB. If it's there, that is a **TLB hit**. Take the page frame number from the entry, glue the offset back on, and that's the physical address. A quick protection check, and memory is accessed. One trip.

**Narrator (V.O.):** If the VPN is not there, that is a **TLB miss**. Now the hardware does the slow thing: it finds the page-table entry, at the page-table base plus VPN times the size of an entry, and reads it from memory. That's the extra trip. If the entry is valid and the access allowed, it **inserts** the translation into the TLB, and then **retries** the instruction.

**Student** (surprised): Retries? It runs the same instruction again?

**Professor** (explaining): Yes, and this time the translation is in the TLB, so it hits. A miss is just a slow detour that ends in a hit.

**Narrator (V.O.):** If the page-table entry is invalid, or the access breaks its protection bits, the hardware raises a fault instead, and the OS takes over. Same as last episode.

*Visual idea:* An address chip "VPN | offset" enters the MMU. Hit path: the matching TLB row flashes green, the PFN slides out and joins the offset, a blue physical chip goes to memory. Miss path: the TLB flashes red, an arrow detours to the page table in memory, the PTE row comes back, is written into a TLB row, and the instruction replays and turns green.

### B05 — Walking an array  `build-up` (~1:30)
**Narrator (V.O.):** A miss costs a trip; a hit costs almost nothing. So is the TLB worth it? That depends on how often we hit. Let's count, on a tiny example.

**Narrator (V.O.):** A toy machine with an eight-bit virtual address space, and sixteen-byte pages. That makes sixteen virtual pages: four bits of VPN, four bits of offset. In it, an array of ten four-byte integers, starting at virtual address one hundred.

**Narrator (V.O.):** One hundred is on page six, offset four. Only three integers fit on that page: a zero, a one, a two. The next four, a three to a six, sit on page seven. The last three are on page eight.

**Narrator (V.O.):** Now a loop sums the array. To keep it simple, we pretend the only memory accesses are to the array. a zero: page six is not in the TLB. Miss. a one: same page, already loaded. Hit! a two: hit. a three: page seven, miss. Then hit, hit, hit. a seven: page eight, miss. Hit, hit.

**Student** (excited): Seven hits out of ten!

**Professor** (happy): A **hit rate** of seventy percent: hits divided by accesses. And that's the first time the program ever touched this array.

*Visual idea:* Figure 19.2 as a 16-row page grid (VPN 00–15 × offsets 00–16), a0–a9 placed on rows 6–8. A small 4-entry TLB beside it. A cursor walks a0…a9; each access stamps "miss" (red) or "hit" (green) on a row of ten marks, and misses write a new TLB row. A readout ends "7 / 10 = 70%".

### B06 — Locality  `build-up` (~1:20)
**Student** (curious): But why seventy? Where do all the hits come from?

**Narrator (V.O.):** From the way the array is laid out. Its elements sit right next to each other, so they share pages, and only the first access to each page misses. That is **spatial locality**: if a program touches address x, it will probably soon touch memory near x.

**Narrator (V.O.):** Page size matters too. With pages twice as big, thirty-two bytes, the same loop would miss even less. Real pages are more like four kilobytes, so a dense array walk misses only once per page: about one miss for every thousand integers.

**Narrator (V.O.):** And if the program runs the loop again soon after, every access hits. Ten out of ten. That is **temporal locality**: something used recently will probably be used again soon.

**Professor** (explaining): Every cache bets on these two habits. Many programs have them, and then the hit rate is high.

**Student** (curious): Then why not make the TLB huge, and keep every translation in it?

**Professor** (thinking): Physics. A fast cache has to be small, close to the processor. A big one is a slow one, which defeats the purpose. So we're stuck with small, fast caches, and the question is how to use them well.

*Visual idea:* The ten marks regroup by page (three, four, three), with only the first of each group red. The page rows stretch to double width: one red mark disappears. A second loop pass: ten green marks. Tip card "Use caching when possible" with two small icons: neighbouring cells (space) and a looping arrow (time).

### B07 — Who handles the miss?  `build-up` (~1:40)
**Narrator (V.O.):** So far the hardware did all the work on a miss. But that's a choice, and it brings us to a question every TLB must answer: who handles a miss, the hardware or the OS?

**Narrator (V.O.):** In the old days, chips had big, complex instruction sets, called **CISC**, and their designers didn't much trust those sneaky OS people. So the hardware handled the miss entirely. That's a **hardware-managed TLB**. To do it, the hardware must know exactly *where* the page table is, through a page-table base register, and its *exact format*. Intel x86 works this way: the register is called CR3, and the table has a fixed format we'll see next episode.

**Narrator (V.O.):** Later, simpler **RISC** chips, like MIPS and SPARC, made a different choice: a **software-managed TLB**. On a miss, the hardware just raises an exception. The CPU switches to kernel mode and jumps to a trap handler, code in the OS. The handler looks up the page table, updates the TLB with special privileged instructions, and returns from the trap. The hardware retries, and the instruction hits.

**Student** (curious): Wait. After a system call we return to the instruction *after* the trap. Here we go back to the same one?

**Professor** (proud): Sharp. A TLB-miss trap must resume at the instruction that *caused* it, so the hardware saves a different program counter.

**Student** (confused): And what if the miss handler itself misses in the TLB?

**Professor** (worried): Then you get an infinite chain of misses. The OS avoids it: keep the handler in physical memory that is **unmapped**, never translated, or reserve a few permanent TLB entries for it. Those are called **wired** translations, and they always hit.

**Narrator (V.O.):** Why bother? Flexibility: the OS can use any data structure it likes for the page table, without changing the hardware. And simplicity: on a miss, the hardware does almost nothing.

*Visual idea:* A split: left "hardware-managed" (CISC, x86 chip, CR3 arrow into the page table, walking it itself), right "software-managed" (RISC, chip raises a red exception flag across the user/kernel line, an OS handler runs and writes a TLB row, returns). The miss-handler-misses moment: a loop arrow spinning, broken by a padlock on two "wired" rows.

### B08 — What's in an entry  `build-up` (~1:00)
**Narrator (V.O.):** Now let's open the TLB and look inside. A typical TLB has thirty-two, sixty-four, or a hundred and twenty-eight entries. And it is **fully associative**: a translation can sit in any entry, and the hardware searches all of them in parallel.

**Narrator (V.O.):** That's why each entry stores both halves: the VPN *and* the PFN. Since a translation could be anywhere, the VPN is how the hardware recognizes it. Then come the other bits. A **valid** bit: does this entry hold a translation at all? **Protection** bits, as in the page table: code might be read and execute, heap read and write. And a few more we'll meet shortly, like an address-space identifier and a dirty bit.

**Student** (confused): Valid? The page table already had a valid bit.

**Professor** (explaining): A different one, and a common mistake. An invalid page-table entry means the process never allocated that page: touching it is a bug, and the OS usually kills the process. An invalid TLB entry just means the slot is empty. At boot, every TLB entry starts invalid, and fills up as programs run.

*Visual idea:* The TLB grows into a proper table of 8 rows with columns VPN | PFN | valid | prot; all rows search-flash at once when a VPN arrives. Aside card "TLB valid bit ≠ page-table valid bit": a page-table row with valid 0 and a skull; a TLB row with valid 0 that's just empty.

### B09 — Context switches  `build-up` (~1:00)
**Narrator (V.O.):** That valid bit is about to be useful, because there's a new problem. The TLB holds translations that only make sense for the process that is running right now.

**Narrator (V.O.):** Say process one is running, and its virtual page ten lives in physical frame one hundred. The OS switches to process two, whose virtual page ten lives in frame one hundred seventy. If both entries sit in the TLB, VPN ten points to frame one hundred *and* to frame one hundred seventy, and the hardware cannot tell which entry belongs to whom.

> **THE CRUX: HOW TO MANAGE TLB CONTENTS ON A CONTEXT SWITCH**
> When context-switching between processes, the translations in the TLB for the last process are not meaningful to the about-to-be-run process. What should the hardware or OS do in order to solve this problem?

**Narrator (V.O.):** Which gives us our second crux: how to manage TLB contents on a context switch? When context-switching between processes, the translations in the TLB for the last process are not meaningful to the about-to-be-run process. What should the hardware or OS do in order to solve this problem?

**Student** (excited): Easy. Empty the TLB on every switch.

**Professor** (thinking): That works, and it's called a **flush**: set every valid bit to zero. A software-managed system has a privileged instruction for it; a hardware-managed one can flush whenever the page-table base register changes. No process ever sees a wrong translation.

**Professor** (worried): But each time a process runs, it starts cold, and misses on every page it touches. Switch often, and that adds up.

*Visual idea:* Two process blobs (P1 coral, P2 mint). The TLB has rows "10 → 100" (coral) and "10 → 170" (mint); a VPN-10 chip arrives and both rows flash, with a "?" between them. Second crux card. Flush: all valid bits drop to 0 in a wipe; then P2 starts and stamps a run of red misses.

### B10 — Name tags: the ASID  `build-up` (~0:55)
**Narrator (V.O.):** So flushing is correct but wasteful. To share the TLB across context switches instead, some hardware adds one more field to each entry: an **address space identifier**, or **ASID**.

**Professor** (explaining): Think of it as a process ID, but shorter. Eight bits, say, instead of thirty-two.

**Narrator (V.O.):** Now the two entries are VPN ten, ASID one, frame one hundred, and VPN ten, ASID two, frame one hundred seventy. No confusion. The hardware also needs to know who is running, so on every context switch the OS sets a privileged register to the current ASID.

**Narrator (V.O.):** One more curiosity. Two entries can point to the *same* frame: process one maps its page ten, process two its page fifty, both to frame one hundred one, both read and execute. That is **sharing**: two processes using one copy of a code page, like a shared library, which saves physical memory.

*Visual idea:* An ASID column slides into the TLB; the two rows get coral "1" and mint "2" tags; the CPU's current-ASID register reads 1, then 2 after a switch, and only the matching row lights. Then two rows (10, ASID 1) and (50, ASID 2) both draw arrows to frame 101 in physical memory.

### B11 — Who gets evicted?  `build-up` (~1:00)
**Narrator (V.O.):** One last issue, the one every cache has. The TLB is small. When it's full and a new translation arrives, an old one has to go. That's **cache replacement**.

> **THE CRUX: HOW TO DESIGN TLB REPLACEMENT POLICY**
> Which TLB entry should be replaced when we add a new TLB entry? The goal, of course, being to minimize the miss rate (or increase hit rate) and thus improve performance.

**Narrator (V.O.):** And so, a third crux: how to design TLB replacement policy? Which TLB entry should be replaced when we add a new TLB entry? The goal, of course, being to minimize the miss rate, or increase hit rate, and thus improve performance.

**Narrator (V.O.):** We'll study these policies properly when we get to swapping pages to disk. For now, two classics. Evict the **least-recently-used** entry, **LRU**, betting on locality. Or evict one at **random**.

**Student** (confused): Random? That sounds lazy.

**Professor** (happy): Lazy, simple, and sometimes smarter. Take a TLB with four entries, and a loop over five pages. LRU always throws out exactly the page we need next: every access misses. Random does much better.

*Visual idea:* A 4-entry TLB and five page tiles 1–5 in a loop. LRU run: each new page evicts the oldest, which is always the next one needed; the miss marks are all red. Random run: some green marks appear. The mechanism/policy spotlight icon for "which one to evict".

### B12 — A real TLB  `big picture` (~1:00)
**Narrator (V.O.):** Let's see how all these pieces look in a real chip: the MIPS R4000, which uses a software-managed TLB.

**Narrator (V.O.):** It has a thirty-two-bit address space with four-kilobyte pages, so you'd expect a twenty-bit VPN. But only nineteen bits: user addresses only use half the address space; the rest is for the kernel. The PFN has twenty-four bits, enough for sixty-four gigabytes of physical memory.

**Narrator (V.O.):** Then the bits we know. A **global** bit, for pages shared by every process: if it's set, the ASID is ignored. An eight-bit ASID.

**Student** (curious): Eight bits is only two hundred fifty-six processes. What if more are running?

**Professor** (thinking): Good question. I'll leave it with you.

**Narrator (V.O.):** A dirty bit, set when the page has been written. A valid bit. Three coherence bits, for how the hardware caches the page. Some slots are reserved for the OS, set with a *wired* register. And four instructions to manage it all: probe, read, write a given entry, write a random entry. All privileged. Imagine what a user process could do if it could rewrite the TLB: just about anything.

*Visual idea:* Figure 19.4: a 64-bit entry drawn as two rows of bit cells with fields VPN (19), G, ASID (8), PFN (24), C, D, V, unused cells in grey. Each field lights as it is named. The four instruction names TLBP, TLBR, TLBWI, TLBWR appear with a red padlock.

### B13 — RAM isn't always RAM  `big picture` (~0:55)
**Narrator (V.O.):** So here's the big picture. With a small TLB on the chip, most memory references never touch the page table. In the common case, a program runs almost as if memory weren't virtualized at all.

**Narrator (V.O.):** But not every program. If a program touches more pages in a short time than the TLB can hold, it misses again and again. That's called exceeding the **TLB coverage**. One fix, for the next episode: bigger pages, so each entry covers more memory. Database systems love this.

**Professor** (explaining): The book has a law for it, named after David Culler: **RAM isn't always RAM**. Random-access memory sounds like every byte costs the same. With a TLB, a page that isn't mapped right now can cost you a lot.

**Narrator (V.O.):** And one more catch: the TLB sits right in the CPU's path. If the caches are indexed by physical address, translation has to happen *before* every cache access. There are clever ways around it, like caches indexed by virtual address, but that's a story for hardware designers.

*Visual idea:* The whole picture assembled: CPU → MMU with TLB → memory, with the page table dim in the background; a stream of green hits flows straight through. Then a program scatters accesses over many pages: the TLB thrashes red. Tip card: "RAM isn't always RAM (Culler's Law)".

### B14 — Recap  `recap` (~0:35)
**Narrator (V.O.):** So, today:
1. Paging needs an extra memory access per reference. A **TLB**, a small hardware cache of translations, removes it in the common case.
2. On a **hit**, the PFN comes straight from the TLB. On a **miss**, the page table is walked, the TLB is updated, and the instruction is retried.
3. TLBs work because programs have **spatial and temporal locality**.
4. Misses are handled by the **hardware**, or by an **OS trap handler**.
5. Context switches need a **flush** or **ASIDs**; a full TLB needs a **replacement policy**, like LRU or random.

*Visual idea:* Five-item recap list with small icons: the TLB table, a green/red hit-miss pair, the array grid, the exception flag, the ASID tags.

### B15 — Teaser  `teaser` (~0:20)
**Student** (curious): So translation is fast now. Is paging finished?

**Professor** (worried): Speed, yes. But remember how *big* a page table is: one entry for every virtual page, for every process. Most of them empty.

**Student** (frustrated): Megabytes of nothing.

**Professor** (proud): Next time we shrink them: **advanced page tables**.

*Visual idea:* A page table column stretches tall, almost all rows dim and invalid; several copies, one per process, stack up behind it. End card: "Next: 20 · Advanced Page Tables".

## Cut / deferred material
- **Homework (`tlb.c`, measuring TLB size and miss cost):** cut.
- **References:** cut. The TLB name history (lookaside buffer, Atlas) is reduced to "for historical reasons".
- **Full pseudocode of Figures 19.1 and 19.3:** shown as the hit/miss flow, not line by line.
- **RISC vs. CISC aside:** reduced to one sentence each in B07 (complex instructions / simple ones).
- **MIPS page mask field and the 256-process question:** the question is asked in B12 and left open, as the book does; page mask cut.
- **Physically- vs. virtually-indexed caches:** one sentence in B13.
- **Dirty bit use and LRU in depth:** deferred to the swapping episodes (21–22).
- **Multi-level page tables and larger pages:** named only; episode 20.

## Callbacks & setups
- Callbacks to earlier episodes:
  - **18 (paging), assumed:** VPN/offset split, page table, PFN, PTE, page-table base register, valid and protection bits; the "paging is slow and big" problem it left open.
  - **15 (MMU):** the TLB lives inside the MMU box; faults and exceptions as in base/bounds.
  - **10 (multiprocessor scheduling):** the CPU cache and locality (the `CacheCPU` prop); "same trick, different data".
  - **06 (LDE):** traps, return-from-trap, kernel mode, privileged instructions; the different PC on return in B07.
  - **04/07:** context switches, processes P1 and P2.
  - **Mechanism vs. policy:** TLB lookup is mechanism; replacement is policy (B11).
- Setups paid off in later episodes:
  - **20 (advanced page tables):** page-table size (B15), multi-level tables on x86 and bigger pages (B07, B13).
  - **21–22 (swapping):** replacement policies such as LRU, the dirty bit.

## Open questions
- **Dependence on 18:** written before episode 18's script existed. I assume 18 introduced VPN, offset, PFN, PTE, the page-table base register and the "paging is slow / page tables are big" teaser. Recheck the B01 and B15 callbacks against 18's final script.
- **The 256-process question (B12):** the book leaves it as a question for the reader; the Professor does the same. Answering it (flush or recycle ASIDs) is another option.
- **Length:** ~14:00 is within range but on the long side. B12 (MIPS entry) is the easiest cut if needed.
- **Unveiled key terms:** TLB (B03), spatial locality (B06) and ASID (B10); TLB hit/miss and everything else are notes or spoken only (the scene file follows this).
