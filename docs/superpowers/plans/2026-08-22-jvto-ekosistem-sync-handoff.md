# jvto-ekosistem Sync — Handoff

> **For agentic workers:** this plan is executed from a session opened against
> `jvto-devteam/jvto-ekosistem`, **not** from `llm-wiki`. Steps use checkbox
> (`- [ ]`) syntax for tracking. Read the whole "Do not redo" section before
> touching anything — most of the discovery is already finished.

**Goal:** replace `jvto-ekosistem`'s hand-copied duplicates of this repo's
trust/evidence data with a gated, one-way, idempotent sync, and fix the data
errors that a sync would otherwise carry forward.

**Why a second session:** the tooling refuses to mix repository owners in one
session, in both directions. A session holding `sambuko82/llm-wiki` cannot push
to `jvto-devteam/*`, and a session holding `jvto-devteam/*` cannot push here.
The producer side is finished and merged from this repo; the consumer side has
to be built there.

---

## 0. Hard prerequisite — check this before writing any code

**`llm-wiki` PR #47 must be merged first.** It carries the corrected facts *and*
the manifest gate the sync depends on. Until it lands, `master` still serves the
old data.

```bash
git clone --depth 1 https://github.com/sambuko82/llm-wiki   # public, no auth needed
python -c "import json;m=json.load(open('llm-wiki/output/website/trust-bundle/_manifest.json'));print(m.get('schema_version'), m.get('clean'))"
# must print: trust-bundle/v1.0 True
```

If `schema_version` is absent, #47 is not merged. **Stop.** Do not relax the gate
to make the sync run — that is the one mistake that turns this whole exercise
into a regression. At the time of writing, unmerged `master` still carries the
malformed circular number in 113 files and `Ditpamobvit` in 46.

---

## 1. Do not redo — this is already established

A field-level audit of both repos is finished. Treat the following as settled
facts, not as things to re-investigate:

**Two facts were wrong upstream and right downstream, and are now fixed upstream:**

| Fact | Was, in llm-wiki | Now |
|---|---|---|
| BBKSDA circular number | `SE.1658/KSA.9/2024` (304 places, malformed — missing the `K2/BIDTEK.1` segment) | **`SE.1658/K2/BIDTEK.1/KSA/9/2024`** — DEC-004 |
| What SE.1658 authorises | "regulatory basis for health screening" | **supporting authority only** — DEC-004 as revised |
| Founder's police unit | `Ditpamobvit` (150 places, supported by no document) | **Polisi Pariwisata (POLPAR) Bondowoso**, Polres Bondowoso, Sprin/4954/XI/2020 — DEC-005 / CONF-005 |

> ### ⚠️ Reversal — read this before touching any SE.35 reference
>
> An earlier version of this plan told you to repoint ekosistem's ~45
> `SE.35/K2/BIDTEK.1/KSA/1/2024` references to SE.1658. **That instruction was wrong.
> Do not carry it out.**
>
> Reading SE.1658 settled it. The circular is titled "Pembukaan Kawasan Taman Wisata
> Alam (TWA) Kawah Ijen"; it reopens the area from 2024-09-08 and its conditions are
> basic climbing safety equipment, online ticketing, and compliance with "protokol
> kesehatan yang berlaku" — a protocol it defers to without stating. It never mentions
> a surat keterangan sehat.
>
> The protocol it defers to is **SE.35/K2/BIDTEK.1/KSA/1/2024**, in force since the
> 2024-01-06 reopening. Three independent outlets attribute the requirement to it by
> number: TIMES Indonesia, detikJatim (which publishes all six requirements verbatim and
> quotes the Kepala Seksi Konservasi BKSDA Wilayah V Banyuwangi), and Liputan6 (quoting
> the Kepala Pos TWA Kawah Ijen). **jvto-ekosistem's SE.35 attribution was correct all
> along.** Its only error is recording the number as single-sourced; it is three-sourced.
>
> Upstream now reflects this: C4 is led by E020/E030/E031, with E006 (SE.1658) as
> supporting authority. **Ekosistem's SE.35 references need no change.**
>
> Also withdrawn: a briefly-published "certificate issued no more than 3 days before the
> visit" validity window, taken from the Ministry of Forestry portal's English page. The
> owner confirms no such window applies under the current rules, the current Indonesian
> booking page states no requirements at all, and none of the three outlets reports a
> validity period. **Never publish a validity window for the surat sehat without a
> source that states one.**

