# Release history

Every Colonization+ release, newest first: when it was made, whether a patcher was published, and the work items it brought (from the project's Completed Work log; the ids in brackets are the project's work-item ids). [CHANGELOG.md](CHANGELOG.md) has the notes of the published patchers.

- **Published**: a patcher you can download from the GitHub release named in the entry.
- **Not published**: an internal test build; no download.
- Release numbers that do not appear (rel5, rel11, rel12, rel14, rel16) were never made: their work went into the next release. rel16 and rel17 were released together as rel17c; rel24c and rel25c are the rebuilt rel24 and rel25.
- Work done before rel1 (2026-10-22 to 2026-10-26) is listed at the end.
- Each item is listed under the release its Completed Work entry names. A few items changed only the project's tests or documents outside a release and are not listed.

216 releases from rel1 to snapshot-0.228, 94 of them published.

## snapshot-0.228 (2027-01-02)

Published: [snapshot-0.228 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.228).

2 items:

- Fixed: A Head Teacher in a college or university no longer crashes the game: the trade list is paged (CPM1021) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1021)
- Visited native villages show a marker on the map (CPM156) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm156)

## snapshot-0.227 (2027-01-02)

Published: [snapshot-0.227 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.227).

1 item:

- Fixed: The Linux patcher passes the publisher's privacy check (uncompressed, trimmed, checked at build time) (CPM1196) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1196)

## snapshot-0.226 (2027-01-02)

Published: [snapshot-0.226 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.226).

2 items:

- Fixed: Profession menu: a tab with no job to offer is not shown (CPM1162) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1162)
- Triangular Trade, Europe: covered goods table, halved sale price, stock per power kept and saved (CPM334) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm334)

## snapshot-0.225 (2027-01-02)

Not published (internal test build).

4 items:

- Fixed: patches/modchk records are written in one step (CPM954) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm954)
- Fixed: Test harness: bgdrive takes the game's SDL window, not the input indicator's, on a job's own desktop (CPM1201)
- rel225: release (its gate failed; fixed in place by flow rule releasefix) (CPM1204)
- Flaky test: f10b_soak calls a game behind a battle message stopped, costs a 17 min retry (CPM1206)

## snapshot-0.224 (2027-01-01)

Published: [snapshot-0.224 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.224).

1 item:

- Fixed: the nine callers of the map redraw routed through one patched stub (CPM943) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm943)

## snapshot-0.223 (2027-01-01)

Not published (internal test build).

1 item:

- Fixed: check_space: a branch just reset onto the release branch lends it its reserved space (CPM1194)

## snapshot-0.222 (2027-01-01)

Published: [snapshot-0.222 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.222).

1 item:

- Fixed: closing a Colonizopedia page or an adviser report no longer crashes (invalid opcode) (CPM1168) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1168)

## snapshot-0.221 (2027-01-01)

Published: [snapshot-0.221 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.221).

1 item:

- Fixed: check_space: a branch just reset onto the release branch lends it its reserved space (CPM1194)

## snapshot-0.220 (2027-01-01)

Published: [snapshot-0.220 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.220).

2 items:

- Every nation gets both a unique land unit and a unique sea unit (CPM322) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm322)
- Fixed: langpack_docs and cpm516 fail on master since snapshot-0.219: a stale language table and a test that names no parts (CPM1184)

## snapshot-0.219 (2026-12-31)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Food split: Grain and Fish as separate goods, both feed colonists (Grain first, then Fish) (CPM494) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm494)

## snapshot-0.218 (2026-12-31)

Not published (internal test build).

2 items:

- Customized games: native village count option (Few, Moderate, Many) (CPM307) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm307)
- Fixed: cpm307b small, normal, large fail on every gate since rel216: its base build now has the village popup (CPM1173)

## snapshot-0.217 (2026-12-31)

Published: [snapshot-0.217 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.217).

1 item:

- Fixed: Army Report: the bottom border table runs off the screen (CPM391) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm391)

## snapshot-0.216 (2026-12-31)

Published: [snapshot-0.216 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.216).

2 items:

- Customized games: native village count option (Few, Moderate, Many) (CPM307) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm307)
- Fixed: Red regression: f84 fails on master 6412c1803e (CPM1160)

## snapshot-0.215 (2026-12-31)

Not published (internal test build).

1 item:

- Translated mod text for French, German and Spanish (CPM586) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm586)

## snapshot-0.214 (2026-12-31)

Published: [snapshot-0.214 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.214).

1 item:

- Computer route cost for restricted water and documents (CPM572) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm572)

## snapshot-0.213 (2026-12-31)

Published: [snapshot-0.213 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.213).

1 item:

- Jesuits for Catholic nations only, Preachers for Protestant nations (CPM319) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm319)

## snapshot-0.212 (2026-12-31)

Not published (internal test build).

2 items:

- Fixed: Nightly red: cpm626saves' kept table does not follow f10b's split into two cases (CPM1154)
- Fixed: The test runner counts a passing line that holds the word Error as a failure (CPM1082) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1082)

## snapshot-0.211 (2026-12-31)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Fixed: Jukebox: Natural variation makes no audible difference (CPM404) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm404)

## snapshot-0.210 (2026-12-31)

Published: [snapshot-0.210 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.210).

1 item:

- Go To route preview appears at once (CPM389) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm389)

## snapshot-0.209 (2026-12-30)

Not published (internal test build).

1 item:

- Speed up the three slowest suites: cpm386 (about 13 min), f10b (about 8 min), f52soak (about 4.5 min), keeping every check (CPM1028) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1028)

## snapshot-0.208 (2026-12-30)

Not published (internal test build).

1 item:

- Game test run_parallel_retry_test reads the shared master ref twice in one check: a release beside the nightly suite could turn it red (HUB1496) (CPM986) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm986)

## snapshot-0.207 (2026-12-30)

Published: [snapshot-0.207 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.207).

1 item:

- Per-language title check job and docs (CPM969) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm969)

## snapshot-0.206 (2026-12-30)

Published: [snapshot-0.206 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.206).

1 item:

- Fixed: Founding Fathers: an election's last step can be skipped, leaving the count at 1 and the next father set, so no choice is offered (CPM1114) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1114)

## snapshot-0.205 (2026-12-30)

Not published (internal test build).

2 items:

- Fixed: Red on the rel202 snapshot: n8start fails; the next release (rel203) fixes it (rule 79) (CPM1123)
- Fixed: Tester: cannot choose the 2nd or 3rd Founding Father after the first (patched install; the user's preview test works) (CPM1088) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm1088)

## snapshot-0.204 (2026-12-29)

Not published (internal test build).

1 item:

- Translate DEBUG and COLONY, test cases and document (CPM965) [Completed Work](https://matthewh86.github.io/Colonization-Plus/completed-work.html#cpm965)

## snapshot-0.203 (2026-12-29)

Withdrawn: removed from GitHub, its game files were the same as the release before it.

1 item:

- Public main page: the headline pills become Home Port Seasons, 8 powers, Unique Units, Multiple Wars of Independence, Disloyal Colonists, Expanded Continental Congress and Seats (CPM1093)

## snapshot-0.202 (2026-12-29)

Withdrawn: removed from GitHub, a test failed on it.

2 items:

- Fixed: Later patchers still flagged by Microsoft Defender (rel192 Wacatac.C!ml) after rel171 was cleared: ship the clean scan-trial form (CPM1030) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1030)
- Review advice for CPM628: 5 point(s) (CPM671) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm671)

## snapshot-0.201 (2026-12-29)

Not published (internal test build).

1 item:

- Fixed: Red regression: t18start fails on master e58f284cfa (CPM1077)

## snapshot-0.200 (2026-12-29)

Published: [snapshot-0.200 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.200).

1 item:

- Huntsman: saves, prepared maps and documents (CPM983) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm983)

## snapshot-0.199 (2026-12-29)

Published: [snapshot-0.199 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.199).

1 item:

- Linux patcher installs ColDump and launcher starts it (CPM1020) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1020)

## snapshot-0.198 (2026-12-29)

Published: [snapshot-0.198 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.198).

1 item:

- Linux ColDump watcher and report writer (CPM1012) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1012)

## snapshot-0.197 (2026-12-29)

Not published (internal test build).

1 item:

- Fixed: Integrate tool: records of contained branches are marked merged before the holder's (CPM1047)

## snapshot-0.196 (2026-12-29)

Published: [snapshot-0.196 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.196).

3 items:

- Fixed: CPM571 follow-up A: grounding damages the ship (CPM643) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm643)
- Fixed: CPM571 follow-up B: viewer colony counts as adjacent (CPM928) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm928)
- Fixed: CPM571 follow-up C: damaged-ship case, text suite and record (CPM929) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm929)

## snapshot-0.195 (2026-12-28)

Not published (internal test build).

2 items:

- Fixed: Replay progress watch replaces the wall limit (CPM978) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm978)
- Baseline recorder and store for the original game's results, keyed by scenario, script and game build hashes (CPM1025) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1025)

## snapshot-0.194 (2026-12-28)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- In-game screenshots of the German, French and Spanish editions beside English (the user asked) (CPM1032) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1032)

## snapshot-0.193 (2026-12-28)

Published: [snapshot-0.193 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.193).

2 items:

- Fixed: Measure replay slowdown beside a gate (CPM976) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm976)
- make_release.py leaves nothing half-made in a finished package and does not build one again (CPM994) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm994)

## snapshot-0.192 (2026-12-28)

Published: [snapshot-0.192 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.192).

2 items:

- A card's gate starts no further in-game suite once a gameless suite is red for good (CPM1002) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm1002)
- Message Options row for the Colony Adviser's loyalty box (CPM164): Pop-up / Summary / Off, Pop-up by default (CPM235) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm235)

## snapshot-0.191 (2026-12-28)

Not published (internal test build).

2 items:

- Two test flakes: cpm312 when no raid burns the hall, and the lost arrow key in the f78 tab helper (CPM931)
- Fixed: Red regression: cpm454guard fails on master efc0a444c0 (CPM1006)

## snapshot-0.190 (2026-12-27)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Game Options: Colonist disloyalty, Mail network and separate Wars of Independence as switchable options (CPM614) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm614)

## snapshot-0.189 (2026-12-27)

Not published (internal test build).

1 item:

- Write the missing change-log entries of eleven merged cards (CPM999)

## snapshot-0.188 (2026-12-27)

Published: [snapshot-0.188 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.188).

1 item:

- Suites f6b34, r10 and ffc no longer go red by the game's random numbers (CPM985) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm985)

## snapshot-0.187 (2026-12-27)

Published: [snapshot-0.187 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.187).

3 items:

- Speed up the whole test suite: bring the slow older tests to the pace of the newer ones (CPM516)
- Native Tribes: the eight signed leader portraits in the game (four moods, greeting screens and the Colonizopedia page) (CPM347)
- The change log names CPM414 and CPM312, two game changes released without a player entry (CPM981)

## snapshot-0.186 (2026-12-27)

Published: [snapshot-0.186 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.186).

1 item:

- Glacial ice sheet apart from habitable coastal Arctic (CPM437)

## snapshot-0.185 (2026-12-27)

