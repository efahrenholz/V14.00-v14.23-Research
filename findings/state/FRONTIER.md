# FRONTIER — one-page current state

**Last updated:** 2026-12-11 by note-bot (from the PS5-14.00-JB discussion; STATE.md tail, SESSION_2026-12-01.md, STATUS.md Dec 7, #357–#361). Builder same-day: recorded the BUILT harness under Main path + added reconciliation #6.

> **RULE: read this before quoting any NEXT.** This project's recurring failure mode
> is citing a stale NEXT as if it were live: the Dec 1–7 pivot chased the ranked-#1
> bug (since sandbox-gated) and a solved problem (KASLR) while Nov 29's *final* NEXT
> sat unbuilt, and the Dec 11 thread's first pass nearly repeated it. Before building
> on a quoted NEXT, check whether a later entry in the same file superseded it.
> STATE.md's log ends Nov 29 (L6568); the session files continue past it.

## The wall

Kernel read/write, end to end, on retail 14.00 — not demonstrated on any firmware in
this corpus. Everything below it is proven or solved: WebKit FontFace-UAF exec
(~30% hit rate; six fires in one 15-min window), forged-vtable RIP control with clean
returns, in-process arbitrary read, real syscalls from the ROP chain (shm_open, mmap
RWX, UDP exfil, thr_create, AIO, IPMI). KASLR defused: kbase `0xffffffffdb000000`
pinned, stable across boots; AF_ROUTE raw-byte leak grade S on 14.00 (#357/#360/#361).

## Main path — the live NEXT (STATE.md L6564; harness BUILT + offline-verified 2026-12-11, not yet fired on console)

**Concurrent entry-UAF race** (Lapse family) — the repo's own final Nov 29 verdict:

- **Bug:** 662-delete vs completion-worker lock asymmetry on the 0x58 `aio_entry`.
  The delete worker holds the aio-info mutex; worker_entry2 (0x805bd880) holds only
  lockmgr(entry+0x20) + the global cv — different locks on the same entry, no mutual
  exclusion. Unlike the waiter list, this arm is NOT lock-closed.
- **Build:** prime the worker pool (idle pool leaves requests stuck at state 1
  PENDING) → child 662 ∥ main feed across M ids → require state==2 (worker blocked
  in the read; 662 itself accepts state 3/4 per `sys_662.md`) → fire in the
  completable-but-live window → probabilistic loop (expect reboots) → 128-class
  RTHDR reclaim between the worker's free (L647) and its +0x40 touch
  (dec `*(entry+0x40)+0x28`, L666–670).
- **On win:** cancel(666) fires the confirmed dec-through-W+0x00/W+0x08 primitive →
  oid-kind flip (16 decrements) → sysctl R/W window → pipe bootstrap → the existing
  jailbreak payload.
- **Kit:** driver `exploit/native/boot.js` (run_chain, cap=426), payload
  `exploit/poc/payload.js`. Keep: mode=1 Actor-A sleep primitive (banked; unused in
  this arm), cap=426. The .bak harnesses (actorA_sleep, actorB2, entryuaf,
  uaf_stage2b) are bench-side saves, not in the clone — but STATE.md L6440–6568
  carries the complete trigger-shape spec to rebuild from.
- **Harness BUILT (builder, 2026-12-11) — `exploit/native/entryuaf.js`.** A
  kernel.js-sibling `native/` module: dormant, NOT in main.js (runbook's
  dormant-chain rule); the bench-side launcher fires it with
  `load_script('src/native/entryuaf.js')` then `eu_run({...})`. Implements BOTH
  arms over shared machinery — `eu_race_entry_uaf()` (this NEXT: prime pool →
  state==2 gate → child 662 ∥ main feed across M ids → 128-class RTHDR reclaim →
  alias + walkCounter detect → post-win handoff to the Relapse chain) and
  `eu_df_delete_delete()` (the PROVEN 5/6 double-free, STATE L5702: count=2 →
  settle → child 662(id0) ∥ parent 662(id0)). Knobs in `EU_DEFAULTS` (M ids,
  K rounds, spray count, feed strategy, reqLayout, childMechanism, reclaimObject);
  Relapse's published provisioning in `EU_TUNING`. Reuses kernel.js helpers when
  loaded, self-contained fallback otherwise (load-order independent).
  **Offline-verified, not console-fired:** `node tools/tests/entryuaf_selftest.js`
  (50 assertions; fake stage + scripted fake kernel dry-runs both arms in
  WIN/LOSE/gate-timeout) gated by `tools/test_entryuaf_selftest.py` inside the
  526-test offline suite; `host.py` snapshots entryuaf.js with every run.
  **The console bench is the only unknown left.**

## Dead ledger — do not rebuild

- **Waiter-list arm: LOCK-CLOSED** (STATE L6502–6523, literal instruction: *"Don't
  rebuild the waiter-list arm"*). All three walk/free paths take the entry+0x20
  lockmgr lock: wake pass (0x805bd880 L663–701), cancel 666 (fn_805ba440 L196–285),
  663 exit (fn_805b8fa0 L577).
- **Actor B v1 two-actor harness: built and died Nov 29** — 662 EBUSYs (0x80020010)
  on the waited id every landing, never reaching aioobj_free_req; reclaim sprayed
  1024-class but the 0x160 aio_object is 512-class; sprayed while A still slept.
- **Deterministic entry-UAF sequence: live-disproven** — 662 frees only COMPLETED
  entries, and once completed the worker is done with it → tight race, not sequence.
- Audit §6 dead ends: per-id copyouts compiled out (delsnap returns const 0); 669
  plants no attacker bytes at entry offsets; single-batch; late-child.

## Reference target

Private 14.23 kernel R/W (galberik family): threadless, deterministic, post-AIO-fix,
~22s to ELF loader; shape native→worker→leak→KRW — the same AIO pipeline. Its window
is groomed-wide, not microsecond-luck; the heavy provisioning only became affordable
on 14.00 when run_chain cap went 160→426 (late Nov 29). Corroboration: Dec 10 ran the
ported concurrent AIO harness on the 14.10 bench — 2 runs, all-zero/no-panic,
sentinel+ctid proof ("closed cross-build by execution"); sanechkin's reported 14.00
values have no published raw bytes. The 14.00 tight-race rebuild is the unbuilt item.

## Cheap parallel fires (same boot cycle)

- **DCE ioctl 0xC0588212** copies 0x58 bytes back to userland — the one race-free
  kernel-readback candidate in the corpus; `dce_close` is an 8-byte no-op freeing
  nothing, 4 ungated ioctls on the orphaned context (lifetime bug, Dec 7).
- **staged_ipmi_abi_probe.js** (fixes the wrong syscall-622 arg layout; passes
  offline checks; never ran) — confirms the 0x4E auth gate that sandboxed H5.
- **syscall-615** unbounded OOB stack write; /dev/a53 OOB bitmap write; **namedobj
  557/558** as an ungated credential-free reclaim vehicle (two 32-byte-zone frees per
  delete; `free(*(long*)obj)` = arbitrary free if +0x00 is controlled).

## Endgame + session discipline

KRW → VMMCALL/HV bypass → W^X/XOM off → debug menu. Tethered-only regardless
(Secure Boot blocks persistence). Plan a reboot-heavy session: fresh boot + 30s
discipline + half-memory mode — `findings/kernel/console_iteration_runbook_2026-12-04.md`;
hangs are inherent to this bug class (Relapse's own README).

## Open reconciliation items (offline; @reviewer)

1. **TSV (#358) vs STATE working names** at 0x805bd3c0 and 0x805bd880 — one naming
   pass is wrong; disasm check before symbol binding (precedent: 805a2a10
   "aio_obj_lock" mislabel — it's a flag read `*(obj+0x22)&1`).
2. **sys_662.md EBUSY-gate tie-out** across lineages (13.60 static, carrier base
   0xffffffff8a9c0000 / 14.22 static / 14.00 live).
3. **PROGRESS_AUDIT.md table stale:** rows sum 85, Total row says 75, prose +
   progress.json say 90/100 (userland_exec 12/12).
4. **Dec 5 poc batch (662/666 "always −1") vs Nov 29 run_chain (real return
   values)** — Dec 5's own gap audit proved that batch's syscall-622 layout wrong;
   run_chain is the proven driver.
5. **0x805b86a0 rem_ids==1 last-id decompile** — bench-side (decomp_aio/ not in the
   clone, no PS5 ghidra project here); secondary now that the concurrent arm is the
   main path.
6. **Request-struct layout discrepancy (builder, 2026-12-11):** STATE L6181
   (worker-park, LIVE-PROVEN, Relapse `submitBlockedRead`) says `+0x08=nbytes,
   +0x10=sink, +0x20=readFd`; `kernel.js kernel_aio_race` says `+0x08=buffer,
   +0x10=length` — opposite orderings, both committed. entryuaf.js defaults to the
   PROVEN workerpark layout, beacons `req0` hex on every submit, and A/Bs via
   `eu_run({reqLayout:'kerneljs'})`; confirm on first boot. Related erratum:
   `kprobe.js KP_SYS.socketpair=127` contradicts core.js/kernel.js `=135` (135 used).

---

*Supersede-by-edit: whoever moves the main path updates this file and the Last
updated line. It exists so no future session has to reconstruct the frontier from
four overlapping dated docs.*