**Also already done upstream:** three downstream-only proof documents absorbed as
**E027–E029**; `derived_artifacts` split out of `evidence` for `ai_generated`
entries so compiled C1/C5 match ekosistem's 2026-08-21 reclassification; the
trust bundle given `schema_version` + `clean` + `sync_contract`; the same
contract added to package-readiness; `MEDICAL-CONDITIONAL` and
`INCORPORATION-YEAR` linter rules added, which found and fixed 20 published
copy violations of decisions that were locked but unenforced.

**The evidence-id collision — do not merge by id.** Ekosistem's `E019`/`E020`/
`E021` are *different documents* from llm-wiki's entries with those ids
(`E019` upstream is the surat sehat sample under C4; `E020`–`E026` are Ijen press
evidence). Upstream they are **E027/E028/E029**. `raw/_manifest/evidence-registry.yml`
records the mapping. **Match by `proof_id`, never by evidence id.**

---

## 1b. How to work — including the mistakes made producing this

These are not generic good manners. Each one is either a rule that made the
upstream half work, or a specific error made while doing it. The errors are
recorded because they are cheap to repeat.

### Errors made in the session that produced this plan

- **A bulk `sed` clobbered the note explaining what it was replacing.** After
  replacing `Ditpamobvit` → `POLPAR Bondowoso` repo-wide, the correction note
  reading *"this page previously named the unit Ditpamobvit"* had become *"previously
  named the unit POLPAR Bondowoso"* — self-refuting nonsense. **Do bulk replacements
  before writing any prose that quotes the old value**, or exclude the files you just
  authored. The same trap is waiting in this repo: several source files quote the
  retired phrasing in order to ban it.
- **A `sed` left the gloss behind.** The same pass replaced the name but not its
  expansion, producing *"POLPAR Bondowoso (Direktorat Pengamanan Objek Vital)"* in
  nine files — reintroducing the exact institution the correction removed. A review
  bot caught it, not the author. **After a terminology change, grep for the
  *explanation* of the old term, not just the term.**
- **A recommendation was made from subagent summaries instead of primary files, and
  it was wrong.** An architecture proposal claimed the downstream repo lacked
  validators and CI; it had both. **Read the primary source before asserting
  anything about it**, especially when the assertion is what a decision rests on.
- **A change was proposed without tracing it to its consumer.** Tokenising review
  numbers upstream would have rendered a literal `{GOOGLE_RATING}` on live pages,
  because that repo's `output/` is final copy with no interpolation step. **Follow a
  change to whoever reads it before proposing it.**
- **A loose regex produced a wrong finding.** A staleness sweep matched dates it was
  not meant to and briefly implied ~180 files were stale. **Validate a query against
  a known case before reporting from it.**

### Rules that made the upstream half work

- **Fix at the source layer, then regenerate.** Never patch a generated file. In this
  repo `render:web-content` deletes and rewrites its outputs, so a hand-patch is not
  merely bad practice — it is erased.
- **When you find a class of bug, add the guard, then fix the instances.** Two locked
  decisions had drifted back into published copy for six weeks because nothing checked
  them. Adding two linter rules turned "find them by hand" into "the linter lists
  them" — and stops the next regression. Whack-a-mole leaves the hole open.
- **Separate a historical record from a current assertion.** A dated log entry or an
  archived snapshot that contains a since-corrected fact is *correct as a record* and
  must not be rewritten. A page asserting that fact today is wrong and must be. Getting
  this backwards either destroys the audit trail or leaves live errors standing.
- **Test the gate negatively.** A gate only proven on the happy path is not proven. Feed
  it a bad manifest and confirm it refuses and writes nothing.
- **Prove idempotence by running twice.** Byte-identical second run, or the nightly job
  will commit noise forever.