Not published (internal test build).

2 items:

- Waiting game workers start a PowerShell every 2 s each: list DOSBox windows with a direct Windows call (CPM926)
- The gate checks for new fixed waits in its preflight, in seconds, not after an hour of games (CPM984)

## snapshot-0.184 (2026-12-27)

Not published (internal test build).

6 items:

- Two more test helper files select the small harness set on a branch gate, not every in-game suite (CPM924)
- Fixed: A game suite that makes no progress is stopped alone and run again, so one hung test cannot hold a gate for ever (CPM934)
- Fixed: A game window that stops answering cannot freeze its suite: bgdrive's window calls never wait on DOSBox (CPM937)
- Fixed: cpm306 in-game test fails on low-land Small random maps: its upper bound of 0.9 x candidate cells is exceeded on master about once in seven Small maps (CPM923)
- Fixed: integrate.py also keeps both sides of docs/DONE_WORK.md entries (two of three back-outs of rel181 named it) (CPM915) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm915)
- Fixed: Edit Terrain cheat changes the transposed square (x and y swapped) (CPM508)

## snapshot-0.183 (2026-12-26)

Not published (internal test build).

3 items:

- Fixed: Site page built from the artifact template (game repository) (CPM654) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm654)
- Every test step waits on a state change, never a fixed time: ratchet on time.sleep and steady waits, then convert all suites (CPM659)
- Read state from game memory instead of saving the game: e1, f10c, f56, f10b, f10, cpm314, q8, f6b2 and the save reads left after the folding cards (CPM626)

## snapshot-0.182 (2026-12-26)

Published: [snapshot-0.182 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.182).

8 items:

- integrate.py keeps both sides of docs/CHANGES.md entries, as it does for MODLOG, TRIAGE and SCENARIOS (CPM646) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm646)
- Fixed: integrate.py marks the ledger records of every contained branch, and stops on a base that fails its own space check (CPM673) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm673)
- Fixed: The patcher does not work on Linux (CPM649)
- Upper memory 2 of 3: cut postrep, postc, jukebox and postal to the size limit (CPM440) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm440)
- Fixed: Red on master in rel180's full suite: cpm586, cpm645emu, msgkeys (Explore texts in DE/FR/ES, two test faults) (CPM917)
- Fixed: cpm311 is red on snapshot-0.180: the map panel over an empty square differs from the original's (CPM921)
- Selecting another nation's tile shows a breakdown of the units there (CPM311)
- rel182: release (its gate failed; fixed in place by flow rule releasefix) (CPM946)

## snapshot-0.181 (2026-12-26)

Not published (internal test build).

4 items:

- Replace fixed sleeps and steady waits with waits on game memory in the slowest-waiting suites: f8a, memory, b74, cpm197, cpm278, cpm139, f75, f76, b82, cpm187 (CPM628) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm628)
- Fixed: Game Options: hide the Triangular Trade entry behind a feature flag until the variant is built (CPM650) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm650)
- Town Hall line: only Continental Assembly and Capitol widen the work area (CPM312)
- rel181: release (its gate failed; fixed in place by flow rule releasefix) (CPM916)

## snapshot-0.180 (2026-12-25)

Withdrawn: removed from GitHub, a test failed on it.

6 items:

- Speed up the suites with eight or more game starts by folding their cases into one session: f45, f19b, cpm91, f72, f23, cpm309, f19, f53c (CPM624) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm624)
- Fixed: Red regression: cpm114emu fails on master 0e2b01079b (CPM663)
- Fixed: Red regression: cpm601emu fails on master 0e2b01079b (CPM664)
- Fixed: Tester COLDUMP1 (rel171): game stopped in the other nations' turn of spring 1499 (CPM645) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm645)
- West African ports and the short Europe to Africa sea passage (CPM335)
- Huntsman profession; Farmers lose the bonus on game (CPM180)

## snapshot-0.179 (2026-12-25)

Published: [snapshot-0.179 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.179).

2 items:

- Upper memory 1 of 3: measure, set the size limit, cut f89 and n8s4 (CPM348) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm348)
- rel179: release (its gate failed; fixed in place by flow rule releasefix) (CPM678)

## snapshot-0.177 (2026-12-25)

Published: [snapshot-0.177 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.177).

2 items:

- An Explore order for Scouts (CPM168) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm168)
- rel177: release (its gate failed; fixed in place by flow rule releasefix) (CPM668)

## snapshot-0.176 (2026-12-25)

Withdrawn: removed from GitHub, a test failed on it.

2 items:

- Regeneration: the unit-variant code layout in seconds, not 8 minutes (CPM655)
- Speed up the suites with five to seven game starts by folding sessions: f10f, b5follow, f11, m3, cpm306, t21b, f84, f101, f76, cpm187, f44, f106, t44, f88 (CPM625)

## snapshot-0.175 (2026-12-25)

Published: [snapshot-0.175 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.175).

3 items:

- Fixed: Colony screen: NEXT and PREV buttons flash their text when clicked (CPM420)
- Fixed: Main menu: Start Game frame clashes with the logo and its buttons cover the Start a Game title (CPM426) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm426)
- Apply the approved building costs to the game (CPM387) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm387)

## snapshot-0.174 (2026-12-24)

Published: [snapshot-0.174 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.174).

3 items:

- Fixed: Released patcher flagged by 11/70 antivirus engines incl. Microsoft Defender (rel171) (CPM638) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm638)
- Patcher also supplies the DOSBox .bat launchers and configs (0.74, Staging, X) (CPM637)
- Redesign the foreign affairs report: fewer pages, more per page (CPM158)

## snapshot-0.173 (2026-12-24)

Withdrawn: removed from GitHub, a test failed on it.

3 items:

- Fixed: crash_cause.py reads a B87 why 3 / 4 record (VM manager error, demo flag) as an invalid opcode (CPM610)
- Fixed: Card gate refuses a changelog fragment naming a TRIAGE section that does not exist (CPM540)
- Game setup toggle for the triangular trade variant (CPM333) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm333)

## snapshot-0.172 (2026-12-24)

Not published (internal test build).

1 item:

- Fixed: Crash on the OpenCol 'America' map (55 x 125): no guard against custom maps the game can't hold (CPM606)

## snapshot-0.171 (2026-12-24)

Published: [snapshot-0.171 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.171).

2 items:

- Fixed: CPM602 part 2: fix, emulated test and records (CPM608) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm608)
- Gate map: save-format changes run the chunk-order tests (t21emu, t21bemu, b37emu, cpm63) (CPM620)

## snapshot-0.170 (2026-12-24)

Not published (internal test build).

2 items:

- Card gates: auto-rebase on stale base and retry layout preflight once (CPM564)
- First publish of Showcase and Completed Work to GitHub Pages (CPM461)

## snapshot-0.169 (2026-12-24)

Withdrawn: removed from GitHub, a test failed on it.

2 items:

- Speed up the 13 slow emulated suites (cpm284emu 511 s, cpm443emu, cpm522emu, f10bemu, cpm388emu, r6emu and others over a minute) (CPM629) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm629)
- Speed up t18emu and cpm251emu: the release patcher build's candidate scoring in tools/make_release.py (found by CPM629) (CPM633) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm633)

## snapshot-0.168 (2026-12-24)

Not published (internal test build).

2 items:

- Test driver helper: wait_ram(g, pred, what) in tests/runner.py, the fast suites' wait on game memory, for every suite (CPM622)
- Speed up cpm199 (about 1,480 s): a built save instead of three new games and 58 cheat-menu unit creations, waits on game memory instead of steady (CPM623)

## snapshot-0.167 (2026-12-24)

Published: [snapshot-0.167 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.167).

5 items:

- Fixed: Invalid opcode crash at DEA3:0000 again on rel160 (testers' COLDUMP3 and COLDUMP4) (CPM601)
- Fixed: CPM602 part 1: reproduce test and classification (CPM602)
- Jukebox: click the progress groove to jump to that point of the song (CPM411)
- Fixed: Labor adviser: Prev and Next buttons in the same place on every page (CPM297) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm297)
- rel167: release (CPM601 crash fix; gate failed on cpm601replay, release fix in place) (CPM631)

## snapshot-0.166 (2026-12-23)

Published: [snapshot-0.166 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.166).

6 items:

- Fixed: Make buttons and frame smaller on main menu (CPM148)
- rel166 colplus release (CPM148): release gate failed, fix stream (CPM619)
- Fixed: Red on the rel165 snapshot: b37emu fails; the next release (rel166) fixes it (rule 79) (CPM615)
- Fixed: Red on the rel165 snapshot: cpm63 fails; the next release (rel166) fixes it (rule 79) (CPM616)
- Fixed: Red on the rel165 snapshot: t21bemu fails; the next release (rel166) fixes it (rule 79) (CPM617)
- Fixed: Red on the rel165 snapshot: t21emu fails; the next release (rel166) fixes it (rule 79) (CPM618)

## snapshot-0.165 (2026-12-23)

Withdrawn: removed from GitHub, a test failed on it.

5 items:

- Save and Load screens redesigned: Auto and Manual saves clearly apart (CPM398)
- Translated mod text for French, German and Spanish (CPM586)
- Grounding roll, advisor warning and shallow ship defence (CPM571) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm571)
- Mini jukebox: frame a few pixels taller so the song name and Full Jukebox button sit inside it (CPM412) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm412)
- Colonization+ Mod rel165 (CPM611)

## snapshot-0.164 (2026-12-22)

Published: [snapshot-0.164 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.164).

2 items:

- Edition detection and per-edition offsets (CPM555)
- Patcher applies mod patches to each edition (CPM585)

## snapshot-0.163 (2026-12-22)

Published: [snapshot-0.163 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.163).

1 item:

- Fixed: rel159 merged 20:59Z but no patcher built and not published on GitHub (CPM597)

## snapshot-0.162 (2026-12-22)

Published: [snapshot-0.162 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.162).

2 items:

- Building cost table, apply step and proposed new costs, with the editable page (CPM323) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm323)
- Shallow Draft attribute and restricted water squares (CPM434) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm434)

## snapshot-0.160 (2026-12-22)

Published: [snapshot-0.160 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.160).

1 item:

- A stream that breaks a test fixes it before any snapshot is produced (CPM544) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm544)

## snapshot-0.159 (2026-12-21)

Published: [snapshot-0.159 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.159).

1 item:

- Gate runs the tests that failed last time and the master_red tests first, and stops at the first one that still fails (CPM562) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm562)

## snapshot-0.158 (2026-12-21)

Published: [snapshot-0.158 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.158).

2 items:

- Fixed: integrate.py copy_work refills empty work-data folders in the integ worktree (CPM588) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm588)
- Fixed: Fix f62 and q5 tests red on master (blocks rel148 release, rule 79) (CPM546) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm546)

## snapshot-0.157 (2026-12-21)

Published: [snapshot-0.157 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.157).

1 item:

- Fixed: Every build, regen and in-game test fails on the desktop: the original game's install folder was renamed to per-language folders (EN, DE, ES, FR) and the game repo names the old folder in 137 places (CPM556) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm556)

## snapshot-0.156 (2026-12-21)

Not published (internal test build).

