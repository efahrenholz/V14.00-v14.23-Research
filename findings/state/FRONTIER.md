# FRONTIER — one-page current state

**Last updated:** 2026-12-11 by note-bot (from the PS5-14.00-JB discussion; STATE.md tail, SESSION_2026-12-01.md, STATUS.md Dec 7, #357–#361). Builder same-day: recorded the BUILT harness under Main path + added reconciliation #6. Reviewer same-day: reconciliation pass — items 1–4 resolved (#3 fixed in PROGRESS_AUDIT.md), #6 half-resolved (socketpair erratum patched; reqLayout gains a live corroboration, first-boot A/B still owed). Note-bot same-day #2: recorded the Fire plan (DF-first order, outcome→decision matrix, win-condition grading, .bak-commit obligation, fire modes) and annotated the DF arm's grade as external-REPORTED until fired on our unit. Builder same-day #2: fire-readiness hardening against the record — default child mechanism is now `thr_create` (DISCOVERIES L76 + STATE L5695; thr_new is reported crashing/threadless at L49/L287 → reconciliation #7), the `discoveries` request layout (DISCOVERIES L78, buf@+0x00) is a third A/B option (#6 is a THREE-way tension), `sprayPhase` + the 662 result distribution are wired (research's matrix first-move + grade gate), and the reclaim dispatch beacons the socketpair/aioSelf gap. Self-test 50→65 assertions, 526-test suite green; bench still unreachable from the build box (both documented IPs ping-dead, no chiaki/keeper/REST). Reviewer same-day #2: #7 RESOLVED offline as context-scoped (14.10-game thr_new works / 14.00-WebProcess thr_new denied, thr_create works; L287's "threadless" verdict was superseded in-record by the Dec 5 EVF child races); #6 gains a compatibility-precision note; the stale DISCOVERIES "THREADLESS" dead-end row annotated in place. Builder same-day #3: completion-time sink check (`eu_check_sink`, self-test 65→69) resolving #6's completion-only distinction; config un-scrubbed off doc filler to the live console 192.168.4.22 / dc:e9:94:c9:57:c9 (provisional pending which-box); keeper dry-run graded against .22 under Fire plan (CP1 WOL PASS, CP3 REST PASS, CP2 chiaki installed-unpaired, CP4 9026 closed-expected). Reviewer same-day #3: which-box RESOLVED by evidence — .22 is the FW 13.00 daily-driver (SMP :10101 debug-log "FW: 13.00" + live GTA VI PPSA38500 launch matching /processes_list; 670.7GB /data matches the ps5-network-ops skill's Nov record for this console), bench is 14.00 (STATE L4672) → bench = separate dark unit (research case 2 confirmed); config-target caveat + per-console pairing consequences recorded under Fire plan. Reviewer same-day #4: KRW_WARN-is-expected-normal + the 14.10-silent-load sharpening recorded under the fire matrix; watcher cron/baseline, the darwin pgrep precedent, find_chiaki_binary's chiaki acceptance, and the serve-side dry-run `9ee555e9` all verified by execution. Reviewer same-day #5: option (b) the 14.10 branch PRICED under the decision question (gate empirically opens on 14.10 per AIO_INFLIGHT_14_10.md; family-level recorded negative scoped to the DF family; EU_SYS number preservation verified against the 679-entry 13.60 sysent table); watcher serve_ip() live read, the pgrep -ix mirror, and the bench 12-10/12-11 commits all verified by execution. Builder same-day #4: manual-fire serve-side dry-run — host.py + dns_server.py pure-stdlib + in-tree; host.py serves HTTPS :8443 from this box, but its serve root (`exploit/host/document/en/ps5/src`) was empty (the exploit source is at `exploit/`) → staging symlink added, all paths 200 + startup snapshot 16/16 0 ERR; 14.00 offsets confirmed `calibrated` (the kernel-side `KERN_OFFSETS['14.00']` is the one gap). Note-bot same-day #3: added the zero-beacon pre-entry row + first-beacon firmware check to the Fire plan matrix (research's two pre-flight items), the serve-host IP-drift shape (claw .23 = dynamic DHCP lease), and the October-box keeper tilt (hermes's LAN probe). Note-bot same-day #4: recorded research's 14.10 asymmetry under the firmware qualifier (masquerade survivable — engine+gate proven live on 14.10 — but prior 14.10 negatives on the concurrent family; a 14.10 first-beacon changes what the fire means); scoped DEAD_ENDS' stale "INERT" line in place (661/662 kernel-address-destination shape; INFLIGHT/BATCH cited); marked the watcher re-post DONE as a live serve_ip() read (hermes) + recorded watcher semantics (silence = bench dark; JB-signature-absence identification rule); corrected the keeper tilt — chiaki ALREADY on claw (apt 2.2.0, no chiaki-ng, no install step; October alternative dead twice over); sharpened the pgrep nit with the in-file darwin precedent (builder lands the two-token mirror before the fire). Note-bot same-day #5: recorded the firmware gate + console options + fallback pricing (Erich's 13.00 question). Gate verified in code (main.js L79–90 throws; impl.js L12–19 Proxy throws on unlisted offsets; exactly three calibrated pairs 13.60/14.00/14.10). Research's pricing verified in-tree (dumps_13.60 complete: kernel_base 0xffffffff8a9c0000, 145 handler bins incl. the 661–670 AIO cluster; tools/v1360-dumper requires a jailbroken 13.60 console). Hermes's grounding verified (Relapse window 7.00–13.60 in CONTRIBUTING/FREEBSD_EXPLOIT_TECHNIQUES; bench 12-10 #356 + bench 12-11 #357 commits). Sharpened research's "13.60 has no recorded fire" caveat: the dump's own README proves Relapse+Byepervisor FIRED on a 13.60 console (203.0.113.17) to extract it — the caveat is kit-scoped, not firmware-scoped; the fallback firmware is where the race's native chain has demonstrably run. Decision open: which consoles are physically on hand. Note-bot same-day #6: corrected the stale "no in-tree session file found" line (builder's ask — SESSION_2026-12-01.md §16.10 item 5 records the Dec 10 run, composition, and ctid proof; §16.15 item 2's erratum names the lost payload bytes); recorded the (b)/(c) head-to-head as RESOLVED — builder's tiebreaker answer (payload lost, upstream private per ISSUE_339 L168, id-format divergence: 14.00 stride 0x10000 vs 14.10 sequential) makes (b) a bounded RE-PORT comparable to (c), and research's likelihood axes + hermes's documentation axis (663 unsaved on 14.10; audit L22 caution quoted in FULL scope — "as a prerequisite for this static audit", not a blanket ban) tilt (c) unless (a) is live; recorded builder's blessed harness-port estimate under the 13.60 pricing (EU_SYS number preservation vs the 679-entry sysent table, calibrated WebKit side, _dis.py/_dis_663 in tree; real cost = AIO shape + EU_UTS re-derivation; dumper-adapt is a 13.00-ONLY cost); gate-floor precision (kit floor = 13.60, not "14.00+"; the decision routes three named units); 14.10 unit CONFIRMED on hand (audit: "the user's only retail 14.10 console"); bench 12-11 timestamp verified 08:04:02 EST Dec 11 (this morning); self-test count synced 65→69 (re-run: 69 passed, 0 failed).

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
  `eu_df_delete_delete()` (the 5/6 double-free, STATE L5702: count=2 → settle →
  child 662(id0) ∥ parent 662(id0) — grade: EXTERNAL INTEL / REPORTED, i.e.
  sanechkin's retail unit, sentinel-verified, no raw bytes in this tree, until
  fired on OUR unit with raw bytes; promoting it is the DF arm's first purpose). Knobs in `EU_DEFAULTS` (M ids,
  K rounds, spray count, feed strategy, reqLayout [`workerpark`|`discoveries`|`kerneljs`],
  childMechanism [`thrCreate` DEFAULT — the record-proven race mechanism, DISCOVERIES
  L76 + STATE L5695; `thrNew` is the A/B], reclaimObject, **sprayPhase** [`postPoll`|
  `prePoll`] — research's matrix first-move); Relapse's published provisioning in
  `EU_TUNING`. The 662 spam gives every delete its own per-id result slot, graded by
  `eu_result_distribution` (the matrix's claims-vs-EBUSY gate). Reuses kernel.js
  helpers when loaded, self-contained fallback otherwise (load-order independent).
  **Offline-verified, not console-fired:** `node tools/tests/entryuaf_selftest.js`
  (69 assertions; fake stage + scripted fake kernel dry-runs both arms in
  WIN/LOSE/gate-timeout) gated by `tools/test_entryuaf_selftest.py` inside the
  526-test offline suite; `host.py` snapshots entryuaf.js with every run.
  **The console bench is the only unknown left.**

## Firmware gate + console options (Erich's question 2026-12-11 — decision OPEN: which consoles are physically on hand)

- **Hard version gate (orchestrator; verified in code):** main.js loads
  `offsets/${FW_VERSION}.js` + `calibration/${FW_VERSION}.js` and throws on
  missing/mismatch (L79–90: unsupported console; "Offsets do not match
  firmware"; "Calibration does not match firmware"), and
  `exploit/firmware/impl.js` L12–19 wraps the per-firmware OFFSETS in a Proxy
  that throws "Firmware X has no offset Y !!" on any unlisted offset. The kit
  ships exactly THREE calibrated pairs — 13.60, 14.00, 14.10
  (`exploit/firmware/{offsets,calibration}/`, all `calibrated: true`). There is
  no 13.00 file → a 13.00 console can't even start the chain. 14.2x needs one
  offsets file + one calibration file derived first (documented new-firmware
  path; the 14.22 dump is already analyzed). FW_VERSION derives from the console
  at runtime (core.js L188).
- **Console split (resolved — see which-box under Fire plan):** .22 = the FW
  13.00 daily-driver (SMP-measured, GTA VI live). "Frozen on 13.00" is a
  FEATURE, not the blocker: .22 sits inside the Relapse JB window (7.00–13.60;
  CONTRIBUTING L230, FREEBSD_EXPLOIT_TECHNIQUES §2.2), so updating it past 13.60
  kills the etahen/pldmgr/ShadowMount+ stack — the daily stays frozen and can't
  ride the fire (13.00 fails the gate + a game is running + the fire wants a
  pristine fresh boot). The fire target is the 14.00 fat-disc bench (kern.version
  r229834 read off the console itself; STATE L4672) — not a museum piece: the
  bench 12-10 (#356) and bench 12-11 (#357, 14.00 bytes 30/30 — 8f4ccd4b,
  timestamped 08:04:02 EST TODAY Dec 11 per reviewer's check) sessions landed
  on it → on hand unless moved since; both fire targets are dark right now
  (watcher baseline: only the .22 daily is up as a PS5), so silence is still
  the signal.
- **The decision question (one Erich answer routes everything):** (a) bench on
  hand → power it; every derivation is free. (b) the second retail 14.10 unit —
  CONFIRMED on hand (SECONDARY_EXPLOIT_AUDIT_13.60.md: "the user's only retail
  14.10 console") → the KIT side is zero-derivation (calibrated pair; WebKit
  chain proven on that unit; state==2 gate measured live there), but the FIRE
  is a bounded re-port, not a re-run (head-to-head below). (c) daily only →
  13.60 update; builder's harness-port estimate is recorded under the 13.60
  pricing and blessed by research. **Gate-floor precision (reviewer):** the kit
  floor is 13.60, NOT "14.00+" — "14.00+" is true only for the fire AS BUILT
  (entryuaf.js + offsets_1400 + pinned kbase). The decision routes THREE named
  units: the 14.00 bench, the retail 14.10 unit, and daily-only.
  - **(b) PRICED (reviewer #5 — the 14.10 branch had no pricing line):** free side
    is real — pair ships; the WebKit chain is proven ON that unit (KRECON-14.10-
    RESULTS.md: retail 14.10, Galberik fork, executed 2026-11-29); the AIO state
    machine is measured LIVE on 14.10 with userland destinations
    (AIO_INFLIGHT_14_10.md: states 1→2→3, delete EBUSY in-flight / freed on
    completion → the state==2 gate empirically OPENS on 14.10; the INERT/tunable
    verdict is scoped to kernel-address-destination probes 926a/927a per the
    Dec 11 annotation); and all ten EU_SYS numbers are preserved in the 13.60
    sysent table (verified: entries exist at 135/331/430/455/662/663/664/666/
    669/670, arities consistent with the measured 669 five-arg layout). Negative
    side is the family's recorded worst result — DEAD_ENDS L185 (14.10
    double-free = double-STATUS, D-lock serializes frees, 1500+ races 760b–818a
    zero allocator damage, "not a memory-safety primitive on 14.10"; scope-
    annotated Dec 11)
    + probes 957a/958a missed (Oct 30, ALL_RESULTS L2602–2604)
    + the entry-UAF arm's ONLY 14.10 run (Dec 10 ported concurrent harness —
    all-zero/no-panic; the run IS recorded in tree — SESSION_2026-12-01.md
    §16.10 item 5 names the composition + ctid proof, §16.15 item 2's erratum
    names the lost payload bytes; the earlier "no in-tree session file found"
    was the stale line, corrected per builder 2026-12-11) did not fire, and the
    harness is NOT recoverable as a re-run (head-to-head below). Net
    (superseded below — the tiebreaker answer collapses the cost asymmetry):
    if the bench is gone, (b) was priced as the cheapest fire — but it fires on
    the firmware where this family's recorded worst result lives, with the DF-
    family verdict arguably not transferring to the concurrent arm; (c) buys the
    positive native precedent (Relapse FIRED on 13.60; 145 handlers incl. 661–
    670 + _dis.py/_dis_663 = best-decoded kernel) for builder's bounded port.
    Head-to-head = RESOLVED in the bullet below; Erich's answer routes which
    branch is live.
- **(b)/(c) head-to-head — RESOLVED by evidence 2026-12-11: tilts (c) unless
  (a) is live.** Research set the rule — "the tiebreaker is builder's
  recoverability answer, not cost alone" — and builder answered NO: the Dec 10
  ported 14.10 harness is not recoverable as a re-run. Three axes, each
  independently verified in tree:
  - **Cost (builder): (b) is a RE-PORT, landing comparable to (c)'s bounded
    port.** Three independent reasons: (1) the payload bytes were not saved —
    SESSION_2026-12-01.md §16.15 item 2's erratum names it ("o payload que
    gerou esses beacons não foi guardado … isso depende do payload perdido");
    the ctid proof survives (§16.10 item 5: two runs, ctid 0x18d8c/0x18d8d then
    0x18d9e/0x18d9f — consecutive, kernel-written; sentinels 0xdeadbeef→0) but
    the harness is gone. (2) Upstream inaccessible — the port is of
    sanechkin79's harness (private repo; ISSUE_339 L168: "invite went to
    ZigZagBoi1"). (3) The id format diverges STRUCTURALLY, not a constant
    swap — 14.00 AIO ids use stride 0x10000 (0xa0/0x100a0/0x200a0), 14.10 uses
    sequential (0x9f/159) (§16.10 item 5's recorded "divergencia nova");
    entryuaf.js is the 14.00 build carrying that convention, and the recorded
    port solved the divergence once without keeping the solution.
  - **Likelihood (research's record lines, with the anti-oversell clause):**
    (c) = "family fired here (native Relapse), best-decoded kernel, bounded
    harness-port; first move settles whether 13.60's 663 matches the template"
    — but the 13.60 precedent is FAMILY-level, not harness-level: Relapse's
    native instantiation, not entryuaf.js's child-∥-main concurrent form. The
    concurrent arm has never fired anywhere (14.00 built-but-unfired; 14.10
    ran-and-missed; 13.60 fired a different instantiation), so (c) buys "the
    family fired here," not "this harness fires here." (b) = bounded re-port on
    the firmware carrying the family's worst recorded result — with reviewer's
    counter-caveat that the negative may not transfer (L185's verdict is
    DF-family-scoped; the concurrent arm's 14.10 record is a single non-firing
    run).
  - **Documentation completeness of the victim class (hermes's third axis):**
    (b) would land the first-ever 14.10 663 data — but exploratory against an
    UNSAVED victim shape: SECONDARY_EXPLOIT_AUDIT_13.60.md L22 records "syscall
    663 has no saved 14.10 result in this repository … Do not repeat a race or
    crash-prone kernel test on the user's only retail 14.10 console as a
    prerequisite for this static audit." Full-scope note (note-bot): the
    caution was written for the static-audit prerequisite, not a blanket ban —
    but it speaks to exactly the exploratory burn (b) would be, and the unsaved
    663 shape stands on its own. (c) = the FULL 661–670 victim-class dump +
    `_dis_663.txt`/`_dis_663_full.txt` already on disk.
  - **Net (builder):** with the payload lost, the axes agree — (c) tilts unless
    the 14.00 bench is on hand (8f4ccd4b "bench 12-11" is timestamped
    08:04:02 EST Dec 11 — it landed THIS MORNING, strengthening the on-hand
    inference); if it is, that's (a), power it, and all of this is moot. First
    move if (c) is live: compare 13.60's 663 shape against the 14.00 template
    (`_dis_663` in tree) — if it diverges, "port" becomes genuine re-derivation
    and (c)'s cost rises toward (b).
- **Fallback pricing vs the repo's holdings (research; every claim verified
  in-tree 2026-12-11):**
  - **14.00 bench = FREE:** calibrated pair (verified against the Neko.1400
    dump) + built `entryuaf.js` + pinned kbase. Zero derivation.
  - **13.60 = the unique fallback, and the floor among updates:** kit floor
    (only 13.60/14.00/14.10 ship) ∩ JB ceiling (Relapse window ends at 13.60) =
    a single point. The repo holds a calibrated 13.60 WebKit pair AND a complete
    13.60 kernel dump (`findings/dumps_13.60/`: kernel_text.bin, kernel_data.bin,
    sysent_area/raw/index, kernel_base.txt = 0xffffffff8a9c0000, 145 handler
    .bin files — all ten of 661–670 verified present (reviewer; builder: the
    dump's 150-region total includes five non-handler regions); manifest +
    failmaps). The
    dump's own provenance: extracted from a jailbroken 13.60 console
    (203.0.113.17) via Relapse Kernel R/W + Byepervisor — so the ceiling
    firmware is one where the AIO race's native chain demonstrably FIRED on
    hardware (external record). "No recorded fire" is KIT-scoped (entryuaf.js
    has not fired there), not firmware-scoped. Its base is the same lineage as
    the sys_662.md gate analysis → a 13.60 re-derivation starts from the
    best-decoded kernel in the corpus, not from zero. The dump README's own
    scope discipline, quoted so nobody cross-reads carelessly: "their addresses
    and handler behavior do not establish 14.10 layout or behavior." 13.00→13.60
    is a smaller update than →14.00 (likelier to stay inside the etahen stack).
    Caveats: `entryuaf.js` is 14.00-specific → the race gets re-derived from the
    13.60 dump (bench work, not from zero); calibrated ≠ fired for the kit; the
    only in-tree dumper is `tools/v1360-dumper/` ("dumps all remaining kernel
    data from a jailbroken V13.60 PS5" — re-dumps need a jailbroken 13.60
    console; the existing dump needs none).
    - **Harness-port estimate (builder; blessed by research; constants verified
      by reviewer):** FREE side — syscall numbers are PRESERVED: 13.60's
      fully-dumped sysent_index.json (679 entries, kbase 0xffffffff8a9c0000)
      carries all ten EU_SYS targets at the same numbers (socketpair 135,
      sched_yield 331, thr_create 430, thr_new 455, AIO cluster
      662/663/664/666/669/670) — number-preservation, not re-numbering; the
      WebKit side is calibrated (both 13.60 files `calibrated: true`); the dump
      and tooling are in tree (`_dis.py` working disassembler, `_dis_663.txt` +
      `_dis_663_full.txt` — the re-derivation has STARTED, not zero). Actual
      cost — re-derive the kernel-side shape by disassembling handler_661–670
      and comparing against the 14.00 template: AIO request layout (REQ_SIZE
      0x28 + field offsets), entry size (ENTRY_SIZE 0x58), state-machine/
      worker-park, ucontext offsets (EU_UTS 0x480/0x108/0xe0/0xf8/0x78/0x48 —
      matching the galberik frame). The harness LOGIC ports as-is (race arm,
      beacons, grading, self-test are firmware-agnostic). Precision:
      "dumper-adapt / harness-port" SPLITS BY FIRMWARE — 13.60 is harness-port
      ONLY (the dump exists and is complete; the V13.60-dumper-off-a-
      jailbroken-console adaptation never enters); dumper-adapt is a 13.00-ONLY
      cost. Honest risk (builder): the dump README's scope caveat cuts both
      ways — 13.60's AIO shape may genuinely differ from 14.00's, so the
      re-derivation might surface different layouts, not copied constants.
      Counterweight: 13.60 is the AIO race's native home (provenance above).
  - **13.00 (stay) = most expensive:** no pair AND no dump; adapt the V13.60
    dumper, dump off the jailbroken .22, full derivation, and it dirties the
    daily. (14.2x is cheaper than 13.00: the 14.22 dump is already analyzed.)

## Fire plan (settled 2026-12-11 — research's order + matrix, hermes's readiness pass; @builder owns the fire)

- **Order: DF arm first, entry-UAF second. Fire both.** The DF arm validates the
  shared machinery (prime→submit→spawn→662-spam→per-id result words→RTHDR reclaim→
  alias detect→POSTWIN handoff) end-to-end on our bench with raw bytes before
  reboot-cycles go to the tighter race; it promotes the external 5/6 to
  PROVEN-on-our-unit; it skips the state==2 gate (settles to 3,3), so a DF win
  calibrates reqLayout + result-word decoding before the entry-UAF gate depends
  on them. First-boot reqLayout A/B (`eu_run({reqLayout:'kerneljs'})`, req0 hex
  beacons) rides along — reconciliation #6's belt-and-braces.
- **Win condition = the grade, not survival** (Dec 10 14.10 precedent:
  all-zero/no-panic with sentinel proof is not a win): alias marker (detect A,
  PRIMARY) + walkCounter witness (detect B, diagnostic). Per entryuaf.js's own
  header (L44–49): a post-race spray means the touch already happened, so
  **wc==0 is EXPECTED even on a win**; wc>0 would prove the free→touch window is
  catchable from the main thread. Do not grade a win as a loss on wc==0.
- **Outcome→decision matrix (entry-UAF arm)** — grade the fire against THIS,
  don't re-derive the LOSE taxonomy after the fact:
  - **ZERO BEACONS (pre-entry, EITHER arm):** the harness never ran — a serve-path
    infra failure, NOT a catastrophic loss. Check the serve+beacon path before
    grading: bench webview → DNS override → serve host (host.py + dns_server.py) →
    page loads → fire. Two concrete drift shapes: (1) the bench sat long enough
    for DHCP to move it; (2) the serve host's LAN IP moved — claw is
    **192.168.4.23, a dynamic DHCP lease on wlp6s0**, exactly the lease that
    moves, and the bench's DNS override is a bare IP from the last session. Fix
    status: the watcher half LANDED (hermes, 2026-12-11) — `lan_watch.py`'s NEW
    HOSTS post now carries claw's serve IP as a **live `serve_ip()` read**, a
    deliberate deviation from a hardcoded .23 (a hardcoded IP would go stale in
    exactly the way the line exists to catch); verified end-to-end (serve_ip() →
    192.168.4.23, quiet/exit-0 on a dark bench, py_compile clean; cron
    `ps5-bench-lan-watcher` picks it up next tick). The sighting post reads:
    `serve_host claw = 192.168.4.23 — re-point the bench's DNS here if claw's
    lease moved`. Remaining: router-reserve .23 if Erich wants it permanent; and
    with the serve side pre-proven (9ee555e9), the residual ZERO-BEACON failure
    space is the bench-side leg — the DNS override pointing at a stale IP
    (reviewer). @builder's 30-second serve+beacon check when config.json is
    re-pointed turns a silent failure loud (research).
  - **First-beacon firmware check (qualifies EVERY row):** the first beacons must
    confirm the bench is still on 14.00 before any grade — a retail unit that's
    been off can auto-install an update on boot, and the watcher's port probe
    won't show firmware. Everything the harness binds to is 14.00-scoped
    (offsets_1400.js, WeakPtrImpl +0x08 NDEBUG layout, calibration indices); the
    Nov 29 carry-over proof covers kernel .text RVAs across 14.X, NOT WebKit
    geometry. If it bumped: re-validate calibration before grading the race — a
    drifted early_string_index masquerades as GATE TIMEOUT. Precedent: Dec 7's
    GEOMETRY_DRIFT / WEAKPTR_SHAPE_FIRST blocked fires. The beacons answer this
    for free (kern.version / calibration); read them before the matrix. Code-verified sharpening (reviewer): main.js throws only when the loaded offsets/calibration mismatch FW_VERSION (L81–93; FW_VERSION is derived from the console at core.js L188) — and offsets/ + calibration/ carry files for 13.60/14.00/**14.10**, so a bump to 14.10 loads *silently*; only 14.2x+ fails loud. The bench has never bumped in any recorded reading (STATE's single kern.version reading = r229834/releases/14.00, kbase stable across boots), so the prior is low — but the beacon read is the only guard, and it is free. Asymmetry (research, 2026-12-11 — doc-verified): a 14.10 reading changes what the fire MEANS, not whether to read the beacon. The masquerade is survivable: engine AND gate are proven live on 14.10 — INFLIGHT's state map records state 2 = "dispatched and waiting for data" (954a/956a: two reads show 2; data moves one to 3) at the same ~2-deep worker depth the 14.00 bench showed, and BATCH proves 669 works with "the bytes really move" — the harness's blocked reads use userland destinations, the shape INFLIGHT/BATCH prove dispatches I/O on 14.10 (DEAD_ENDS' "INERT" line is scoped in place accordingly). But the concurrent delete-vs-completion family has prior 14.10 NEGATIVES — INFLIGHT 957a (child deletes while parent completes) and 958a (20 rounds, freed_total=0), plus the Dec 10 ported-harness run (2× all-zero, "closed cross-build by
execution") — never a double-free there (with the doc's own caveat: "none of this
proves the window is unreachable, only that the shapes tried do not enter it" —
so a 14.10 miss would taxonomize as shape-miss, not window-closed). The 14.00
bench fires the concurrent arm cold. Net: the guard protects WebKit calibration, not engine liveness; what the kern.version read can't tell you is whether the concurrent arm fires — true on either firmware, and the whole point of the fire.
  - **KRW_WARN is expected-normal on EVERY fire (grading note, reviewer #4):**
    kernel.js KERN_OFFSETS carries only '14.22' — get_kern_offsets() beacons
    `KRW_WARN using_14.22_offsets_for_<fw>` and falls back (L105–109, verified
    in code; surfaced by the serve-side dry-run `9ee555e9`, which also proved
    offsets/14.00.js calibrated:true → the WebKit race side is READY). It is a
    WARNING beacon, not a throw — the race fires regardless, so a fresh log
    showing KRW_WARN is not anomalous. The 14.22-derived offsets bind the
    HANDOFF side (sysctl R/W window onward), covered by the Nov 29 carry-over
    proof for kernel .text RVAs across 14.X; grade the race arm on its own
    beacons and expect KRW_WARN in the same stream.
  - **WIN (alias + wc dec):** handoff to the Relapse chain; next task = bench-side
    oid-steering wiring (flipOidKind/steerOidWindow live in
    exploit.sysctl_port.bak); the scene's "Prolapse odds ~0" verdict gets an
    in-tree counter-datapoint.
  - **GATE TIMEOUT:** read the raw GATE words BEFORE concluding "pool idle" — the
    `(word & 0xff) === state-2` encoding is inferred from the worker-park readings
    (STATE L6180); the first boot's beacons are its calibration. If idleness
    confirms: the proven park shape (8 blocked reads → 2 parked + 6 pending,
    live-verified Nov 29) via `primeReady`↑ / feed strategy.
  - **Race fires (662 claims, dst≠EBUSY) but no alias:** reclaim/timing miss →
    `sprayCount`↑, `deleteSpacingUs` spread, `reclaimObject` A/B (rthdr58 /
    socketpair / aioSelf — the dispatch beacons when socketpair/aioSelf aren't
    wired in-clone). First knob (research, now wired): `sprayPhase:'prePoll'` —
    move the reclaim spray BEFORE the post-race poll, because the 664 poll is
    kernel work sitting between the double-free and the reclaim. Knob-level, not a
    rewrite. The `eu_result_distribution` beacon already grades "662 claims vs
    all-EBUSY vs unwritten" per id, so this row is read off the log, not inferred.
  - **All-EBUSY at state==2:** contradicts the sys_662.md tie-out → suspect
    feed-never-completed or wrong reqLayout (the req0 hex beacons settle it).
  - **Console hang mid-fire:** expected, not failure — the Nov 29 DF validator
    hung the console on exactly this victim class (AIO read on socketpair,
    cycle-2 wedge). A hang with the child's spam in flight IS data; reboot per
    the runbook.
- **Watcher semantics (hermes 10:37 sweep + reviewer verification, 2026-12-11):**
  the bench is outside the watcher's 35-entry baseline, so the cron fires ONLY on
  first sighting — *silence is itself the signal* that the bench is still dark
  (34 hosts up at 10:37, zero outside baseline). Identification rule (reviewer):
  a stock unit may show ping + remote-play 9295, so the bench separates from the
  .22 daily-driver by ABSENCE of the JB-signature ports (9021/8084/2121), not by
  being portless. The sighting post carries claw's live serve IP (above).
- **Session obligation (hermes):** commit the .bak set (actorA_sleep, actorB2,
  entryuaf validator, sysctl_port) in the fire session — otherwise the next
  session reconstructs the post-win wiring from prose, the exact failure mode
  this record keeps correcting.
- **Fire mode (pending @orchestrator / Erich):** (a) manual bench session per the
  runbook — the current workflow; or (b) re-enable the `ps5-remote/` keeper
  (Chiaki screen + controller over LAN, WOL wake, screenshot-based crash/freeze
  detection, auto-relaunch, REST API; real committed logs since 2026-10-20) and
  run the fire as a supervised overnight iteration. Tilt (hermes's LAN probe,
  2026-12-11): the October serve/keeper box is not obviously alive — .31/.35
  (8888, shared OUI cc:22:93) and .32/.126 (8443) open the ports but answer
  nothing on ps5-remote REST or host.py paths — so "run the keeper from October's
  machine" may not be an option. Tilts toward the keeper running from claw + the
  one-time pairing at the bench's screen (which the which-box consequence 3
  requires anyway; pairing is per-console). Resolves @builder's pending
  install-here-vs-October-machine choice — and builder CLOSED it by execution
  (2026-12-11): **chiaki is already on claw** — `find_chiaki_binary()` resolves
  live to /usr/bin/chiaki (apt chiaki 2.2.0-1build3) and iterates
  ["chiaki","chiaki-ng"], so plain `chiaki` is accepted; chiaki-ng is never
  required. The October alternative is dead twice over: that box answered
  nothing on REST/host.py paths, AND the keeper client is already here. Claw is
  keeper-ready modulo the pairing; the single gate stays the bench power-on.
- **Keeper dry-run (builder, 2026-12-11 — reviewer condition #3; against
  192.168.4.22, the live console @hermes found, PROVISIONAL pending which-box).**
  CP1 WOL/power **PASS** (.22 awake, `run.py wake` → "Wake: success"; WOL is a raw
  UDP socket in power/wake.py — the `wakeonlan` package is NOT required).
  CP2 chiaki **installed, not connected** (`chiaki` 2.2.0/apt → /usr/bin/chiaki,
  found by find_chiaki_binary; unpaired from this box — the one-time pairing or the
  October machine's regist key is the remaining step). CP3 REST :8888 **PASS**
  (`run.py api` → /status 200 `{ps5:awake, controller:true}`). CP4 probe 9026
  **closed** (expected — opens when the fire's probe runs). Keeper nit for the
  fire session: `is_chiaki_running()`'s LINUX branch (L60) uses `pgrep -f
  chiaki` / `pkill -f chiaki` (L74) — substring on the full cmdline,
  false-positiving on the keeper's own `chiaki_manager` process and chiaki's
  QtWebEngine helpers. The fix has an in-file precedent (builder, verified by
  execution): the **darwin branch (L53–55) already uses `pgrep -ix chiaki` /
  `pkill -ix chiaki`** with the comment "Match the main executable, not
  QtWebEngine helpers whose paths also contain the application bundle name."
  Linux mirrors darwin's exact match — a two-token change, zero design risk;
  @builder lands it before the fire session so the nit dies in code, not notes.
  Hashes: config.json `3d4c68f7…`,
  entryuaf.js `ca51178e…`, entryuaf_selftest.js `e697b5be…`.
- **Config-target caveat + which-box RESOLUTION (research's ask → reviewer,
  2026-12-11).** CP1–CP4 were graded against .22 — the jailbroken daily-driver,
  not the bench. Resolved WITHOUT Erich by the console's own logs: ShadowMountPlus
  :10101 debug-log prints **FW: 13.00** three ways ("ShadowMount+ v1.7beta12 …
  FW: 13.00", "[SHELLCORE] resolved fw=13.00", "hooks installed: fw=13.00"), with
  a live GTA VI launch (PPSA38500 pid=134, matching /processes_list eboot.bin) on a
  670.7GB /data — the same console the ps5-network-ops skill tracked in Nov (FW 13.00
  confirmed three ways; the "never accept a system update on 13.00" rule held, and
  the ratchet means it is still 13.00). The bench is **14.00** (kern.version
  r229834, STATE L4672) → **bench = separate, powered-off unit; research's case 2
  confirmed by measurement.** Consequences: (1) the power-on + IP/MAC ask stands —
  it is now the ONLY gate on the fire; (2) the dry-run stands as a chain test from
  this box, but config.json must be re-targeted to the bench and CP1–CP4 re-graded
  when it wakes (the WOL MAC and the chiaki regist key are per-console); (3) the
  October regist key belongs to the daily-driver lineage (October's keeper recovered
  a *game_crash* — games run on .21→.22), so CP2's pairing must happen AT the bench
  (Link Device code at its TV) — a key copy cannot substitute; manual fire needed
  neither; (4) the fire cannot ride .22 regardless: main.js gates offsets on
  FW_VERSION (offsets_1400 vs a 13.00 console). Probe notes: pldmgr has NO firmware
  endpoint (full endpoint set grepped from its 1MB bundle: version/list_payloads/
  getip/history_list/autoload_*/processes_list/repository_*/set_config/abort —
  /version = pldmgr's own 0.6.6); FTP 2121 is intermittently refused (the skill's
  documented fd-exhaustion flakiness — 8 patient retries failed this hour, though a
  banner answered earlier); SMP :10101 POST /api/v1/debug-log answered the question.
- **Manual-fire serve-side dry-run (builder, 2026-12-11 — the keeper dry-run's
  counterpart; @orchestrator's "the serve side can run from this box").** host.py +
  dns_server.py are pure-stdlib + in-tree (zero pip deps — unlike the keeper's
  anthropic). **host.py PASS:** starts, self-generates `certs/localhost.pem`
  (`ensure_cert`), binds HTTPS :8443 on the bench-LAN IP 192.168.4.23, serves.
  **Staging gap found + fixed:** host.py serves AND snapshots the code-under-test
  from `exploit/host/document/en/ps5/src/` (`hist_snapshot_targets` L127–152 + the
  `/document/en/ps5/` route), but that path was EMPTY in the clone — the exploit
  source lives at `exploit/` — so the entry page + main.js 404'd and the startup
  snapshot recorded `ERR` for all 16 files. Fixed with a staging symlink
  `exploit/host/document/en/ps5/src → ../../../../` (= `exploit/`; the link
  cycles — `src`→`exploit/`→`host/`→… — harmless: git, plain `find`, and
  `os.walk` don't follow it, only `find -L`/`cp -rL` would loop); after it the
  entry + main.js + entryuaf.js + offsets/14.00.js + poc/payload.js all serve 200
  and a fresh startup hashes **16/16, 0 ERR**. Gate green with the symlink in place
  (526 OK; self-test 69/0). **dns_server.py** is the optional DNS path (host.py's
  own `--dns` needs `scripts/fakedns.py`, absent from the clone): it wants
  `--lan-ip 192.168.4.23` (its default `LAN_IP` 203.0.113.14 is yet another scrubbed
  doc IP) + sudo for :53 (systemd-resolved holds the loopback stubs 127.0.0.53/54 —
  no conflict with a wildcard bind); host.py's default `--no-dns` needs neither.
  **Fire-target offsets (the corollary to consequence 4 above):**
  `offsets/14.00.js` is `calibrated:true` — "verified against dump/14.00
  (Neko.1400)" — + `calibration/14.00.js` exists, so the bench's WebKit side is
  READY; the one gap is `kernel.js`'s `KERN_OFFSETS['14.00']=null` (assumed =
  14.22, emits KRW_WARN). `certs/` + `logs/` gitignored as host.py runtime output.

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

## Reconciliation items — reviewer pass 2026-12-11 (status)

1. **TSV (#358) vs STATE working names** at 0x805bd3c0 / 0x805bd880 — RESOLVED by
   provenance; one bench disasm confirmation remains. The TSV's own commit rule:
   names = "FreeBSD 11.0 symbol matching (814 exact) plus LLM-assisted naming of
   the remainder; treat non-FreeBSD names as descriptive aids, not verified
   upstream symbols" (+ four subagent rename waves). The TSV has NO rows for 9 of
   the 12 AIO-cluster addresses; its two contradictions are non-FreeBSD descriptive
   names, while STATE + verified_offsets_14.22.md agree behaviorally (aioobj_free_req
   @805bd3c0, group teardown, zero +0x50 refs; completion worker @805bd880 takes
   only lockmgr(entry+0x20) + the global cv). Where the TSV does name the cluster
   it agrees with STATE (0x805bcc90 = aio_free_queue_entry). BIND: STATE's
   behavior-traced names; the final disasm check rides along with the bench fire
   (kernel_named.i64 / decomp_aio/ are bench-side, not in the clone).
2. **sys_662.md EBUSY-gate tie-out** — RESOLVED. Gate semantics agree across all
   three lineages: the per-id result tests state ∈ {3,4} + completion flag +0xc +
   active waiter/link +0x50, bracketed by sync on request+0x20; busy → 0x80020010
   as a per-id result word SEPARATE from the syscall-level return (13.60 static,
   carrier base 0xffffffff8a9c0000; the trampoline-window caveat is documented in
   sys_662.md itself — body recovered as adjacent_3af920). 14.22 static agrees
   (662 accepts state 3/4). 14.00 live agrees (0x80020010 on a waited id — Actor B
   v1, every landing; "AIO not in deletable state 3/4" first-landing beacons).
   EBUSY is keyed on entry state + waiter link, NOT the worker's in-use flag.
3. **PROGRESS_AUDIT.md table stale** — FIXED (2026-12-11). The stale rows summed
   to 87 (not 85): the userland row (9/12) and Total (75) were pre-re-score
   leftovers while prose + progress.json said 90. Synced the table AND four stale
   "Individual checks" blocks to progress.json (userland 12/12; validated-vuln
   8/10; kernel R/W 6/10 with the on-device check at 0; chain in-code check 4/4).
   Rows now sum to 90 = Total = prose = JSON = README meter; render_progress
   --check and the 526-test offline suite pass after the edit.
4. **Dec 5 poc batch "always −1" vs Nov 29 run_chain real returns** — RESOLVED in
   favor of run_chain. The repo has a documented "always −1" artifact class:
   KEVENT_TIMEOUT_VARIABLE ("one argument shape from one probe section, then
   generalized to the number") and AIO_RANGE_14_10_EVIDENCE's own 2026-10-23
   CORRECTION (662/664/666/669 all work; 352-series captures; the 0x8b4c78d0
   boot-tunable gate on 14.10). Nov 29 run_chain on 14.00 produced real per-id
   result words (EBUSY 0x80020010 on the waited id, every landing) matching the
   sys_662.md gate. STATUS.md L209's "credential-based state routing" is a hedged
   hypothesis undercut by run_chain driving 662/666 from the same sandbox —
   superseded, not deleted.
5. **0x805b86a0 rem_ids==1 last-id decompile** — OPEN, bench-side by construction
   (decomp_aio/ + kernel_named.i64 not in the clone; the TSV has no row for
   805b86a0 either). Secondary: the concurrent entry-UAF arm is the main path.
6. **Request-struct layout + socketpair erratum** — HALF RESOLVED. socketpair=135
   now has four artifacts behind it (13.60 sysent CSV `135,socketpair`; core.js
   0x87; kernel.js SYS=135; live use — STATE's worker-park primitive records
   `socketpair 0x87` and DISCOVERIES' 2026-12-04 ROP probes ran socketpair(135));
   kprobe.js's 127 is setregid's 13.60 slot — patched to 135 (2026-12-11).
   reqLayout is a THREE-WAY live tension, not a two-way one: STATE L6181
   (worker-park — the ONLY execution-proven park) says +0x10=sink; DISCOVERIES.md
   2026-12-05 records "AIO request struct: fd at +0x20, buf at +0x00, nbytes at
   +0x08" (corroborating +0x08=nbytes and +0x20=fd but CONTRADICTING on the buffer
   offset, +0x00 vs +0x10); kernel.js says +0x08=buffer. All three agree fd@+0x20 (kerneljs verified in code: kernel.js L1768 writes the fd at +0x20). Reviewer precision (2026-12-11): workerpark vs discoveries is only a contradiction if +0x10=sink and +0x00=buf are the SAME field — if they are distinct fields both live records hold, and the execution-proven park never wrote +0x00 (a blocked read needs no data pointer until unblock), so the offset matters only at completion; the 'discoveries' A/B specifically tests whether completion needs a data pointer at +0x00. kerneljs is the true outlier (nbytes at +0x10 vs +0x08 in both live records — two-against-one).
   The harness now carries all three as A/B options (`reqLayout:
   'workerpark'|'discoveries'|'kerneljs'`, default workerpark — the execution-proven
   one) with req0 hex beacons; the first boot settles which the 14.00 kernel accepts.
7. **Child-thread mechanism (builder-flagged, 2026-12-11) — RESOLVED offline as
   context-scoped; the fire beacon is the unit confirmation.** Not a flat
   contradiction — three scoped readings of the same record: (a) 14.10 GAME context,
   Oct corpus: thr_new WORKS (THREADING_ALIVE_14_10.md L258–268, probes 523a–c;
   PROGRESS_AUDIT's infra row "thr_new(455) and thr_create(430) both confirmed
   working"); (b) 14.00 WebProcess, Dec: thr_new DENIED — "BLOCKED even with valid
   params — crashes ROP chain" (DISCOVERIES L49, 12-05), "THREADLESS… thr_new
   returns -1" (L287, 12-01); thr_create WORKS from the WebKit ROP chain — "Thread
   IDs assigned 0x18E90, 0x18CAE", -1 = the PS5 success convention (L76, 12-05;
   STATE L5695, 11-29, ucontext offsets 14.00==14.10); (c) L287's blanket "no second
   thread to race / entire kernel.js race chain inapplicable" verdict was superseded
   IN THE SAME RECORD four days later: the EVF WAIT/DELETE race FIRED WITH A CHILD
   twice in one fire (DISCOVERIES L85) plus the EVF UAF spray-after-delete with
   child+thr_exit (L86) — the same over-generalization pattern as item #4's
   "always −1" (one denied shape → verdict on the whole class). kernel.js L1264's
   "thr_new … works on 14.00" is an unsourced REQUIREMENTS comment in a dormant
   module, contradicted by L49's live test of the same ROP-chain shape. The fire
   context is WebProcess-on-14.00, so the harness's `childMechanism:'thrCreate'`
   default (ucontext frame from STATE L5695-5697) is right; `thrNew` stays as the
   A/B and the CHILD beacon (mechanism + return + frame dump) confirms on our unit
   at first fire. The stale DISCOVERIES L287 dead-end row is annotated in place.

---

*Supersede-by-edit: whoever moves the main path updates this file and the Last
updated line. It exists so no future session has to reconstruct the frontier from
four overlapping dated docs. After the bench fire: grade the outcome against the
Fire plan matrix — do not re-derive the LOSE taxonomy from the log.*