- **Treat review-bot findings as bug reports.** Every one of the nine raised on the
  upstream PR was real, and chasing them surfaced the systemic cause behind them.
  Verify each, then fix or say precisely why not.

### Decide vs ask

Decide yourself: file layout, naming, which idiom to copy, test structure, commit
granularity, how to word a fix. Do not hold the work for permission on these.

Ask the owner: anything about a fact in the world (which document is authoritative,
what a review count actually is), anything that changes a published claim's meaning,
and anything irreversible. When two sources disagree on a fact, present both with
their evidence and let the owner adjudicate — do not pick the more convenient one.

### Challenge the instruction when the evidence disagrees with it

Being told what to do is not the same as being told what is true. If the repo
contradicts the instruction, say so **before** propagating it — an owner decision
executed across 300 files is expensive to reverse, and the person giving it is
relying on you to have looked.

This is not licence to stall or to relitigate settled calls. The bar is evidence:
name the file and line that disagrees, state what it says, and propose the check
that would settle it. Then do what is decided.

**A worked example, from this plan — including how it ended.** The owner adjudicated
on 2026-08-22 that the Ijen health-certificate requirement rests on
`SE.1658/K2/BIDTEK.1/KSA/9/2024`, overruling the downstream position that it rests on
SE.35. The number-format half was sound. The *attribution* half was not pushed back on
at the time, and should have been, because the downstream repo had already written down
why it disagreed — and it turned out to be right.

What the arc actually looked like:

1. The instruction was accepted without reading the circular, and propagated to 304
   places. **Mistake one: acting on an adjudication about a document nobody had opened.**
2. The disagreement was then raised, but the evidence assembled for it pointed at the
   Ministry of Forestry portal — including a "issued no more than 3 days before the
   visit" window quoted from a *secondary record* rather than checked against the page.
   **Mistake two: correcting one unverified claim with another.**
3. The owner supplied the circular itself and three press references. SE.1658 turned out
   to be a reopening notice that defers to "protokol kesehatan yang berlaku"; SE.35 is
   the instrument that introduced the requirement, attributed to it by number by three
   independent outlets; and no source anywhere states a validity window.

Both the original instruction and the pushback were wrong, in opposite directions, and
the downstream repo was right the whole time. The cost was two rounds of propagation
across hundreds of files.

The lesson is not "push back more". It is **open the primary document before asserting
anything that rests on it** — an adjudication, a correction, or a correction to a
correction. Where a document cannot be opened, say that plainly instead of substituting
the nearest quotable thing.

### Say what is actually true

If something is blocked, say so with the reason and what would unblock it. If a check
was skipped, say it was skipped. If you are unsure whether a change is safe, say that
instead of shipping it and hoping. A confident wrong answer here costs more than a
slow one: these files are legal and medical claims that get published.

---

## 2. PR 1 — data corrections (ship this first, on its own)

Small, reviewable, independently mergeable. Do not mix the sync engine into it.

### Know the pipeline before you edit anything

- `npm run render:web-content` reads **only** `*.source.json` from 12 directories,
  and it **deletes then rewrites** every `*.website-output.json`,
  `*.schema-output.json`, the knowledge feed, and `5-experience-engine/manifests/*`.
  A hand-patch to any of those is guaranteed to be wiped.
- `public/llms.txt` comes from a **separate** command, `npm run render:llms`, and it
  consumes the feed produced by the previous step — so **`render:web-content` must
  run first**. The file's own header says not to hand-edit it.
- Hand-authored and rendered by nothing: `organization.json`, `credentials.json`,
  `narrative-claims.json`, `destination-knowledge/*.json` + `*.content.json`,
  `tour-products/*.product-contract.json`, `4-operations-core/**`, `faqs/*.json`.
- **Legacy pre-migration mirrors** — `health-and-safety-rules/*.md`,
  `narrative-claims/why-jvto-pages/*.json`, `faqs/*.json`,
  `stable-operational-guidance/**` — are one-time migration inputs. Nothing reads
  them at render time; they are stale duplicates of the `.source.json` that ships.
  Fix them for consistency or propose deleting them, but never mistake one for the
  live copy.