4 items:

- Fragments: an unknown TRIAGE section fails the card's precheck, never the release integrate (CPM574)
- Fixed: Release promote step skipped when only art/text changed (rel156 master step refused COLPMENU.PIK) (CPM591) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm591)
- Fixed: Red on the rel155 snapshot: cpm410 fails; the next release (rel156) fixes it (rule 79) (CPM592)
- Fixed: Jukebox: Washington Artillery March (2) is a duplicate of the first (CPM410) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm410)

## snapshot-0.155 (2026-12-20)

Withdrawn: removed from GitHub, a test failed on it.

2 items:

- Jukebox: a close button in the top right corner (CPM406) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm406)
- Remove the Master Craftsman profession and convert old saves (CPM386) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm386)

## snapshot-0.154 (2026-12-20)

Not published (internal test build).

1 item:

- Spike: what makes the fastest interaction-heavy tests fast, and which slow tests can use it (CPM559)

## snapshot-0.153 (2026-12-20)

Published: [snapshot-0.153 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.153).

3 items:

- CPM492 bench: the flood repeat count keys on stack bytes only (wrong rep / prv numbers) (CPM527)
- Trade screen themed like the game instead of a plain grey screen (CPM414) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm414)
- Spike: what differs in the French, German and Spanish editions of Colonization from GOG and Steam (files, text resources, EXE, save format) and what the patcher must handle (CPM554)

## snapshot-0.152 (2026-12-20)

Not published (internal test build).

9 items:

- Path preview: stop the replay when the pointer moves (CPM523)
- Package version line shows the public name snapshot-0.NN (tools/make_release.py) (CPM530)
- Gate runs the tests that failed last time and the master_red tests first, and stops at the first one that still fails (CPM562) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm562)
- Fixed: Player patcher and crash watch: find a GOG install split into per-language folders (EN, DE, ES, FR) (CPM557)
- Fixed: Fix t41 (reader: build found by the SHA256, the save's year, no crash): red on master since the 16 December suite (CPM552)
- Jukebox: the intro and closing tracks are still in the [Unused] album (CPM450)
- Production report: a click goes to the next page instead of closing (CPM397)
- Fixed: Fix cpm13emu and cpm408emu memory-size reds that fail the rel152 gate (CPM576) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm576)
- Fixed: Red on master: cpm562emu fails 2 release gates in a row; rel152 fixes it before its next gate (rule 79) (CPM575) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm575)

## snapshot-0.151 (2026-12-19)

Withdrawn: removed from GitHub, a test failed on it.

8 items:

- Tests: bgdrive click and drag send timed single events with exact aim (CPM487)
- Jukebox: make 'Game picks' and 'Event Music' clear apart (names and help line) (CPM408) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm408)
- G-tx: terrain-extension code in SEENX bits 4-7 (groundwork for CPM434, CPM436, CPM432) (CPM479) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm479)
- Remove the Terrain Information report; right-click a terrain square in View Mode shows it (CPM395)
- Memory suite: CPM11 popup save-under check failed once, passed on retry (gate of CPM296) (CPM535)
- Fixed: Fix cpm93, new red in all three rel151 gates (jukebox cards CPM402 and CPM405 suspected) (CPM553)
- Fixed: Every build, regen and in-game test fails on the desktop: the original game's install folder was renamed to per-language folders (EN, DE, ES, FR) and the game repo names the old folder in 137 places (CPM556) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm556)
- Fixed: In-game drag suites f97, cpm299 and cpm301 fail on the desktop: the route module's data is gone when the test reads it during a held drag (also on the rel150 EXE) (CPM558) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm558)

## snapshot-0.150 (2026-12-17)

Withdrawn: removed from GitHub, a test failed on it.

3 items:

- Army Report part 2: armies by territory, per unit with orders, click to focus (CPM269)
- Route previews: the path search is slow on long routes (about 1.6 s for a 61-square sea route) (CPM443)
- Game side of the no-snapshot-on-a-broken-test rule: the release gate runs the known failing tests; promote refuses tests red on master (CPM545)

## snapshot-0.149 (2026-12-17)

Withdrawn: removed from GitHub, a test failed on it.

4 items:

- A small colonist picture beside the skill a village teaches (CPM157)
- Pathfinder: restore close_move's target cache safely (B15 done right) (CPM522) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm522)
- Jukebox: the scroll wheel scrolls the album and song lists (CPM405) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm405)
- Fixed: Village trade wants aren't updated after trading (CPM511) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm511)

## snapshot-0.148 (2026-12-15)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Replacement ships (CPM510 follow-up): sinking-only trigger, no disbanding of the loaned Frigate, harbour lock for a recalled Frigate (CPM529) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm529)

## snapshot-0.147 (2026-12-15)

Withdrawn: removed from GitHub, a test failed on it.

4 items:

- Fixed: War session: the stack keeps only 726 bytes unused above its limit (the memory rule wants 1,024) (CPM496) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm496)
- Default scaler advinterp3x in every DOSBox configuration (CPM509) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm509)
- Fixed: cpm430emu writes village records that the test harness overwrites before the game runs, so the reported square is never tested (CPM506) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm506)
- t22emu fails on master: the big save-block checks 2-4 (BIGBLOK! test value not loaded, re-save changes the known chunks) (CPM534) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm534)

## snapshot-0.146 (2026-12-15)

Published: [snapshot-0.146 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/snapshot-0.146).

1 item:

- Captured units keep their origin nation and are loyal at once if recaptured (CPM309) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm309)

## snapshot-0.145 (2026-12-15)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Last ship sunk: the King sends a Caravel and a loaned Frigate for a 10% tax rise (CPM510) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm510)

## snapshot-0.144 (2026-12-14)

Withdrawn: removed from GitHub, a test failed on it.

2 items:

- Production panel: shortfall marks for the mod's manufactured goods (input missing) (CPM505) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm505)
- Jukebox: a song never comes back within 4 songs (shuffle and normal play) (CPM402) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm402)

## snapshot-0.143 (2026-12-14)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Emulated save / load (q9_emu_test, savload) reads N8's chunk 27 pieces from the wrong segment: Q9 slots 84-127 and VALARM (CPM484) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm484)

## snapshot-0.142 (2026-12-14)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Fixed: Labor adviser: no plural s on unit types under 'Outside colonies:' (CPM296) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm296)

## snapshot-0.141 (2026-12-14)

Withdrawn: removed from GitHub, a test failed on it.

1 item:

- Random maps: sea lanes reach closer to the west coast instead of a thin strip (CPM489) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm489)

## snapshot-0.140 (2026-12-14)

Withdrawn: removed from GitHub, a test failed on it.

8 items:

- Fixed: Jukebox: switching Event Music off stops all music (CPM401) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm401)
- Fixed: t41emu fails on master: the dump reader no longer names the error hook address as the T41 block (CPM504) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm504)
- Staging tests that click (cpm139_staging, cpm88, player_conf) may miss at a display scale other than 100 %: check and drive them by keyboard or map clicks right (CPM469) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm469)
- Change coldump icon to the Customize game compass (CPM513) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm513)
- Rename 'European Status' to 'Europe (Port)' (CPM417) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm417)
- Fixed: Colony screen: the Foreman can only be pressed on the left 2 px of the figure (CPM378) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm378)
- Returning computer power may land on a Mountains site: its colony stands only three turns later (CPM498) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm498)
- Flaky f10: Small map generated too few villages once (418 land, 28 villages) in the rel87 gate (CPM249) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm249)

## snapshot-0.139 (2026-12-13)

Withdrawn: removed from GitHub, a test failed on it.

2 items:

- cpm388emu survey moves villages in a stale copy of the village array (54ECh), so it redraws one village only (CPM480) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm480)
- Fixed: Crash at DEA3:0000: find the crashed build and the cause, replay the session (CPM499) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm499)

## rel138 (2026-12-13)

Published: [rel138 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel138).

2 items:

- Edit buildings cheat when a colony is highlighted (CPM483) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm483)
- Fixed: Main menu: the Hall of Fame medal is off-centre from the rest of the logo (CPM427) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm427)

## rel137 (2026-12-12)

Published: [rel137 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel137).

1 item:

- Pathfinding is very slow: measure it and choose the fix (CPM492) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm492)

## rel136 (2026-12-11)

Not published (internal test build).

1 item:

- Fixed: New goods are missing from the production summary (CPM471) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm471)

## rel135 (2026-12-10)

Published: [rel135 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel135).

1 item:

- Game menu: Colonization Score above Retire, without its F10 shortcut (CPM394) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm394)

## rel134 (2026-12-10)

Not published (internal test build).

2 items:

- Public roadmap page of the major and minor changes planned for Colonization+ (CPM476) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm476)
- Fixed: Fix the cause of the DEA3:0000 invalid opcode crash, with a regression test (CPM501) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm501)

## rel133 (2026-12-09)

Published: [rel133 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel133).

3 items:

- Fixed: ColDump writes an empty mod_version: fix it and record the game program hash (CPM500) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm500)
- Fixed: Crash at DEA3:0000: find the crashed build and the cause, replay the session (CPM499) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm499)
- Fixed: Path preview sometimes differs from the path the unit takes (CPM491) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm491)

## rel132 (2026-12-09)

Published: [rel132 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel132).

2 items:

- Public roadmap page of the major and minor changes planned for Colonization+ (CPM476) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm476)
- Fixed: Edit terrain cheat does nothing: it loops back into the Edit terrain menu (CPM481) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm481)

## rel131 (2026-12-08)

Published: [rel131 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel131).

3 items:

- check_space fails: modules f26 and f43 differ from their space ledger records (CPM383)
- Disloyal colonists outside a colony may defect back to their former nation (CPM71) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm71)
- Goods list: room for more extra goods (Fish split from Food for CPM70) (CPM79) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm79)

## rel130 (2026-12-08)

Published: [rel130 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel130).

2 items:

- Wars between powers: notification in the new grouped format (CPM390) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm390)
- Fixed: Jukebox: after an event tune the resumed album song keeps the event's album, so the album goes on with event tunes (CPM442) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm442)

## rel129 (2026-12-08)

Published: [rel129 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel129).

3 items:

- Fixed: Village skills: correct existing saves and prove offer, panel and taught skill agree (CPM430) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm430)
- Default DOSBox configurations (0.74, Staging, X): fullscreen with a smooth pixel scaler (CPM452) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm452)
- universal-modder PR: all the reverse engineering learnings from Colonization (CPM458) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm458)

## rel128 (2026-12-07)

Published: [rel128 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel128).

1 item:

- Fixed: Jukebox: Washington Artillery March (2) is a duplicate of the first (CPM410) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm410)

## rel127 (2026-12-07)

Published: [rel127 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel127).

4 items:

- Master Carpenter and Blacksmith work Trade Goods as experts (CPM316) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm316)
- Fixed: Village skills: find why Dragoon is offered and keep every draw and name teachable (CPM388) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm388)
- Fixed: Jukebox: name the three 'Unused Anthem' tracks after what they are (CPM409) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm409)
- Fixed: Founding Fathers report: no nation named for unmet powers, and only with a Secretary of Foreign Affairs (CPM396) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm396)

