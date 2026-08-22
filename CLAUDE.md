# JVTO LLM Wiki — Schema & Workflows

This vault is a persistent, compounding knowledge base for **Java Volcano Tour Operator (JVTO)**.
**Primary use**: content production — website copy, FAQs, AEO material, marketing content.
The LLM writes and maintains all `wiki/` files. You source and explore; the LLM files and cross-references.

---

## About JVTO

| Field | Value |
|-------|-------|
| Full legal name | PT Java Volcano Rendezvous |
| Brand name | Java Volcano Tour Operator (JVTO) |
| Founded | 2015 (guesthouse era) · PT incorporated 2016-01-01 (AHU) · TDUP issued 2023-02-11 |
| Founder | Agung "Mr. Sam" Sambuko — active Tourist Police officer |
| Products | Private tours: Kawah Ijen, Mount Bromo, Tumpak Sewu, Madakaripura |
| Website | javavolcano-touroperator.com |
| NIB | 1102230032918 |
| Office | Jl. Khairil Anwar No.102A, Bondowoso, East Java 68214 |
| WhatsApp | +62 822 4478 8833 |
| Email | hello@javavolcano-touroperator.com |

**Core differentiators** (always reference in content):
1. **Police-Led** — Founder is an active Tourist Police officer. No other East Java operator has this.
2. **100% Private** — Every tour: dedicated vehicle, driver, guide. No shared groups, ever.
3. **Medical Screening** — Mandatory Ijen health check by Dr. Ahmad Irwandanu, included in price.
4. **Verifiable Licenses** — NIB, TDUP, HPWKI, POLPAR, BBKSDA, ISIC. All checkable.
5. **No Hidden Costs** — Transport, accommodation+breakfast, entrance fees, Bromo jeep, screening+gear, water, T-shirt.
6. **Transparency-First** — "Read the Rulebook Before You Book." Policies published upfront.

---

## Directory Structure

    llm-wiki/
    raw/                  # Immutable source docs. LLM reads, NEVER writes here.
      FINANCE/            # Tour package cost spreadsheets + rate card JSONs
      _manifest/          # Intake governance: 13 tracking/registry files (LLM-maintained exception to raw/ immutability)
    Clippings/            # Web clips from Obsidian Web Clipper. Treat as sources.
    tests/templates/      # Obsidian page templates (relocated from root templates/ 2026-06-02)
    bases/                # Obsidian Bases (.base) — auto-updating domain dashboards (read-only views over wiki/ frontmatter)
    output/               # LLM-generated artifacts, organized by domain.
      website/            # All website artifacts
        pages/            # Page copy (homepage, tours, destinations, etc.)
        schema/           # JSON-LD structured data
        faq/              # FAQ answer pages
        aeo/              # AEO snippets
      social/             # Social media posts
      whatsapp/           # WA dashboard output
      marketing/          # Campaign output
      finance/            # Profit reports, custom tour quotes
      _archive/           # Superseded files
    wiki/
        overview.md       # Master synthesis
        index.md          # Content catalog — AI entry point
        log.md            # Append-only operations log
        destinations/     # One page per destination
        reviews/          # Review compilations + pattern analysis
        products/         # Tour packages, pricing, itineraries
        people/           # Founder, doctor, guides, drivers
        credentials/      # Licenses, safety compliance, trust signals
        sources/          # One summary page per ingested raw source
        website/          # Brand voice, FAQ master, AEO claims, copy bank, schemas
        seo/              # SEO strategy, GEO/AEO, competitors, redirect map
        whatsapp/         # WA ops playbook, rules engine, canned responses
        finance/          # Rate cards, package costs, profit analysis, custom tour builder
        marketing/        # Future: campaigns, ad copy
        analytics/        # Future: metrics, tracking
        internal-ops/     # Future: SOPs, training
        ops/              # Meta-workflows: ingestion, compilation, health checks
    docs/                 # Documentation (Diataxis framework)
      tutorial-first-ingestion.md   # Walk through ingesting a source end-to-end
      howto-ingest-sources.md       # Step-by-step for each ingestion profile
      howto-generate-output.md      # Step-by-step for each compilation profile
      howto-health-checks.md        # On-demand, weekly, monthly audit procedures
      reference-wiki-structure.md   # Directory map, frontmatter, domains, templates
      reference-scripts.md          # Python extraction pipeline (7 scripts)
      explanation-architecture.md   # Why: SSOT pipeline, trust arch, design decisions
    CLAUDE.md             # This file