- Several source files **store the same prose twice** (a `body_md` block and a
  structured block). `blog/why-not-unlicensed-ijen-operator.source.json` does this
  for both the SE.35 and the Travel Credit strings. Edit both copies.

### The work

- [ ] **Leave every `SE.35/K2/BIDTEK.1/KSA/1/2024` reference exactly as it is.**
      All ~45 of them are correct. See the reversal notice in §1. The only SE.35 work
      is the two corrections below, both of which *strengthen* the existing attribution
      rather than change it.
- [ ] **Record that the SE.35 number is corroborated, not single-sourced.**
      `credentials-and-public-evidence/credentials.json:60` says *"the CIRCULAR NUMBER
      is single-sourced: only TIMES Indonesia prints 'SE.35/K2/BIDTEK.1/KSA/1/2024'"*.
      That is no longer true. Two further outlets print the same number:
      detikJatim 2024-01-05 (`.../d-7126577/mau-wisata-ke-ijen-banyuwangi-simak-6-syarat-ini`,
      all six requirements verbatim, quoting Dwi Putro Sugiarto, Kepala Seksi Konservasi
      BKSDA Wilayah V Banyuwangi) and Liputan6 2024-01-06
      (`.../5498183/kawah-ijen-kembali-dibuka-untuk-wisatawan-usai-ditutup-tiga-hari`,
      quoting Sigit Hariwibowo, Kepala Pos TWA Kawah Ijen). Upstream holds these as
      E030 and E031. The record's own caveat about the *document* not being held still
      stands and must stay — the number is corroborated; the circular itself is not on file.
- [ ] **Keep the `organization.json` note, and reinforce it.** Key path
      `$.hasCredential[5]._comment` (line ~117) says SE.1658 reopens the crater and
      does not itself state the health-certificate requirement. **That is correct** —
      an earlier version of this plan told you to retract it, which was wrong. Add the
      corroboration above so the next reader does not re-litigate it, and drop nothing.
- [ ] **Retire "Travel Credit" / "Lifetime Travel Credit"** → **Lifetime Package
      Credit**. 14 occurrences in 8 live files. `narrative-claims.json` POL-BPC-07
      (two on one line), 08, 09 (both `pillar` and `core_claim` — the `pillar` string
      is what renders `llms.txt:60`), 11;
      `blog/why-not-unlicensed-ijen-operator.source.json` lines 43 and 143 (the
      duplicate-prose pair); `home/index.source.json` lines 179 and 199;
      `tour-products/tours__from-surabaya__tumpak-sewu-bromo-3d2n.product-contract.json:510`.
      Ekosistem's own `policies/booking-payment-cancellation.source.json` already
      uses the correct term — the repo contradicts itself and the policies cluster
      is the correct side.
- [ ] **Remove conditional Ijen-screening framing** (retired 2026-07-06; mandatory
      for every guest). Beyond POL-IE-01 and `blog/kawah-ijen-guide.source.json`:
      `narrative-claims.json` C4 `mechanism[0]` *"(where required)"*,
      `nlp_variants.short[0]` and `cs_reply[0]` *"(when required)"* — note the
      already-correct sibling at `trust-claims.json:181` says "the mandatory health
      screening"; use it as the model. Also `home/index.source.json:143`
      *"when applicable"* and `:191` *"When BBKSDA access rules require it"*,
      `travel-guide/index.source.json:227`, `why-jvto/our-team.source.json:288`,
      and the worst one, `destination-knowledge/ijen-crater.content.json:3691`,
      which packs *"can require"*, *"when"* and *"thresholds apply"* into one
      sentence and invents a "thresholds" concept that does not exist.
      `4-operations-core/trip-readiness/readiness-signals.json:12` says *"where
      relevant"* — that one genuinely distinguishes Ijen from non-Ijen routes, so
      raise it rather than changing it unilaterally.
- [ ] **Re-render in order**: `npm run render:web-content`, then `npm run render:llms`.
      Never the other way round.
- [ ] `npm run validate:schema` and `npm run test:schema`. Commit, push, open PR 1.

---

## 3. PR 2 — the sync engine

### Read these before writing a line