## rel126 (2026-12-07)

Published: [rel126 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel126).

1 item:

- Fixed: Jukebox: event music does not interrupt a song that already interrupted another (CPM403) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm403)

## rel125 (2026-12-07)

Published: [rel125 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel125).

1 item:

- Colony screen: room for new building lots (CPM59, CPM61, CPM70) (CPM72) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm72)

## rel124 (2026-12-07)

Published: [rel124 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel124).

5 items:

- Fixed: Soak test f10d waits hours on a crashed game: a hung DOSBox holds the game lane (CPM454) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm454)
- Fixed: cpm84 and cpm139 fail on game master in a desktop suite job (Staging autosaves never come; replay_exact finds no PATCHES.json) (CPM464) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm464)
- Completed Work builds as a standalone public page, with the public checks (CPM457) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm457)
- Fixed: Round check runs inside a transient module: CPM126's colony-founding hooks are refused, and its return founds nothing once they run (CPM465) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm465)
- Fixed: Foreign Affairs: no attitude values for unmet powers, and only once a Secretary of Foreign Affairs is elected (CPM393) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm393)

## rel123 (2026-12-06)

Published: [rel123 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel123).

2 items:

- Colony screen: hovering a good shows its price in Europe (CPM276)
- Other Attach/Convoy refusals with the explorer adviser? (CPM252) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm252)

## rel121 (2026-12-06)

Not published (internal test build).

13 items:

- Fixed: f76 silence_gp test is flaky: polls between the song's end and the gap counter being set (CPM219)
- f75 test flake: a second migrated site (44,14) appeared once (CPM49 branch gate) (CPM230) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm230)
- cpm102 test flake: Game Concepts 'Mail' row 11 text not in RAM once (rel85 release gate) (CPM237) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm237)
- cpm129 test flake: one message box without an adviser face (cpm129_box_49, 38 boxes, 36 military) in a gate (CPM247) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm247)
- Flaky f10: Small map generated too few villages once (418 land, 28 villages) in the rel87 gate (CPM249) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm249)
- LAN survey: are the turn loop, random numbers and AI the same on two machines (CPM209)
- Fixed: Scrollwheel doesn't work (DOSBox Staging) (CPM233) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm233)
- Fixed: War check (B6's edit at 0x2F4EE) leaves a stray 'push bx': SI and DI are wrong after it (CPM221) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm221)
- Fixed: Text drawer drops '%': Colonizopedia and postal texts show '+50 hammers' instead of '+50%' (CPM63) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm63)
- Huntsman profession; Farmers lose the bonus on game (CPM180)
- Old king figure as the courtier beside Audience messages in the Europe dock (CPM107)
- Deeper diplomacy between European powers (CPM21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm21)
- Fixed: Terrain 04h mark stays on a square after a later Clear Forest (CPM118) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm118)

## rel120 (2026-12-05)

Published: [rel120 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel120).

1 item:

- Fixed: hard crash during the computer powers' turn (overlay manager error) (CPM451) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm451)

## rel119 (2026-12-05)

Published: [rel119 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel119).

2 items:

- What new terrain the DOS game can hold: terrain codes, map format, tiles, saves and AI (CPM431)
- Fixed: Religious Adviser: 'Religious unrest in' names the home nation, not the colonial nation (CPM392) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm392)

## rel118 (2026-12-05)

Published: [rel118 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel118).

4 items:

- Fixed: q25emu is red on master rel114: @MISC14 is 541 characters (limit 526) (CPM381)
- Fixed: Religious adviser: the crosses are not visible (CPM298)
- Free upper memory for new resident hooks (none left on integ/rel113) (CPM353) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm353)
- Found colonies on Mountains: 80 Tools, a warning popup, several turns (CPM314)

## rel117 (2026-12-05)

Published: [rel117 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel117).

3 items:

- Spanish, Russian and Swedish unique land units are an upgrade above Veterans (CPM302) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm302)
- Huntsman cabin terrain improvement (CPM179)
- Selecting another nation's tile shows a breakdown of the units there (CPM311)

## rel116 (2026-12-05)

Published: [rel116 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel116).

1 item:

- Fixed: Colony screen: Stable/Warehouse sits too low, sprite and selection box leave stray pixels (CPM293)

## rel115 (2026-12-04)

Published: [rel115 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel115).

1 item:

- The first colony gets a free Town Hall (CPM313)

## rel114 (2026-12-04)

Not published (internal test build).

3 items:

- Computer powers explore ruins near their settlements (CPM317)
- Fixed: Hover route of a Go To unit is planned over the hidden map (CPM346)
- Fixed: Foreign Affairs report shows wrong values (65535K gold, 254% tax, 1% rebellion) (CPM294)

## rel113 (2026-12-04)

Published: [rel113 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel113).

1 item:

- A Quit button at the bottom right of the main menu (CPM171)

## rel112 (2026-12-04)

Not published (internal test build).

3 items:

- Fixed: Go-to preview: no cross for a loaded ship ordered to a port or the shore (CPM301)
- Colony button bugs (CPM234)
- Fixed: Too many native villages spawn, especially on Large America (CPM306)

## rel111 (2026-12-04)

Not published (internal test build).

4 items:

- Native Allies get the same colony production bonuses and maluses as converts (CPM305)
- Army Upkeep as a proper report (CPM189)
- Fixed: Go-to preview: no cross for a loaded ship ordered to a port or the shore (CPM301)
- Captured Veterans keep veterancy, with 10 extra turns of disloyalty (CPM303) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm303)

## rel110 (2026-12-04)

Published: [rel110 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel110).

2 items:

- Fixed: F61 build box e_nsline calls RTLink stubs with the game's BP (CPM202 pattern) (CPM271)
- Colonizopedia: a Native Tribes page with each tribe's leader and history (CPM103)

## rel109 (2026-12-04)

Published: [rel109 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel109).

2 items:

- Fixed: Caravel loops between two tiles and never reaches the port (Fort Nya Elfsborg to Nya Gothenborg) (CPM284)
- Fixed: Held go-to order over unexplored terrain removes the preview trail (CPM299)

## rel108 (2026-12-03)

Not published (internal test build).

1 item:

- Port HUB672's bundled colplus plugin change: the release preview step is a preview-copy job (preview_job, build + machine args) into the project's own plugin (CPM291)

## rel107 (2026-12-03)

Published: [rel107 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel107).

1 item:

- Foreign relations popups grouped, on new lines, highlighted (CPM155) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm155)

## rel106 (2026-12-03)

Not published (internal test build).

1 item:

- One script that brings a card branch up to the open integ/relNN unattended, for the hub's rebase job (HUB650, D144) (CPM289)

## rel105 (2026-12-03)

Published: [rel105 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel105).

1 item:

- The go-to preview no longer reveals hidden units under the fog of war by routing around them (CPM300)

## rel104 (2026-12-03)

Published: [rel104 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel104).

3 items:

- Foreign Affairs relations: an 8x8 grid with names and flags; click a value for its reasons (CPM295)
- Foreign scouting reports only about powers and tribes already met (CPM188) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm188)
- The release gate reports master's own failing tests apart, so a release is not failed for them (CPM290)

## rel103 (2026-12-03)

Not published (internal test build).

3 items:

- Postal network: a first Service unit may go to a lone Post Office's own route group (CPM225) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm225)
- Text fix: 'Russians' where the plural is needed, not 'Russian' (CPM281)
- A map file 60 or fewer squares wide and over 72 rows tall no longer overruns the AI grids (CPM250)

## rel102 (2026-12-03)

Not published (internal test build).

2 items:

- Retire goes to the main menu after the score is shown (CPM170)
- Art rule: no green on drawn units, which are hard to see on green terrain (CPM263)

## rel101 (2026-12-02)

Published: [rel101 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel101).

5 items:

- Native villages mostly teach the expert for the bonus resource beside them (CPM105)
- Clicking a Cacao Planter then a Farmer in the field no longer makes a temporary copy of the colonist in another field (CPM287)
- t44 'newb' test: Zoom to colony showed the docks quarter instead of the luxury quarter (CPM117) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm117)
- cpm198 test: case 3 Hills read the wrong value once (CPM228) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm228)
- Release previews: every release again gets a preview copy for play testing (CPM285)

## rel100 (2026-11-29)

Not published (internal test build).

1 item:

- F60 dispatcher entries e_pedia, e_pgoods and uthln call RTLink stubs with the game's BP (CPM204)

## rel99 (2026-11-29)

Not published (internal test build).

1 item:

- Chain field job from a building: the colonist gets a square via the job menu (CPM273)

## rel98 (2026-11-29)

Published: [rel98 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel98).

2 items:

- Sound effects play again: combat, fortification, the building-complete cheer and the cavalry attack (CPM278)
- Chain field jobs: a colonist moved from a building to Indigo Planter, Cacao Planter or Resin Tapper through the tile menu is placed on a square (CPM283)

## rel97 (2026-11-29)

Published: [rel97 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel97).

3 items:

- Europe screen: hovering goods no longer briefly changes the price spacing (CPM275)
- LAN turns: simultaneous orders and an end of turn that waits for all (CPM211)
- Army Report: forgotten units are marked, with their orders in red and the turns waited (CPM270)

## rel96 (2026-11-28)

Published: [rel96 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel96).

2 items:

- Gate map: the CPM152 generator maps to a suite (CPM239)
- f4emu test: a call into an overlay without a handler (CPM272)

## rel95 (2026-11-28)

Published: [rel95 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel95).

2 items:

- Jan de Witt: the unlock bonus moves to the Continental Congress office and de Witt gets a new bonus (CPM238) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm238)
- The F6 Colony Adviser report shows the current screens again (CPM274)

## rel94 (2026-11-27)

Published: [rel94 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel94).

2 items:

- Revolt risk indicator for colonies with disloyal colonists, on the colony screen and the map info panel (CPM69)
- The Resin Tapper no longer disappears (CPM258)

## rel93 (2026-11-27)

Not published (internal test build).

1 item:

- Profession menu in three tabs: Commons and Fields, Trades, Units (CPM177)

## rel92 (2026-11-27)

Published: [rel92 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel92).

3 items:

- Every 'Indian' is changed to 'Native' (CPM190)
- Unit maintenance starts only after the first colony is founded (CPM162)
- Large Americas: the powers' starting places are spread out (CPM186)

## rel91 (2026-11-26)

Not published (internal test build).

1 item:

- Villages show their skill once a colonist was sent to learn it (CPM165)

## rel90 (2026-11-25)

Published: [rel90 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel90).

2 items:

- Combat sound effects sound closer to the base game (CPM160)
- The game asks before a village trains a Scout as a Seasoned Scout (CPM185)

## rel89 (2026-11-25)

Published: [rel89 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel89).

2 items:

- Villages no longer offer a map that would mostly show explored land (CPM161) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm161)
- Colony names that run into each other are truncated on the map (CPM163) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm163)

## rel88 (2026-11-24)

Published: [rel88 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel88).

2 items:

- The no-unit Attach / Convoy message has the explorer adviser (CPM172) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm172)
- The patcher installs ColDump and starts the crash watch from GOG Galaxy or Steam (CPM251) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm251)