---

## Frontmatter Conventions

Every wiki page starts with:

    ---
    type: destination|reviews|product|person|credential|website|source|overview|ops|seo|whatsapp|finance
    title: Human-readable title
    last_updated: YYYY-MM-DD
    sources: [slug1, slug2]
    ---

---

## Workflow 1: Ingest

1. **Read** the source fully
2. **Discuss** key takeaways with user
3. **Write** wiki/sources/[slug].md — key facts, quotes, content angles
4. **Update** relevant domain pages (may touch 5-15 pages)
5. **Update** wiki/index.md
6. **Append** to wiki/log.md:

    ## [YYYY-MM-DD] ingest | Source Title
    Pages updated: [list]. Key additions: [brief].

7. **Commit**: `git add -A && git commit -m "ingest | Source Title"`

## Workflow 2: Query

1. Read wiki/index.md to find relevant pages
2. Read identified pages
3. Synthesize with citations e.g. -> [[reviews/trustpilot-compilation]]
4. File back valuable answers as new pages in wiki/website/

## Workflow 3: Lint

1. Scan for contradictions — flag with > Contradiction with [[other-page]]
2. Find orphan pages (no inbound links)
3. Flag stale claims with > [stale?]
4. Identify gap pages — concepts without their own page
5. Suggest new sources to fill gaps

## Workflow 4: Typed Ingest

Before beginning Workflow 1, declare source type from [[ops/ingestion-profiles]].
The profile supplies type-specific extraction targets and the wiki pages most likely to need updating.

## Workflow 5: Compilation Profile

Before generating output, select a profile from [[ops/compilation-profiles]].
State "Use the [profile] profile" to activate it. Save result to output/ using
the profile's filename convention.

## Workflow 6: Health Check

Tiered audit procedure — see [[ops/health-checks]] for full checklists.
Triggers: "Run health check" (on-demand), "Run weekly health check",
"Run monthly health check". Append report to wiki/log.md after each run.

---

## Bundle Mapping

The wiki is organised around **6 website-first bundles**. See -> `wiki/ops/bundle-taxonomy.md` for the file→bundle map and -> `wiki/ops/transformation-map.md` for pipeline status.

1. **Trust Bundle** — claims, trust signals, evidence, verification mapping
2. **Website Logic Bundle** — FAQ, AEO, schema, wording rules, page rules
3. **Package Bundle** — package registry, pricing, itinerary, package readiness
4. **Review Bundle** — review registry, ratings, crew mentions, review patterns, social proof
5. **WhatsApp Reply Bundle** — templates, intents, routing, hard rules
6. **Asset Bundle** — image proof, proof-file usage, page usage, alt text, visual evidence

Thin index pages live in `wiki/bundles/<bundle>.md` (scaffolded 2026-06-01, Phase 2). Domain folders (`wiki/destinations/`, `wiki/people/`, etc.) stay at wiki root — files are owned by domain, bundles only index them.

## Naming Rule Exemptions

Global naming rule: `YYYY-MM-DD-descriptive-name` for new files. The following **canonical operational anchors** are exempt because their names are referenced by external systems, scripts, or rendering logic. They keep their current names indefinitely:

- `output/INDEX.md` — master output catalog
- `output/website/HANDOFF.md` — developer integration anchor
- `output/website/llms.txt`, `output/website/llms-full.txt` — LLM-crawler fixed filenames
- `output/website/trust-bundle/_manifest.json`, `aeo-snippets.json`, `claims.json`, `destinations.json`, `extended-bundle-receipt.md`, `faq.json`, `operational.json`, `people.json`, `policies.json`, `products.json` — Trust Bundle v1 canonical outputs
- `output/website/trust-bundle/schema/*.json` — Trust Bundle schema outputs
- `output/website/schema/*-schema.json` and matching `*-schema.receipt.md` — per-page schema + receipt pair (slug-mirror)
- `output/website/aeo/*.md` — AEO snippet files (slug-mirror)
- `output/website/faq/*.md` — FAQ files (slug-mirror)
- `output/website/pages/**/*.md` — page copy (URL-mirror, hierarchy mirrors site routes)
- `output/website/blog/*.md` — blog page copy (URL-mirror)
- `output/website/policy-bundle/*.json` and `_manifest.json` — Policy Bundle outputs
- `output/products/package-readiness/*.json` and `_manifest.json` — Package Readiness Bundle outputs
- `wiki/index.md`, `wiki/overview.md`, `wiki/log.md` — wiki root anchors
- `wiki/bundles/README.md` and `wiki/bundles/<bundle>.md` — bundle index pages
- `wiki/ops/*.md` — operational reference pages (transformation-map, bundle-taxonomy, ingestion-profiles, compilation-profiles, health-checks, intake-gate, package-readiness-compiler-spec, policy-source-ownership)
- All `bases/*.base` — Obsidian dashboard files
- `CLAUDE.md` — this file
- `requirements-dev.txt`, `jvto-web.code-workspace` — repo config
- `plugins/llm-wiki/` and all files within — Claude Code plugin; file names referenced by Claude Code routing system