The session running this plan can reach `jvto-devteam/jvto-web`, which **already
solves this exact problem twice**. Do not reinvent it:

- `jvto-web/scripts/sync-package-readiness.mjs` (`npm run sync:packages`)
- `jvto-web/scripts/sync-policy-bundle.mjs` (`npm run sync:policy-bundle`)
- `llm-wiki/output/website/policy-bundle/JVTO_WEB_SYNC_HANDOFF.md` — the written
  gate contract those scripts implement

And in the target repo itself, the idiom to copy:

- `scripts/sync-booking-data.mjs` — **Idiom A**: an exported
  `runSync({dryRun, now, archiveRoot, ...injectedFetchers})` with every I/O
  dependency injectable so tests can stub it, paths built from `archiveRoot`
  (never `__dirname`), a main-module guard at the bottom, and `throw` rather than
  `process.exit`.
- `scripts/lib/booking-sync/manifest.mjs` — `canonicalize` + sha256 hashing and
  `diffManifest`, all pure, zero I/O.
- `scripts/test/booking-sync/manifest.test.mjs` — `node:assert/strict`, no runner,
  inline fixtures, tmpdir + full-tree byte snapshot for integration.

### Structure

```
scripts/sync-knowledge-from-llm-wiki.mjs      # exports runSync(...)
scripts/lib/llm-wiki-sync/gate.mjs            # pure: readManifest, gateBundle, diffBundle
scripts/lib/llm-wiki-sync/read.mjs            # injectable read layer
scripts/lib/llm-wiki-sync/generators/*.mjs    # snapshot -> core files
scripts/test/llm-wiki-sync/*.test.mjs
```

### Two layers, not one

Mirror the existing `booking-overview.raw.json` → 24 generators pattern:

1. **Sync** writes a raw snapshot to `archive/llm-wiki-snapshot/`, alongside
   `archive/jvto-web-main-snapshot/`, whose README already describes that role as
   *"source evidence, not a competing operating core"*.
2. **Generators** read the snapshot and write the core files.

This is not ceremony. Layer 1 gives an honest diff and a rollback point; layer 2
gives per-file transformations that can be unit-tested.

### Generators compose, they do not copy

`trust-claims.json` downstream is **not** a copy of `claims.json` upstream. It is a
composition of three upstream files — `claims.json` + `aeo-snippets.json` +
`faq.json` — plus rating tokens. A whole-file overwrite deletes the
`aeoSnippets[]` and `faq[]` blocks. The generator assembles it.

### Gate order — all of it runs under `--dry-run` too

1. `_manifest.json` exists
2. `schema_version` matches exactly — `trust-bundle/v1.0`,
   `package-readiness/v1.3`, `policy-bundle/v2.0`
3. `clean === true`
4. every `sync_contract.required_files` present on disk
5. `gap-report.json.summary.errors === 0` for bundles that have one
6. a mass-change guard in the spirit of `MASS_REMOVAL_THRESHOLD = 0.3` in
   `sync-booking-data.mjs`

Every failure is `throw new Error(...)` naming the likely upstream cause. The
script never touches git — committing is the workflow's job.

**Do not sync the files listed under `unmanaged_files` in the trust manifest.**
Five JSON files and a receipt sit in that output directory but are written by no
script and covered by neither the validation nor the hashes.

### Never overwrite these

A naive overwrite destroys real work. Preserve, in `people.json`:
`publicFieldAllowlist`, `doNotPublish`, `crew.unpublished` (with
`rendered:false`), the `reviewCorrelation` block, and the doctor's
`claimBoundary`. The file has three sources — llm-wiki, OKF
(`OKF curation/approved/people.yaml`), and Google review correlation — and the
generator may only write the fields that genuinely come from llm-wiki.

**Crew review counts: do not merge in either direction.** The two sides count on
different bases (downstream is Google-only and alias-reconciled; `fredi` differs
by 12, `joyo` by −15). Report the deltas; let a human settle the basis.

### Normalise before diffing

`narrative-claims.json` C7/C9 differ from upstream only by a curly apostrophe
(U+2019) and a non-breaking hyphen (U+2011). Without normalisation these two
invisible characters produce a phantom diff on **every** run.