## rel87 (2026-11-23)

Published: [rel87 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel87).

2 items:

- A divider between Center View and Show Borders (CPM167) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm167)
- A divider between Spectate and Retire (CPM169) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm169)

## rel86 (2026-11-23)

Published: [rel86 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel86).

3 items:

- Units path past unexplored terrain when the cost is the same (CPM152) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm152)
- Foreign Affairs overview: a Founding Fathers count per power (CPM236) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm236)
- cpm227space check 3 fails on every branch since rel85 (CPM240) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm240)

## rel85 (2026-11-23)

Published: [rel85 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel85).

8 items:

- Intro: the drum track keeps playing under the flag-planting music (CPM93) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm93)
- Foreign Affairs reworked: all 8 powers on one screen (CPM50) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm50)
- Foreign Affairs: drop the old per-power pages after the overview (CPM232) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm232)
- The combined popups should have newlines and highlight (CPM151) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm151)
- Price changes and foreign FF elections on new lines, highlighted (CPM154) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm154)
- A colony adviser popup when captured units and colonies become loyal (CPM164) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm164)
- Loadable module table: raise MAX_MODULES (CPM227) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm227)
- msgkeys suite counts DEBUG.TXT keys as GAME.TXT keys (CPM224) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm224)

## rel84 (2026-11-23)

Published: [rel84 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel84).

3 items:

- Postal texts: @POSTUNIT and @POSTSERVE no longer match the Mail code (CPM146) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm146)
- Indian Adviser reworked: a row per tribe with villages, missions, mood and arms (CPM49) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm49)
- tools/hub_plugin.py: add GATE and gate_args (CPM215) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm215)

## rel83 (2026-11-23)

Published: [rel83 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel83).

3 items:

- Terrain changes stay hidden until the tile is seen again (CPM175) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm175)
- Postal Adviser report (CPM39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm39)
- Create Unit cheat: the units the mod added (CPM199) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm199)

## rel82 (2026-11-23)

Published: [rel82 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel82).

3 items:

- A selection box dragged around nothing unselected the unit (CPM173) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm173)
- Jukebox: natural variation of the MIDI songs (CPM195) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm195)
- The Naval Adviser warns of a ship idle in Europe at the end of a turn (CPM194) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm194)

## rel81 (2026-11-22)

Published: [rel81 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel81).

1 item:

- Dragging goods from the colony's goods bar added a byte into low memory (CPM220) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm220)

## rel80 (2026-11-22)

Not published (internal test build).

3 items:

- Colony screen: Next and Previous buttons cycle between the colonies (CPM193) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm193)
- Colonizopedia terrain entries: Irrigation and Thinning bonuses written like the others (CPM181) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm181)
- Mini jukebox from a music-note icon by the Colonizopedia button (CPM187) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm187)

## rel79 (2026-11-22)

Not published (internal test build).

3 items:

- Native Mail correspondence counts only tribes 0-7 (F99 tribes 8-11 missed) (CPM147) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm147)
- Support mousewheel scrolling (CPM196) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm196)
- New orders are hidden in View Mode (Postal Network, Dig Irrigation) (CPM159) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm159)

## rel78 (2026-11-21)

Not published (internal test build).

3 items:

- Hard crash from professions menu again (CPM202) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm202)
- Load cargo (L) fills part-filled holds before taking the most valuable good (CPM176) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm176)
- ColDump replay: @UNITFLAG box after the turn-2 START snapshot (CPM124) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm124)

## rel77 (2026-11-21)

Not published (internal test build).

5 items:

- Ships told to go to Europe do not head for the nearest High Seas (CPM153) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm153)
- Colony screen: no 'Trees' tooltip over the trees (CPM78) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm78)
- Rebellion messages show the military adviser portrait (CPM129) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm129)
- Cheat: edit a colony's buildings (CPM197) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm197)
- Cheat: edit terrain (CPM198) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm198)

## rel76 (2026-11-20)

Not published (internal test build).

13 items:

**Stability & saves**

- Autosave rotation deleted a missing COLONY14 (CPM84) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm84)

**Colonies & production**

- Jeweller's House as a colony founding choice (CPM104) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm104)

**AI & diplomacy**

- A computer power that loses its last colony comes back from Europe (CPM126) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm126)
- War of Succession transfer clears the loser's CPM126 slot (CPM144) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm144)

**Interface & information**

- Colony screen: selection box left below the stockade (CPM76) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm76)
- Colonizopedia: the Mail article in sections (CPM102) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm102)
- Disloyal mark: no leftover bar on the blink; top right of the unit tile (CPM75) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm75)

**Testing**

- reserve_space: the X1 room line ignores the boot area (CPM119) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm119)
- ColDump reports flag game code changed in memory (CPM85) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm85)
- Smart gate selects t25reloc when a branch declares reloc_ok hits (CPM87) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm87)
- integrate.py: per-item regen fails a branch that shifts the low blocks (CPM122) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm122)
- Gates skip the retry phase when many suites fail (CPM134) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm134)
- f6b34 is flaky: a colonist sometimes leaves the docks unarmed (CPM136) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm136)

## rel75 (2026-11-19)

Not published (internal test build).

6 items:

- rel73-preview1: two hard crashes (code-damage guard on the map, invalid opcode in the colony screen) (CPM143) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm143)
- A nation's only colony gets a defence bonus, so early aggression is harder (CPM128) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm128)
- Computer powers start with more units on higher difficulties (CPM127) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm127)
- Replay: per-turn state hash and save image beside the input log (CPM114) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm114)
- Stream gates use the open release's integration base as since, not master (CPM132) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm132)
- Harness and DOSBox config edits pick a representative in-game set in stream gates (CPM133) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm133)

## rel74 (2026-11-19)

Not published (internal test build).

4 items:

- Taking a colony from a power in debt handed the debt to the captor (CPM125) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm125)
- Native villages teach too narrow a range of skills (Resin Tapper at 5 of 5 villages) (CPM74) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm74)
- Exact replay from launch: the watch records the whole game and copies the saves before it starts (CPM139) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm139)
- Gate preflight: run the three regen checks in parallel and reuse a passed result (CPM131) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm131)

## rel73 (2026-11-18)

Not published (internal test build).

3 items:

- End of a round dropped the game back to the intro (rel72-preview2) (CPM135) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm135)
- The turn's price changes in Europe are listed together in one box (CPM97) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm97)
- The Foreign Affairs adviser lists the Founding Fathers the computer powers elected, in one box (CPM95) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm95)

## rel72 (2026-11-18)

Not published (internal test build). Merged into master on 2026-11-18; its game build reached the master build with rel73's promotion.

9 items:

**Trade routes & wagons**

- Load (L) tops up a part-filled hold instead of saying the holds are full (CPM91) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm91)

**Colonies & production**

- Thinning a forest or founding a colony on one asks first when a bonus would move away (CPM82) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm82)
- Every pioneer action that would remove a bonus asks for confirmation (CPM83) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm83)

**Interface & information**

- Skip Turn can be undone by clicking the unit again (CPM90) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm90)

**Founding Fathers**

- Founding Father selection: the Confirm? frame confirms, and a white box marks the chosen candidate (CPM98) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm98)

**Testing**

- No local paths in tracked files; ComfyUI for the art scripts from the hub node (CPM65) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm65)
- Crash watch: record player input so crashes can be replayed (CPM113) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm113)
- ColDump keeps a log of the player's actions so a game can be replayed (CPM88) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm88)
- ColDump shows its version in the tray tooltip and right-click menu (CPM89) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm89)

## rel71 (2026-11-18)

Published: [rel71 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel71).

11 items:

**Colonies & production**

- The Well line (Well, Cistern, Aqueduct) (CPM59) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm59)

**Europe, taxes & the Crown**

- Trade at allied powers' home ports (CPM42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm42)

**AI & diplomacy**

- Computer player's Merchantman sails in circles after it loses its colony (CPM73) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm73)

**Interface & information**

- Foreign units flash into view in the fog during the computer turn (CPM86) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm86)
- Religious Adviser reworked: crosses needed, next immigrant, per-colony churches (CPM46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm46)
- Labor Adviser reworked: a 'where colonists work' first page (CPM47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm47)
- Colony Adviser reworked: one screen, a row per colony (CPM48) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm48)
- Main title screen redone, with carved signboards and the mod version (CPM51) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm51)

**Testing**

- Catch stale layouts and missing space reservations before merge (CPM108) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm108)
- Every game run gets its own TEMP, working folder and profile folder, kept with the results (CPM109) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm109)
- Test DOSBox windows are shown by default, also outside hub jobs (CPM106) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm106)

## rel70 (2026-11-17)

Not published (internal test build). Merged into master on 2026-11-17 without a promote commit of its own.

10 items:

**Stability & saves**

- Turn skipped, the date stuck after Spring 1539 (game_loop's code changed in memory) (CPM81) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm81)
- rel70 gate: f30, f73, r3 and t21b fail (CPM110) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm110)

**Colonies & production**

- Unit upkeep in gold each turn (CPM62) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm62)

**Interface & information**

- The Colony Adviser explains a disloyal colonist's refusal (CPM68) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm68)
- Spectate (CPM31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm31)
- Sound switches in the Jukebox (CPM32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm32)
- Message Options (CPM33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm33)

**Founding Fathers**

- Peter Minuit made native land free (no totems, no prompt) (CPM101) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm101)

**Testing**

- Module directory room for 64 modules (CPM80) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm80)
- Room for more buildings: ids past 64 and table rows past 62 (CPM66) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm66)

## rel69 (2026-11-16)

Published: [rel69 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel69).

9 items:

**Colonies & production**

- Expert names by one rule (Head Teacher, Head Postmaster, Master Foreman, Expert planters) (CPM40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm40)
- Colony screen: buildings stop 1 pixel short of the screen edge (CPM60) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm60)
- Colony screen: the Mail tab's explanation in white, with links (CPM55) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm55)

**AI & diplomacy**

- Computer powers found their first colony early on a site with forest (CPM34) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm34)

**Interface & information**

- Colonizopedia: the new goods' conversion line in the original yellow style (CPM56) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm56)
- Colonizopedia: Trade Goods shows the Craftsman and its base goods (CPM57) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm57)
- Goods bar keys: Enter / Up / Down change row and keep the box, Left / Right round the row (CPM58) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm58)

**Nations & big features**

- Hot-seat: every Human power is asked its own leader name (CPM54) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm54)

**Testing**

- Custom art export for hand redraw, and the way back in (CPM45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm45)

## rel68 (2026-11-16)

Published: [rel68 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel68).

3 items:

- Go To preview for the square next to the unit (CPM29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm29)
- Go To preview no longer hides units (CPM30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm30)
- ColDump's crash watch ends with the game (CPM44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm44)

## rel67 (2026-11-16)

Published: [rel67 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel67).

7 items:

- The Expert Teacher costs 2400 to train in Europe (CPM41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm41)
- The Mail button in every colony (CPM37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm37)
- Postal Service options unlock by the network's best postal building (CPM38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm38)
- Eight powers' expansion: more colonies and an earlier second colony (steps 1-5) (F13c)
- Goods bar: no hover label on the spinner or an empty box (CPM23) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm23)
- Nation Select: the coloured frame follows the selected nation (CPM26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm26)
- Russia sees no 'Discovery of the Pacific Ocean' woodcut (CPM28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm28)

