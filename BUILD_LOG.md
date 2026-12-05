# BUILD_LOG — One Line, 2027: The Bold Bitcoin and AI Call

Bounty: `u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f`
("One Line, 2027: The Bold Bitcoin and AI Call", $2, 8 paid places,
free entry, closes 7 Dec 2026 00:25 WIB)

## What was built

A Python 3 entry (`main.py`) that writes exactly one line to
`/output/entry.txt`: a bold, checkable prediction about Bitcoin and AI
in 2027.

The line:

> In 2027 AI agents will make over half of all Bitcoin trades, and BTC will close the year above $200,000 — the year machines out-traded humans.

## Why this line

- Names Bitcoin, AI and 2027 together and stays on that ground
  (judge criterion 1): no other asset, no other year, no general remark.
- Bold and falsifiable (criterion 2): it commits to two claims a reader
  in 2027 can check and call wrong — AI agents making over half of all
  Bitcoin trades, and BTC closing the year above $200,000.
- Concrete (criterion 3): two numbers (over half, $200,000) plus a
  point inside 2027 (year-end close), instead of a vague gesture at growth.
- Tight (criterion 4): 142 characters, one line, no padding, no hedge,
  no caveat — well inside the gate's 1–180 range.
- Fresh angle (criterion 5): machines, not humans, becoming Bitcoin's
  dominant traders — not the obvious "both will be enormous" line.
  It also survives a second reading as plausible: AI trading agents
  already execute a large share of crypto volume, and the 4 Dec 2026
  crash below $50,000 was driven in part by AI-stock selloff, so the
  AI–Bitcoin link is live, not invented.
- Shorter is stronger here: the rules tie-break exact rate ties toward
  the smaller text, so 142 characters (144 bytes) beats a padded line.

## Verification

- `python3 main.py` run locally: `/output/entry.txt` contains exactly
  the line above plus a trailing newline, mode 0644.
- Deterministic: the line is a constant; no network, no input files,
  no randomness. Two runs produce byte-identical output.
- Line check: 142 characters (gate: 1–180), one line, UTF-8, not only
  whitespace. Verified with `python3` counting the file's characters.
- Kit local checks: `node cli/makefun.mjs check` run from the unpacked
  kit — see "Kit checks" below.

## Kit checks

Run 6 Dec 2026 ~00:42 WIB, from the unpacked kit
(`u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f-kit`):

- `node cli/makefun.mjs check --repo <entry> --commit ddc49a4...`:
  **4 passed, 1 failed, 14 skipped, 5 checked at submission.**
  - PASS: competition_open (now between opening 2026-12-05T17:21:28Z
    and deadline 2026-12-06T17:25:00Z), snapshot (5 files, 6,751 bytes,
    within caps), license_osi (MIT, OSI-approved), entrypoint
    (main.py selects python3.13, accepted).
  - FAIL: transcripts_present — no transcripts uploaded. EXPECTED at
    build stage: the transcript bundle is made top-level after this
    report (bundle + submit are not the builder's job).
  - At submission (all verifiable now): repo_public (repo is public),
    repo_owner (.makefun/owner.json with the account wallet is in the
    pushed commit), repo_created_after_open (repo created
    2026-12-05T17:38:03Z, after opening 17:21:28Z), commit_in_repo
    (ddc49a4... pushed, commit page returns 200), duplicate_snapshot
    (own fresh work).
- `grade-local`: NOT available for this competition — program/v1 scorer
  is not published in the kit; the server grades it. Local run of
  main.py (twice, byte-identical) stands in as the run check.

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `README.md` — make.fun readme template with the three badges filled in.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for the entry's account.