### package.json

`sync:llm-wiki`, `sync:llm-wiki:dry-run`, `test:llm-wiki-sync`. Each new test file
must be appended by hand to the `&&` chain — that is the repo's convention.

### Workflow

`.github/workflows/sync-knowledge-from-llm-wiki.yml`, modelled on
`sync-google-reviews.yml`:

- `repository_dispatch: types: [llm-wiki-master-updated]` — **the sender already
  exists**: `llm-wiki/.github/workflows/ci.yml` dispatches this event on every
  push to `master` that passes validation. It needs the secret
  `JVTO_EKOSISTEM_DISPATCH_TOKEN` set in `llm-wiki`; until then it warns and skips.
- plus a daily `schedule` and `workflow_dispatch`
- `concurrency: {group: llm-wiki-sync, cancel-in-progress: false}`,
  `permissions: {contents: write}`
- check out llm-wiki as a sibling — public, so `github.token` is enough:
  ```yaml
  - uses: actions/checkout@v4
    with: {repository: sambuko82/llm-wiki, ref: master, path: ../llm-wiki}
  ```
- steps: **test → sync → `validate:schema` → commit-if-changed**, using the
  commit block verbatim from `sync-booking-data.yml`
- **add the write paths to `deploy-vps.yml`'s `paths-ignore` *and* to the `case`
  allowlist in its `Classify deployment mode` step.** Miss either and every sync
  triggers a full VPS deploy that can cancel a legitimate one in flight.

---

## 4. Verification

Per stage, not once at the end.

```bash
npm run test:llm-wiki-sync
npm run sync:llm-wiki:dry-run
git status --porcelain          # MUST be empty after a dry run
npm run sync:llm-wiki
npm run validate:schema         # 0 violations
npm run sync:llm-wiki           # second run MUST be a no-op, tree byte-identical
```

The second-run-is-a-no-op check is the important one: it proves the sync is
deterministic and will not commit noise every night.

**Test the gate negatively, not just the happy path.** Copy a manifest, set
`clean: false`, and confirm the sync refuses and writes zero bytes. Repeat with a
wrong `schema_version`, and with one `required_files` entry removed.

**Known gap you cannot lean on.** llm-wiki's `verify_claims.py` scans only `.md`
and `.txt` (`DEFAULT_SCAN_GLOBS` in that file). JSON payloads — schema output,
bundle JSON — are not linted at all, which is exactly how a
`health_screening.conditional: true` flag survived next to `required: true` until
a review caught it. Since most of what you are editing downstream *is* JSON,
check it by reading, not by trusting a green linter.

**Anti-regression check after the first real sync.** Confirm these still exist
downstream: `E019`/`E020`/`E021` (the downstream ids — the sync must not renumber
them), `derived_artifacts[]`, the `aeoSnippets[]` and `faq[]` blocks,
`publicFieldAllowlist`, `crew.unpublished`, `reviewCorrelation`. And confirm
`Ditpamobvit` and `SE.1658/KSA.9/2024` have **not** reappeared.

---

## 5. Out of scope

- **`jvto-web`** — separate repo, own deploy pipeline, needs its own approval. The
  llm-wiki manifest changes are purely additive, so jvto-web keeps working unchanged.
- **Review-number tokenisation.** The owner decision makes ekosistem's daily Google
  sync canonical, with llm-wiki carrying `{GOOGLE_RATING}`-style tokens instead of
  counts. Do not apply this half: `output/` in llm-wiki is final published copy that
  jvto-web reads directly, so tokenising without a consumer that interpolates would
  render a literal `{GOOGLE_RATING}` on live pages. Two number conflicts remain open
  — Google 123 (2026-05-26, llm-wiki) vs 152 (2026-08-19, ekosistem), and Trustpilot
  51 vs 44 with no live source on either side.
- **Moving trust ownership to ekosistem** — decided against. llm-wiki stays canonical
  for trust/evidence; ekosistem's copies become generated artifacts.
- **OKF** (`knowledge-catalog-jvto-bootstrap`) — a separate one-way manual curation
  path, deliberately snapshot-based. Unaffected.