## rel66 (2026-11-16)

Published: [rel66 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel66).

2 items:

- Intervention force for every rebel, human or computer (CPM20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm20)
- Custom art survey: what the mod drew, and how a hand-painted piece comes back (CPM15) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm15)

## rel65 (2026-11-15)

Published: [rel65 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel65).

2 items:

- Gold and Coinage: a gold resource, the Moneyer and the Mint line; the Silver Miner renamed (CPM8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm8)
- Play copies: a preview made with --version leaves a second identical copy in '<name> Versions' (CPM27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm27)

## rel64 (2026-11-15)

Published: [rel64 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel64).

1 item:

- Hot-seat multiplayer, stage 1: 2-8 human powers on one PC (F8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f8)

## rel63 (2026-11-15)

Published: [rel63 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel63).

2 items:

- Computer powers fight their own War of Independence (F3 stage 2: one war at a time) (F3b)
- Attitude between the European powers (CPM21 stage 1) (CPM22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm22)

## rel62 (2026-11-14)

Published: [rel62 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel62).

2 items:

- Goods list: room for twelve extra goods (needed for Gold and Coinage) (CPM10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm10)
- Map Editor test f10f: 'bonuses, loaded again' sometimes draws one square more than expected (CPM17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm17)

## rel61 (2026-11-14)

Not published (internal test build).

2 items:

- Craftsman: Ore and Lumber into Trade Goods (F101) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f101)
- Upper memory: room for the wider goods list and the next chains (CPM13) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm13)

## rel60 (2026-11-14)

Published: [rel60 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel60).

26 items:

**Stability & saves**

- End of Turn threw the game back to the intro logo, then a hard crash (Russia, Spring 1506) (B87) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b87)

**Ships & movement**

- Attach for every land unit, Convoy as an order of its own (F109) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f109)

**Natives & missions**

- The Arawak hold the lower Amazon and South America's north coast (F110) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f110)
- Leader portraits for the four new tribes (F112) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f112)
- The Mapuche and the Guarani take over villages on the original America map (CPM9) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm9)

**Colonies & production**

- Colony screen: two quarters with room for two more building chains (T44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t44)
- Profession menu: the new field jobs had no yield off a square (B88) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b88)
- Profession menu: the new workshop jobs show what they would make (CPM5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm5)
- Jeweller: Silver into Jewellery (F100) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f100)
- Rancher: works the Stable for more horses (F102) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f102)
- Foreman: boosts the whole colony's production (F103) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f103)

**AI & diplomacy**

- Stronger computer powers (stage 1: expansion and fair founders) (F58) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f58)

**Interface & information**

- Dragging a colonist over the empty Warehouse spot popped 'Build a Warehouse' and dropped the drag (B86) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b86)
- Audience with the King: shown in the throne room (B89) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b89)
- Profession menu: the professions in the order of the goods bar (F108) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f108)
- Founding Father selection: no office name on the portraits (F114) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f114)

**Map generation**

- Map Editor: Large maps and the new bonuses (stages 1 to 3) (F10f)
- Map Editor: place villages and arrival squares (CPM3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm3)
- The game refuses a map larger than 70 x 90 with a clear message (CPM12) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm12)
- Maps smaller than 48 x 60 are checked (CPM14) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm14)

**Nations & big features**

- Each nation's America has a name in its own language (F111) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f111)
- Nation select: a click on a nation's flag only moves the highlight (F113) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f113)

**Testing**

- Conventional memory: free room for the waiting cards (CPM11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm11)
- Release merge: run the generators side by side and the four checks once per batch (CPM7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm7)
- rel60 gate: t41emu and cpm3 fail on the merged build (CPM16) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm16)
- Guides: working parallel streams without conflicts, and how to add each kind of content (CPM2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#cpm2)

## rel59 (2026-11-13)

Published: [rel59 on GitHub](https://github.com/matthewh86/Colonization-Plus/releases/tag/rel59). The first published patcher: it contains all the work of the releases below.

19 items:

**Stability & saves**

- Old saves: one outdated section stops the rest from loading (B77) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b77)
- rel59: computer powers found only half as many colonies (B78) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b78)
- A message box showed the message file's header instead of a message (B83) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b83)
- Hard crash: electing a Founding Father, then clicking another Congress office (B85) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b85)

**Natives & missions**

- More native tribes (stages 0 to 2: Inuit, Haida, Mapuche, Guarani; their villages on the America maps) (F99) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f99)
- Test fix: Large-map village count check (not a game bug) (B76) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b76)

**Colonies & production**

- Abandoned colonies become Neutral (F105) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f105)
- Goods prices up to 30, and every good's price rebalanced (F107) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f107)
- Captured colonists: 'not loyal yet' marker and limits (F106) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f106)

**Interface & information**

- Colonizopedia: the Game Concepts section can't be opened (B74) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b74)
- Europe goods bar: prices of 20+ run into each other (B75) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b75)
- Colonizopedia: new goods' experts and terrain bonuses missing; terrain professions out of goods-bar order (B79) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b79)
- Chapel: 'building full' message says three colonists; the Chapel holds one (B80) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b80)
- Europe: the AUDIENCE button disappears after selling goods off a ship (B81) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b81)
- Orders menu: order and visibility of the mod's new orders (B82) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b82)
- Map screen colony summary doesn't show the new goods (B84) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b84)

**Testing**

- Free up memory for the next big features (T43) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t43)
- Test game windows stay behind other windows (T46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t46)
- rel59 gate: 8 failing suites triaged and fixed before promotion (T47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t47)

## rel58 (2026-11-11)

Not published (internal test build).

22 items:

**Stability & saves**

- Large maps: all-computer games freeze in the 1580s (B71) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b71)
- Large Americas: computer turn loops forever (postal roads?) (B72) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b72)
- Check: no other mod hook can crash the way B71 did (B73) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b73)

**REF & independence**

- Independence rework, stage 1: the War of Succession replaced by three revolution events (F3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f3)

**Ships & movement**

- Goto path preview (F97) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f97)

**Natives & missions**

- Large Americas: native villages crowd the coast (B69) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b69)
- Other map sizes, stage 3: more native villages than 84 (F10c)

**Colonies & production**

- Rename the Chocolatier building to Chocolatier's House (F62b)

**Interface & information**

- Intro skipping: logo click skips the whole intro; ship-loading scene ignores clicks on its first slide (B68) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b68)
- Show Borders works only when the whole map is revealed (B70) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b70)
- Goods bar: two rows switched with Up / Down instead of a sideways scroll (F96) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f96)
- Goods rows: click anywhere on the tile to switch rows (F96b)
- Goto path: interaction icon centred on its tile (F97b)
- Colony screen: dead-zone clicks for a selected colonist (F104) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f104)

**Map generation**

- Large Americas map (70 x 90) (F10d)
- Large Americas follow-ups (forests, map choice text, landfalls) (F10e)
- Pine Stand: new art (F61b)

**Nations & big features**

- Each nation's own monarch and throne room (F88) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f88)
- New Game nation screen: powers Off / Computer / Human, with watch mode (F8a)
- Cheat menu: the four new powers (F98) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f98)

**Testing**

- Crash memory dump for troubleshooting (T41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t41)
- Smarter merge tests: only what the changes touch; full suite on request (T42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t42)

## rel57 (2026-11-10)

Not released on its own: this set went out with rel58.

## rel56 (2026-11-09)

Not published (internal test build).

5 items:

- Founding Father screen: the effect in the small font (F94) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f94)
- Congress offices: seven officers, the sitting after each election, foreign trade (F95a)
- Congress offices: the Treasurer's factories and Custom House, the President's Declaration (F95b)
- Congress offices: Continentals, the postal network, the Cathedral, the colleges (F95c)
- Player patcher for GOG and Steam copies (T18) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t18)

## rel55 (2026-11-09)

Not published (internal test build).

8 items:

- Save names for Portugal / Russia / Denmark / Sweden games (B66) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b66)
- Education Adviser report (Q12) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q12)
- Production Adviser report (Q12b)
- Naval Adviser report redrawn (Q12c)
- Founding Fathers rebalance (first pass) (F90) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f90)
- Founding Fathers balance, second pass (F92) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f92)
- Distinct Founding Father figures (F93) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f93)
- Large maps (70 x 90) (F10b)

## rel54 (2026-11-08)

Not published (internal test build).

6 items:

- reserve_space can lower IMG_LO for a low block (T38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t38)
- Upper memory room for Large maps and the fathers rebalance (T39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t39)
- Founding Father figures: one body height, 19 redrawn (F91) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f91)
- Small and Normal map sizes (stage 1) (F10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f10)
- Quieter notifications: a Messages list in Game Options (Q7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q7)
- Hovering over a unit shows its route (F89) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f89)

## rel53 (2026-11-08)

Not published (internal test build).

14 items:

**Stability & saves**

- Module cache leaked across a program handover (B65) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b65)
- Upper memory room for the rel53 batch (T37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t37)

**REF & independence**

- Peaceful independence path (F4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f4)

**Combat**

- Carolean Infantry: stronger, attack bonus 20% (F86) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f86)

**Colonies & production**

- Dye chain: a Dyemaker's House level (F82) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f82)
- Choose the colony square's secondary crop (F85) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f85)

**Europe, taxes & the Crown**

- Audience with the King (F11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f11)

**Interface & information**

- Entering an unmet village or colony keeps the unit's remaining moves (F84) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f84)

**Founding Fathers**

- Exploration Founding Fathers' effects (F45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f45)
- Military Founding Fathers' effects (F46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f46)
- Political Founding Fathers' effects (F47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f47)
- Religious Founding Fathers' effects (F48) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f48)
- The father's biography on the Founding Father screen (F83) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f83)

**Nations & big features**

- Portugal, Russia, Denmark and Sweden have no banner in the throne room (B64) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b64)

## rel52 (2026-11-08)

Not published (internal test build).

7 items:

- A destroyed village's muskets stay with the tribe (R21b)
- Natives offer tiny 2-ton gifts when your storage is nearly full (R22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r22)
- Colony and Trade Reports in the display order (F71c)
- The new skills' names follow the game's skill / expert pattern (B60) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b60)
- The unique land units' Colonopedia pages show the foot and the mounted unit (B62) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b62)
- The unique units' Colonopedia pages without purchase and production costs (B63) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b63)
- Trade Founding Fathers' effects (F44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f44)

## rel51 (2026-11-07)

Not released on its own: this set went out with rel52.

8 items:

- Portugal's mission cross is black (B61) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b61)
- Goods in the original's order on the goods bars (F71) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f71)
- Paged goods lists in the display order (F71b)
- Map square info lists the new crops' yields on plain squares (B59) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b59)
- The jukebox is empty (B57) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b57)
- The jukebox's Silence setting does nothing (B58) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b58)
- The 1492 audience greets a Russian player with the Tsar (F81) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f81)
- Cossack plunder 5%, at most 50 gold (F87) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f87)