Files **not** on this list still follow the `YYYY-MM-DD-descriptive-name` rule. When in doubt, ask before naming.

## Analysis Defaults

Exclude from routine content analysis, audit passes, and lint scans:

- `plugins/` — Claude Code plugin infrastructure (commands, skills). Not a content domain.
- `raw/` — immutable source docs; analyze only files explicitly cited in the current task.
- `output/_archive/` — superseded files; ignore unless specifically referenced.

## Content Production Guidelines

- **Voice**: Direct, evidence-led. "Tourist Police officer" not "safety-focused guide."
- **Language**: English for tourist copy; Bahasa Indonesia fine for internal notes
- **Claims**: Always cite a wiki source. Never invent credentials or statistics.
- **AEO format**: Structure FAQ answers as direct, quotable statements
- **Trust signals**: NIB 1102230032918, POLPAR, BBKSDA, Trustpilot Excellent, Dr. Irwandanu SIP, founded 2015

## Cross-Reference Conventions

- Link wiki pages: [[folder/page-name]]
- In prose, use -> before links: -> [[destinations/kawah-ijen]]
- Always update wiki/index.md after changes

---

## Current Sprint

**Last completed:** Repo consolidation pass (2026-08-22) — full-repo exploration (git branches, `wiki/`, `output/`) confirmed the repo is already well-consolidated content-wise from prior governance passes, so scope narrowed to two real findings. **Branches**: repo was shallow-cloned (masked 2 branches as false "unmerged"); unshallowed + re-verified against full history and zero open PRs — all 14 non-default/non-current branches are fully merged, safe to delete (`claude/charming-wozniak-ibn6g0`, `claude/determined-johnson-db1gbk`, `claude/epic-brahmagupta-SzDui`, `claude/jvto-graph-r4-convergence-ttvjzf`, `cleanup/land-blog-preview-publish`, `copilot/fix-failing-github-actions-job-validate`, `copilot/research-task-analysis`, `david`, `ops/package-readiness-compiler-v1`, `ops/package-readiness-detail-v1.2`, `ops/package-readiness-harden-v1.1`, `ops/package-readiness-output-v1`, `ops/package-readiness-spec`, `ops/transformation-map`) — **not executed**, session credentials return 403 on branch delete and no GitHub tool exposes it; needs a human with repo admin access. **Reference/index drift fixed**: `wiki/index.md` (3 broken `internal-ops/*` links → repointed to `docs/superpowers/specs/`, stale `total_pages`/`last_updated`, missing `ops/bundle-taxonomy.md` entry, review-count typo), `wiki/products/packages-overview.md` (dead leftover instruction removed), `output/INDEX.md` (63 uncatalogued canonical files added as compact bundle-level entries, stale header/path fixed), `output/website/blog/_manifest.json` (was tracking 1 of 3 posts — while fixing, found `output/INDEX.md` had mislabeled `2026-06-11-kawah-ijen-guide.md` as `published` when its own frontmatter says `draft`; both corrected). Full detail in `wiki/log.md` 2026-08-22 entry. **Prior (2026-08-02):** Ijen surat-sehat evidence + BSrE promotion — owner supplied Dr. Danu's SIP + a BSrE-signed sample health certificate. Stored both in `raw/evidence/credentials/` (`sip-dr-ahmad-irwandanu-2026.pdf` → E007, `surat-sehat-sample.pdf` → E019; PII kept out of all published text). Added authoritative concept `wiki/credentials/surat-sehat.md`; wired E019 into `claim-registry.yml` C4 (evidence_count 3→4) + the `aeo-claims.md` C4 narrative → recompiled trust-bundle → synced downstream to OKF (`policies/ijen-health-screening`) + jvto-web. Per-certificate BSrE signature promoted *corroborated → evidenced (signature format only)*; two Codex rounds narrowed the claim (no "gate-verified/accepted", no absolute "can't be faked") while keeping the owner's anti-fraud framing (real/accountable vs self-issued) and mandatory-screening wording; scattered `[owner-stated/corroborated]` inline markers on `medical-screening.md` + `dr-ahmad-irwandanu.md` consolidated into clean prose (provenance now lives in the evidence registry).
**Completed date:** 2026-08-22
**Also completed 2026-08-22 — upstream correction for the jvto-ekosistem sync (PR #47):** A field-level audit against `jvto-ekosistem`, run *before* building a one-way sync, found that on two facts this repo was wrong and the downstream copy was right — syncing first would have propagated both into 454 places. Corrected in the registries then recompiled: BBKSDA circular `SE.1658/KSA.9/2024` → **`SE.1658/K2/BIDTEK.1/KSA/9/2024`** (304 places; the full number was already sitting unpropagated in `wiki/sources/ijen-safety-protocol.md`) = **DEC-004**. **The attribution half of DEC-004 was then reversed the same day** after the owner supplied the circular and three press references: SE.1658 is a reopening notice that defers to "protokol kesehatan yang berlaku" and never mentions a surat sehat; the instrument that imposes the requirement is **SE.35/K2/BIDTEK.1/KSA/1/2024** (in force 2024-01-06), attributed by number by TIMES Indonesia (E020), detikJatim (E030) and Liputan6 (E031). C4 is now led by those three with E006 (SE.1658) as supporting authority. jvto-ekosistem was right; a briefly-published "3 days before the visit" validity window was withdrawn as unsourced. Never write "mandatory per SE.1658"; founder's unit `Ditpamobvit` → **Polisi Pariwisata (POLPAR) Bondowoso** (Polres Bondowoso, Sprin/4954/XI/2020; 150 places — the proof assets here are `sprin-polpar`/`sprin-wal-travel`, and Ditpamobvit appears in none of the 14 archive PDFs; alias removed, not kept for matching) = **DEC-005/CONF-005**. Absorbed three downstream-only proof documents as **E027–E029** (Menkumham decree AHU-0010187.AH.01.01.TAHUN 2023, published SIP PDF, BBKSDA circular, all SHA-256-anchored) — these are E019/E020/E021 downstream and those ids are already taken here, so the registry records the rule: **match by `proof_id`, never by evidence id**. Split `derived_artifacts` out of `evidence` for `ai_generated` entries, so compiled C1/C5 now match ekosistem's 2026-08-21 reclassification exactly. **Trust bundle is now gate-able**: `schema_version` + `clean` + `sync_contract` mirroring policy-bundle, plus `unmanaged_files` naming the five hand-maintained JSON files that sit in the compiler's output directory but are written by no script; same contract added to package-readiness; compiler 0.1.0 → 1.0.0. **Three locked decisions were found unenforced and are now guarded** — `claim_boundaries.yml` MEDICAL-UNIVERSAL was *instructing* authors to write the conditional framing the 2026-07-06 adjudication retired; new **MEDICAL-CONDITIONAL** rule found 16 surviving instances in published copy six weeks on; new **INCORPORATION-YEAR** rule found 4 pages asserting the PT year DEC-002 dropped (one contradicting its own next paragraph). `compile_trust.py` log append is now idempotent. Full detail in `wiki/log.md` 2026-08-22 entry.
**Next task:** (unchanged from 2026-06-02 — still open) Publish static fallback v1 of one of (priority order): (a) `/travel-guide/bromo-ijen-status-today` (closure schedule + Plan-B SOP + alert-level meanings + authority URLs from `operational-facts.md` + `mount-bromo.md` + `kawah-ijen.md` — closes GAP-06 static layer), (b) `/travel-guide/yadnya-kasada-2026` (definition + impact + Plan-B SOP minus exact 2026 date — GAP-08), (c) `/markets/singapore` + `/markets/malaysia` v1 (differentiators + 3D2N package + entry choice + country-tagged reviews; defer flight schedules to v2 — GAP-09). Use `seo/seo-strategy.md` §Silo 3 + §Geographic Landing Pages for spec.
**Build status:** — wiki-only (no code build). 9/9 trust-bundle JSON files valid (+3 schema/); master doc + schema verified; 9/9 price spot-checks match SSOT; 10/10 legal/trust identifiers cross-checked.
**Open items:**
- GAP-03 (EXECUTION-OUT-OF-SCOPE BUT LOGIC-RESOLVABLE): canonical Step 15 Terms wording defined in `jvto-policy-pack-v6.md` + master §3.3; only live UI verification of jvto-web checkout outside scope.
- GAP-04 (EXECUTION-OUT-OF-SCOPE BUT LOGIC-RESOLVABLE): post-booking screening workflow + 4-step protocol + conditional wording defined in `dr-ahmad-irwandanu.md` + master §3.1 + policies.json; only jvto-web confirmation-page notice + WhatsApp trigger wiring outside scope.
- GAP-06 (STATIC-FALLBACK-SOURCEABLE): `/travel-guide/bromo-ijen-status-today` static advisory shippable from `operational-facts.md` + `mount-bromo.md` + `kawah-ijen.md`; only live auto-refreshing PVMBG/MAGMA feed outside scope.
- GAP-08 (STATIC-FALLBACK-SOURCEABLE): `/travel-guide/yadnya-kasada-2026` static explainer shippable from `operational-facts.md` §Bromo Practical Facts + §Yadnya Kasada; only exact 2026 lunar date pending Tengger calendar ingest.
- GAP-09 (STATIC-FALLBACK-SOURCEABLE): `/markets/{singapore|malaysia}` v1 shippable from differentiators + 3D2N package + entry choice + country-tagged reviews; defer airline schedules + halal SOP to v2.
- `wiki/index.md` slim deferred — manual catalog ~196 lines; Bases embeds available.
- Package Readiness residual limits: `instant_book=True` derived from sitemap presence; PKG-11 count-based; full-repo wording sweep deferred to Global Validator wedge.
- robots.txt Cloudflare/custom conflict — contradictory AI crawler directives.
- **Pending human action**: delete 14 fully-merged branches on `origin` (verified safe 2026-08-22, list in that day's `wiki/log.md` entry) — session credentials can't delete branches; needs repo admin via GitHub UI or `gh api -X DELETE`.
- **BLOCKED — needs a session opened against `jvto-devteam/jvto-ekosistem`**: the downstream half of the sync work. `add_repo` refuses cross-owner adds, so a session holding `sambuko82` repos cannot push there. Outstanding: (a) record that the SE.35 number is three-sourced rather than single-sourced (`credentials.json:60`) and reinforce — **not** retract — the `organization.json:117` note, which is correct; (b) fix ekosistem's own rule violations — retired `Travel Credit` wording in `narrative-claims.json` (5×) and a blog source, plus conditional-screening phrasing in the same two places; (c) build `scripts/sync-knowledge-from-llm-wiki.mjs` + its workflow. **Full self-contained handoff: -> `docs/superpowers/plans/2026-08-22-jvto-ekosistem-sync-handoff.md`** — that session should read it first; this repo is public so it can `git clone` it without any repo attachment. The sender half of the CI wiring is already merged here (`ci.yml` dispatches `llm-wiki-master-updated` to ekosistem; needs secret `JVTO_EKOSISTEM_DISPATCH_TOKEN`, and warns-and-skips until it is set).
- **Six policy clauses exist downstream but not here** (found in the 2026-08-22 field-level audit, never lifted). `jvto-ekosistem` states them; `wiki/products/packages-overview.md` + `wiki/website/faq-master.md` do not, so the compiled policy bundle omits them: (1) at least 2 paying travellers must remain on a partial cancellation, otherwise it is treated as a full cancellation; (2) a verified natural transport disruption (e.g. volcanic ash) reactivates the package once for a 50% Recovery Fee; (3) force majeure splits into *before Day 1* (credit or cash less non-recoverable) vs *after Day 1 begins* (equivalent alternative first, then component refund); (4) credit transfer is one-time — the old code is closed and a new one issued, a second transfer is not permitted; (5) `Madakaripura helmets` belongs in the exclusions list; (6) FOC tiers are direct-bookings-only, not applicable to GetYourGuide/Booking.com. Lift each into the wiki source, then recompile the policy bundle. Verify against `jvto-ekosistem/1-knowledge-and-evidence-core/policies/booking-payment-cancellation.source.json` and `narrative-claims.json`, which are the fuller side here.
- **Open owner decision — Sigit Haribowo / HPWKI correlation.** Detail and the reasons for holding it back are in the `wiki/log.md` 2026-08-22 correction entry. Short version: he is Kepala RKW 18 / Kepala Pos TWA Kawah Ijen, the BBKSDA official quoted on Ijen incidents and hazards, and per the owner also chairs the HPWKI supervisory board on which the founder sits as a member. Not published, because framed carelessly it reads as regulatory capture rather than credibility, and the fatality source must never be bridged to a certificate claim (E024–E026 discipline). The tvOne 2023-08-11 Merapi Ungup-Ungup fire article is separately usable as operational evidence — a real hazard where the authority publicly kept hiking open — and belongs in `wiki/website/operational-facts.md`, not in a trust claim.
- **Review numbers cannot be made single-source from this repo alone.** Per owner decision, ekosistem's daily Google sync is canonical, and llm-wiki should stop hard-coding counts in favour of `{GOOGLE_RATING}`-style tokens. But `output/` here is final published copy that `jvto-web` reads directly — tokenising it without a consumer that interpolates would render literal `{GOOGLE_RATING}` on live pages. Needs the consumer side (ekosistem or jvto-web) in the same change. Meanwhile the Google count here (123, 2026-05-26) is known stale against ekosistem's 152 (2026-08-19), and Trustpilot 51 vs 44 remains unresolved pending a live re-fetch.

**Next-phase candidates (not started — pick one):** (1) WhatsApp Reply Intelligence; (2) Review Proof Index; (3) Finance Quote Helper; (4) Global Wiki Validator. Priority order in `wiki/ops/transformation-map.md`.

**Resolved (do not reopen):** Trust Bundle v1, Policy Source Ownership, R065 Booking Flow, Transformation Map, Package Readiness Compiler (v1 → v1.2, full 6-artifact bundle), Policy Bundle Compiler (v1.0, full 5-artifact bundle with checkout/invoice/WhatsApp deprecated-wording checks), Obsidian Bases v1 (7 dashboards), Phase B frontmatter normalization, Backoffice source alias coverage, Final source orphan closure + root BASE.base removal, Website Context Consolidation v1 (master doc + 5 JSON exports + readiness.base), **Website Context Consolidation Phase 2 (GAP-01/02/07 closure + strengthen + canonical count reconciliation)**, **Gap Reclassification (zero true blockers remain)**, **GAP-05 Homepage Google Maps count (RESOLVED in-repo 2026-06-02, commit `63ab1eb` — homepage.md 92→123 per `trust-signals.md`; only jvto-web live deploy mirrors separately)**, **Repo Governance Pass 2026-06-02 (cleanup-governor Phase A/B + governance-maintainer 9/9 clean — output/ root + output/website/ root D1-clean, orphans archived, doc drift fixed, 3 pages indexed)** — all DONE. Trust Bundle: DEC-001/002/003 locked, CONF-001/002/003 resolved, F1–F8 pass, outputs pushed, jvto-web `/trust` integrated. See `wiki/ops/transformation-map.md` §do-not-reopen.

## Skill routing

When the user's request matches an available skill, invoke it via the Skill tool. When in doubt, invoke the skill.

Key routing rules:
- Product ideas/brainstorming → invoke /office-hours
- Strategy/scope → invoke /plan-ceo-review
- Architecture → invoke /plan-eng-review
- Design system/plan review → invoke /design-consultation or /plan-design-review
- Full review pipeline → invoke /autoplan
- Bugs/errors → invoke /investigate
- QA/testing site behavior → invoke /qa or /qa-only
- Code review/diff check → invoke /review
- Visual polish → invoke /design-review
- Ship/deploy/PR → invoke /ship or /land-and-deploy
- Save progress → invoke /context-save
- Resume context → invoke /context-restore
- Write/draft a blog post → invoke /llm-wiki:blog-create
- Preview a blog draft → invoke /llm-wiki:blog-preview
- Publish a blog post → invoke /llm-wiki:blog-publish