## rel50 (2026-11-06)

Not released on its own: this set went out with rel52.

3 items:

- Founding Father selection screen in the game's own look (F79) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f79)
- Leader portraits for the eight powers (F13d)
- Meetings with the new powers show blank king and country names (B56) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b56)

## rel49 (2026-11-07)

Not published (internal test build).

3 items:

- Tar chain levels: Tar Burner's House, Tar Works, Naval Stores Factory (F80) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f80)
- Tabs in the build list, the profession menu and the Train list (F78) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f78)
- The Continental Congress chamber and 65 full-length fathers (F49) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f49)

## rel48 (2026-11-05)

Not published (internal test build).

2 items:

- Native raids burn every house; the Carpenter's Yard (F77) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f77)
- In-game jukebox (F76) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f76)

## rel47 (2026-11-05)

Not published (internal test build).

2 items:

- Export-chain workshops as founding choices (F70) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f70)
- Thinned forests and Oasis irrigation (F75) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f75)

## rel46 (2026-11-05)

Not published (internal test build).

2 items:

- Cacao to Chocolate chain (F62) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f62)
- Module code is 8086-clean (no 386 address forms) (T34) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t34)

## rel45 (2026-11-05)

Not published (internal test build).

5 items:

- Pine Resin to Naval Stores chain (F61) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f61)
- New figures for the Indigo Planter and Master Dyer (F60b)
- New units and experts in their natural place in lists (F72) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f72)
- Units in Map Order (Game Options switch) (F73) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f73)
- Labor Advisor counted the new experts under the wrong professions (B55) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b55)

## rel44 (2026-11-04)

Not published (internal test build).

1 item:

- Postal correspondence (Home, Foreign, Native) (F53d)

## rel43 (2026-11-03)

Not published (internal test build).

2 items:

- Fog of war (F69) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f69)
- Postal network reach (F53e)

## rel42 (2026-11-03)

Not published (internal test build).

1 item:

- Free X1 room: move cold resident X1 code into modules (T35) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t35)

## rel41 (2026-11-03)

Not published (internal test build).

4 items:

- Indigo to Dye chain (F60) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f60)
- The fourth Mail button (F53b2)
- Unique units follow-up (Fluyt, East Indiaman, Conquistador, Native Allies) (F6b6)
- A meeting with an original power changed the new powers' colours on screen (B54) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b54)

## rel40 (2026-11-03)

Not published (internal test build).

2 items:

- Postal network rules: Service units per 4 colonies, route groups, capture splits (F53c2)
- Rename Letters to Mail (F68) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f68)

## rel39 (2026-11-03)

Not published (internal test build).

1 item:

- Bigger module directory, XMS module cache, second transient slot (T33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t33)

## rel38 (2026-11-02)

Not published (internal test build).

2 items:

- Postal phase 2: Extend and Service network orders (F53c)
- Export chains groundwork (F60a)

## rel37 (2026-11-02)

Not published (internal test build).

2 items:

- Postal service, phase 1: abstract Letters (F53b)
- Postal Service art (F59) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f59)

## rel36 (2026-11-01)

Not published (internal test build).

1 item:

- Price groups don't match the Strategy Guide (R19) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r19)

## rel35 (2026-11-01)

Not published (internal test build).

2 items:

- Combat analysis lines for the unique units' rules (F6b5)
- Animated sea on the Europe screen (F67) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f67)

## rel34 (2026-11-01)

Not published (internal test build).

3 items:

- Computer powers count the East Indiaman and mounted Native Allies as armed (F6b3)
- Computer powers' docks colonists become unique units (veterans only) (F6b4)
- Coronado: live intelligence on foreign colonies (F39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f39)

## rel33 (2026-11-01)

Not published (internal test build).

2 items:

- Unique units' follow-up (colony ships, Native Allies colony rule, Colonopedia, computer land units) (F6b2)
- Keystone: retry on assembler errors too (T32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t32)

## rel32 (2026-10-31)

Not published (internal test build).

3 items:

- Unique units (Fluyt, East Indiaman, Native Allies, Conquistadors) on a unit-variant framework (F6b)
- Unique units of Portugal, Russia, Denmark and Sweden (Nau, Cossacks, Marineregimentet, Carolean Infantry) (F6c)
- National bonuses of Portugal, Russia, Denmark and Sweden (F13b)

## rel31 (2026-10-31)

Not published (internal test build).

3 items:

- 65 Founding Fathers: framework (F43) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f43)
- Unique Founding Fathers (F21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f21)
- integrate handles modtab.py conflicts and x1lo growth (T31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t31)

## rel30 (2026-10-31)

Not published (internal test build).

10 items:

**Stability & saves**

- No score after winning the War of Independence (mod regression since T17) (B53) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b53)

**Europe, taxes & the Crown**

- Europe market rework for 8 powers (home markets) (F63) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f63)

**Interface & information**

- Skippable closing animation (Q5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q5)

**Founding Fathers**

- Adam Smith: factories for everyone, Smith's factories make 1.75 goods per raw good (F29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f29)
- Peter Stuyvesant: Custom House for everyone, 15% fee without him (F30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f30)
- Jan de Witt: foreign-colony trade at peace for everyone, better prices and intelligence (F31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f31)
- Drake: prize money for privateers (F40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f40)
- John Paul Jones: a stronger navy (F41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f41)
- Jean de Brebeuf: calmer tribes (F42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f42)

**Testing**

- Narrower pre-merge gate, regen stability (T30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t30)

## rel29 (2026-10-31)

Not published (internal test build).

5 items:

- Multi-unit selection by click-and-drag (Q30 mouse scheme) (Q31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q31)
- Seasonal home ports (F66) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f66)
- Low X1 area usable for code (T29b)
- Integration tooling: check_space module records, skipped items, gate_map union (T28d)
- Keystone hex-read bug (gen_mod.Ks16) (REL29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#rel29)

## rel28 (2026-10-31)

Not published (internal test build).

7 items:

- AI turn hangs when a founder cannot pay the 40 tools (B52) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b52)
- Unit shields in the power's map colour, rebels' corner triangle (F55) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f55)
- Optional mouse scheme ('Right-Click Moves') (Q30) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q30)
- Four seasons from 1700 (F65) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f65)
- X1 segment room (low X1 area, dispatch + boot window, 24 modules) (T29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t29)
- integrate.py space check counts the merged branch (T28c)
- rel28 full-suite failures: r3 and b5giveup (Tests28)

## rel27 (2026-10-30)

Not published (internal test build).

5 items:

- Reroll the colony name with a die in the founding name box (Q20b)
- National anthems as loud as the other tunes (Q28b)
- La Salle reveals rivers from the colonies' work areas (F33b)
- Washington promotes at 25% before and 50% after the Declaration (F37b)
- integrate.py keeps the other side's regen.py hunks (T28b)

## rel26 (2026-10-30)

Not published (internal test build).

3 items:

- Shared hook dispatcher (one gate for many hooks) (T24c)
- Each European power's own home port on the Europe screen (F64) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f64)
- Faster integration (T28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t28)

## rel25c (2026-10-30)

Not published (internal test build).

10 items:

**Stability & saves**

- Investigate a bigger upper-memory block (EMS off) (T26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t26)
- 128 KB of upper memory with EMS off (T26a)
- Sound effects without EMS (T26b)

**Colonies & production**

- Postal service, stage 1 (F53) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f53)
- Extra goods, full version (T21b)
- Lumber Factory art (F57) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f57)
- Computer players founding colonies under F52 (40 tools) (B51) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b51)

**Interface & information**

- Goods bar on the box grid (B50) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b50)

**Nations & big features**

- Eight European powers (Portugal, Russia, Denmark, Sweden) (F13) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f13)

**Testing**

- Faster test suite (T27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t27)

## rel24c (2026-10-30)

Not published (internal test build).

11 items:

**Stability & saves**

- More upper memory for T21 (T24b)
- Text-width function overflows its 80-byte buffer (B48) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b48)

**Colonies & production**

- Extra goods framework (17th good: Letters) (T21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t21)
- Pioneer tools prompt and Europe top-up (F56) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f56)

**Founding Fathers**

- Hernan Cortes: royal fifth plus the tax (F34) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f34)
- William Brewster: servants come back (F35) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f35)
- George Washington: promotion chance (F37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f37)
- Peter Minuit: native land at a quarter price (F38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f38)
- Benjamin Franklin: foreign intervention comes sooner (F32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f32)
- La Salle: whole rivers, river bonus, no stockades (F33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f33)
- Hernando de Soto: bigger rumour gold, scouts see further (F36) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f36)

## rel23 (2026-10-29)

Not published (internal test build).

8 items:

- Cold code into on-demand modules (T24) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t24)
- Convoy members: wagons and armed units only (F28c)
- One ton over the warehouse cap is not removed (B36) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b36)
- AI treaty cancellation shows no message; refused cash offer loses its tone (B29) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b29)
- Break Treaty during the cooldown does nothing (B31) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b31)
- Cancel-peace message names the nations in the wrong order (B47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b47)
- Disband in view mode changes the active unit (B41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b41)
- Skip the new-game voyage slideshow (F19b)

## rel22 (2026-10-29)

Not published (internal test build).

32 items:

**Stability & saves**

- Long play crashes with evm0012 (B42) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b42)
- MODX loader refuses saves above 0x2000 bytes (T22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t22)
- Loadable code modules (T23) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t23)
- Build-time check for relocated words (T25) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t25)
- Lost City Rumour counters are not reset or saved (B37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b37)

**Combat**

- AI and REF amphibious assaults (E4b)
- Captured colonists (F23) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f23)
- Uprisings in occupied colonies (F24) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f24)

**Ships & movement**

- Attach / Detach: land units moving as a group (F28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f28)

**Natives & missions**

- Esc in the Incite Indians nation menu picks England (B25) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b25)
- Raid horse grab tests the wrong pile (B28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b28)

**Trade routes & wagons**

- Wagon convoys with an escort (F28b)
- Manual loading tops up a part-filled hold only (Q27b)
- Warehouse keep levels only with a Warehouse (B46) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b46)

**Colonies & production**

- A colonist dropped on the Lumber Factory does nothing (B24) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b24)
- Chapel, a first level before the Church (F27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f27)
- Colony work area has no outline at 12 and 20 squares (B44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b44)
- Abandoned colonies still produce (B45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b45)
- Opening the Jobs menu resets the colonist's turns in the job (B26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b26)
- Out-of-ore warning compares the wrong amounts (B35) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b35)
- Construction list loses the current project (B40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b40)
- Jesuit worker cannot "leave as Colonist" in the first four colonies (B38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b38)
- Founding a colony needs a Pioneer with 50 tools (F52) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f52)

**Europe, taxes & the Crown**

- The King's wedding count is shared by all nations (R40) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r40)
- Smuggling message overflowed its 80-character buffer (B43) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b43)
- Dragging a ship in the Europe boxes cancels its orders (B32) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b32)
- Europe price pressure flips direction past a ratio of 32767 (B39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b39)

**Interface & information**

- Music from MIDI files in a MUSIC folder (Q28) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q28)
- Go to Port picker drops the last colony at 20, 30 or 40 colonies (B27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b27)
- Hall of Fame ignores a 6th-place retirement (B33) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b33)
- Goods icons in the village panel (F54) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f54)

**Founding Fathers**

- Founding Father selection screen (F50) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f50)

## rel21 (2026-10-28)

Not released on its own: this set went out with rel22.

## rel20 (2026-10-28)

Not published (internal test build).

5 items:

- More room for X1 gates (T19) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t19)
- Invincible island colonies (amphibious assaults) (E4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#e4)
- Automatic loading tops up goods already aboard first (Q27) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q27)
- A new colony starts with one house (chosen) (F26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f26)
- Abandoned colonies keep their buildings (F25) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f25)

## rel19 (2026-10-28)

Not published (internal test build).

2 items:

- Colony-built ships cost less (F22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f22)
- Nation rebalance (F6) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f6)

## rel18 (2026-10-28)

Not published (internal test build).

2 items:

- X1 chain in upper memory (UMB) (T17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t17)
- Warehouse reserve and export levels (Q16) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q16)

## rel17c (2026-10-28)

Not published (internal test build).

15 items:

**Stability & saves**

- Unlimited saves with readable names (Q1) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q1)
- Rolling autosaves (Q2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q2)

**REF & independence**

- The REF always targets the same colony (A4c)

**Combat**

- Beaten REF Regulars are deleted instead of demoted (R11b)
- Explorer's early attack reduction is stronger than Discoverer's (R77) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r77)

**Ships & movement**

- Long land routes ignore roads and lakes (A1a)
- Ships take straight-line paths past enemy warships (A1b)
- Units detour around non-blocking units (A1d)

**Natives & missions**

- The skill a village teaches can change (R67) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r67)

**Colonies & production**

- On-the-job learning only works for your first expert (R45) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r45)
- Expert Teacher (the unused Teacher profession) (F51) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f51)

**Europe, taxes & the Crown**

- Custom House ignores boycotts (R3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r3)

**AI & diplomacy**

- Europeans attack while at peace (A3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a3)
- A European power you have not met attacks your ships (A3b)

**Map generation**

- Hidden fifth world setting (hill-and-mountain scatter) (M3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m3)

## rel15 (2026-10-27)

Not published (internal test build).

3 items:

- Score multiplier overflows on very high scores (B17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b17)
- Units destroyed instead of demoted (R11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r11)
- Map connectivity data missing at diagonals (B15) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b15)

## rel13 (2026-10-27)

Not published (internal test build).

1 item:

- Paul Revere: muskets are used up, and colony defenders get a bonus (R73) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r73)

## rel10 (2026-10-27)

Not published (internal test build).

1 item:

- Allow abandoning stockaded colonies (F1) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f1)

## rel9 (2026-10-27)

Not published (internal test build).

2 items:

- France's native bonus is mostly a rounding effect (R79) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r79)
- New pictures for the Colonial Assembly and the Capitol (F20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f20)

## rel8 (2026-10-27)

Not published (internal test build).

1 item:

- Brewster removes the guaranteed every-fourth specialist (R74) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r74)

## rel7 (2026-10-27)

Not published (internal test build).

2 items:

- Defender choice ranks only the low byte of defence strength (R80) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r80)
- Pocahontas makes small alarm rises vanish (R75) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r75)

## rel6 (2026-10-27)

Not published (internal test build).

3 items:

- Refusing the native peace treaty is permanent (R61) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r61)
- Skip the opening slideshow with any key or mouse click (F19) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f19)
- Memory test: "VICEROY's PSP not in the MCB chain" in the war session (T13) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t13)

## rel4 (2026-10-27)

Not published (internal test build).

1 item:

- Remove the wagon-train cap (Q19) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q19)

## rel3 (2026-10-27)

Not published (internal test build).

1 item:

- Map overlay: colony work areas and native land (F18) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f18)

## rel2 (2026-10-27)

Not published (internal test build).

2 items:

- Lumber Factory (a factory level after the Lumber Mill) (F15) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f15)
- Randomized colony names (Q20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q20)

## rel1 (2026-10-27)

Not published (internal test build).

3 items:

- Native units visible in the fog of war (B20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b20)
- Colonopedia lacked Town Hall / Colonial Assembly entries (B21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b21)
- National anthems (Q26) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q26)

## Before rel1 (2026-10-22 to 2026-10-26)

Not published. The first fixes, features and decisions, made before the numbered releases began (98 items):

**Stability & saves**

- Reloading an autosave replays the AI turn (B3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b3)
- Unit cap causes stalemates and lost purchases (B7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b7)
- Ending the turn after burning a native capital crashes mod builds (B18) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b18)
- Mod hooks crash under memory pressure (DANGER popups, garbage prompts) (T1) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t1)
- Measure how much the new-code block can grow (memory budget) (T7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t7)
- Random numbers differed from the original game (B19) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b19)

**REF & independence**

- REF lands ships where troops can't get off (B4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b4)
- Sinking every REF Man-o-War stalls the war (B5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b5)
- REF with no regulars surrenders immediately (B6) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b6)
- Intervention threshold is fixed per difficulty (R20) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r20)
- After the intervention, everyone gets the King's bombard bonus (R56) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r56)
- Tory uprising size is taken from the wrong colony (R78) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r78)

**Combat**

- "They back down if you are 3x stronger" wraps in a byte (A9) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a9)
- AI combat odds ignore easy-level and main-colony modifiers (A10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a10)
- Accurate combat analysis (Q11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q11)
- Fortification and veteran bonuses don't follow the rules shown (R7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r7)
- Bigger navy makes your ships lose more (R9) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r9)
- Whole ship stack sinks when the defender loses (R10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r10)
- Defender selection passes a nation number as a unit number (R57) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r57)
- Damaged artillery is never repaired (R58) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r58)
- Combat-streak RNG (B1) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b1)

**Ships & movement**

- Diagonal moves skip warship slowdown (A2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a2)
- Ships left in an abandoned colony crash the game (B8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b8)
- Passengers hop between ships (E1) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#e1)
- 'Go to Europe' skips a sea-lane move (R5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r5)
- Pacific crossing is no slower than the Atlantic (R6) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r6)
- Man-o-War sees only 1 square (R43) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r43)
- Ship type does not change the voyage to Europe (R41) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r41)

**Natives & missions**

- Hiring a rival against a tribe uses the wrong tribe (A8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a8)
- Refusing natives food corrupts another tribe's record (B16) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b16)
- Remember native village information (Q9) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q9)
- Reparations always take furs and can make them negative (R36) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r36)
- Jesuit pioneer turns back into a missionary when out of tools (R47) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r47)
- Natives can raid a colony after losing the attack (R52) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r52)
- A brave losing to artillery forces the raid through (R53) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r53)
- Jesuits get no heresy bonus (check looks for a Master Cotton Planter) (R62) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r62)
- Every mission in the tribe helps the heresy attacker (R63) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r63)
- Burning a capital clears another tribe's grudges (R64) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r64)
- Native capitals start at ordinary size (R69) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r69)
- "Come visit us" after the peace treaty reads the wrong table (R70) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r70)
- Spain's better treasure odds are ignored (R60) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r60)
- Heresy against a native capital uses the capital flag (4) as a shift count (R82) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r82)

**Trade routes & wagons**

- Creating a 12th trade route breaks the game (B10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#b10)
- Trade routes say why they stop (Q13) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q13)
- Raise the trade-route limit (Q18) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q18)
- Trade routes never unload boycotted goods (R1) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r1)
- Can't set up wagon routes for boycotted goods (R2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r2)
- "Don't sell the same goods twice" compares the wagon number (R66) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r66)

**Colonies & production**

- Pioneer 'pre-charge' (E2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#e2)
- Depleting resources drain together (R14) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r14)
- Non-prime silver yield ignores roads and rivers (R15) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r15)
- Distillery limits not enforced (R16) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r16)
- Carpenter's shop can hold more than 3 workers (R17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r17)
- Hammer and bell overflow is thrown away (R18) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r18)
- Lake fisherman gives misleading 'need docks' message (R34c)
- Colony on pine resource yields no lumber (R34d)
- Schoolhouse lessons go to a random pupil (R44) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r44)
- Major rivers add no extra food (R48) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r48)
- A depleted Silver Deposit mines better than a plain mountain (R50) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r50)
- Clearing a forest gives a flat 20 lumber without a Lumber Mill (R51) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r51)
- Survey: unused building art (Town Hall levels, a Lumber Mill factory) (S2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#s2)
- Inefficient-government warning and penalty round differently (Q23) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q23)
- Raise unit and colony caps (Q17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q17)
- Larger colony work area (unused Town Hall levels) (F12) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f12)
- Capitol as the fourth Town Hall level (F17) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#f17)

**Europe, taxes & the Crown**

- Equipment stripped in Europe sells untaxed (R4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r4)
- Artillery price rises on 'No' (R34a)
- 'Sell Tools' on the docks always pays for 100 tools (R35) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r35)
- Losing the King's frigate reads the tax cut past the price table (R37) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r37)
- The Tea Party good is not random (R38) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r38)
- England's market ages faster (R39) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r39)
- Boycott warning only checks the first hold (Q22) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q22)

**AI & diplomacy**

- "Withdraw from our colonies" demand fires without cause (A6) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a6)
- Independent rival's withdrawal request has its answers swapped (A7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#a7)
- Jan de Witt trade: the foreign colony never loses the goods (R76) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r76)
- Jan de Witt trade: the foreign nation never pays the gold (R81) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r81)

**Interface & information**

- End-of-turn confirmation on by default (Q3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q3)
- Don't swallow keypresses during goto moves (Q4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q4)
- Consistent unit cycling on stacked tiles (Q8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q8)
- Better DOSBox setup (Q21) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q21)
- Colopedia and hint texts that misstate the rules (Q25) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#q25)

**Founding Fathers**

- Henry Hudson does not boost the colony square's furs (R49) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#r49)

**Map generation**

- Second forest band is generated, then thrown away (M4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m4)
- Mountain scatter flattens inland mountains (M5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m5)
- Hill scatter reuses leftover odds (M6) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m6)
- Rows 2-3 from the poles lose hills and rivers (M7) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m7)
- America map turns two islands into lone mountains (M9) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m9)
- Aztec and Tupi share a village site on the America map (M10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#m10)

**Testing**

- Flaky suite tests block promotion (r58, r57, b5follow) (T9) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t9)
- Lost menu clicks still fail suite runs (r35 European Status) (T10) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t10)
- Test DOSBoxes outlive a killed test run (T11) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t11)
- q9 test fails ~1 run in 4 (chief kills the scout) (T12) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t12)
- Test saves start after the introductory popups (T2) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t2)
- Test drivers: state checks at every step, and faster tests (T3) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t3)
- Document every test scenario (T4) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t4)
- Run DOSBox tests in parallel (T5) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t5)
- Keep builds, tests and experiments separate from the master build (T6) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t6)
- Rare mid-game hang: no End of Turn and no unit waiting (T8) [Completed Work](https://claude.ai/artifact/BfKynsMfDVMSf9iejPkpBa#t8)
