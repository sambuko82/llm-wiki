---
type: overview
title: JVTO Master Overview
last_updated: 2026-06-25
sources: [ssot-v6, jvto-homepage-clip]
owner: wiki-llm
stale_after_days: 60
---

# Java Volcano Tour Operator — Master Overview

## Identity

- **Legal name**: PT Java Volcano Rendezvous
- **Brand name**: Java Volcano Tour Operator (JVTO)
- **Entity type**: Perseroan Terbatas (PT) — Indonesian Limited Company
- **Founding (brand)**: 2015 — guesthouse era (Booking.com Ijen Bondowoso Homestay award). PT formalization 2023 (TDUP issued 2023-02-11). **No PT incorporation year is asserted** — the previously-cited 2016-01-01 date has no authoritative AHU incorporation document (only a generic registry search URL), so it is dropped. The legal entity is evidenced by NIB 1102230032918 + AHU-0023020, no year.
- **NIB / TDUP**: 1102230032918 (TDUP issued 2023-02-11)
- **KBLI codes**: 79121 (Travel Agency), 79911 (Tour Operator), 62019, 79120, 79921
- **AHU registry**: https://ahu.go.id/pencarian/perseroan
- **Schema.org type**: TravelAgency

> Founding-date framing (owner-adjudicated 2026-08-03): the timeline has **two eras** — **guesthouse (2015–)**, anchored by the Booking.com Ijen Bondowoso Homestay award (documented in [[credentials/trust-signals]]), and **PT formalization (2023)**, with TDUP issued 2023-02-11. **No PT incorporation year is asserted**: the previously-cited 2016-01-01 date has no authoritative AHU incorporation document (only a generic ahu.go.id registry search URL), so it is dropped. The legal entity is evidenced by NIB 1102230032918 + AHU-0023020 (no year). Schema `foundingDate` = `2015` (brand era), matching jvto-web.

## Address & Contact

- **Office**: Jl. Khairil Anwar No.102 A, Badean, Bondowoso, Jawa Timur 68214, Indonesia
- **Google Maps CID**: 1266403973589689021 → https://www.google.com/maps?cid=1266403973589689021
- **WhatsApp**: +62 822 4478 8833 → https://wa.me/6282244788833
- **Email (primary)**: hello@javavolcano-touroperator.com
- **Email (secondary)**: javavolcanotouroperator@gmail.com
- **Website**: https://javavolcano-touroperator.com/
- **Languages served**: English, Bahasa Indonesia

## Core Thesis

> In a landscape where volcanic nature is uncertain, JVTO sells operational certainty—built on disciplined safety, documented proof, and local execution.

Source: [[sources/ssot-v6]] §2_1.

- **Positioning**: Private police-led operator. Safety discipline + verification proof.
- **Unique mechanism**: Active Tourist Police founder × Ijen health-screening coordination × proof-first trust architecture.
- **Market differentiation**: Not price-competitive. Operationally differentiated through safety discipline and legal/police transparency.

## Nine Canonical Claims (C1–C9)

Trust-graph pillars. Each is owned by a primary page on the public site and proven by SHA-256-verifiable proof items (see [[credentials/legal-licenses]] for hashes).

| ID | Pillar | Primary public-site page |
|---|---|---|
| C1 | Safety-led operations | /why-jvto/community-standards |
| C2 | Private tours (execution control) | /why-jvto/community-standards |
| C3 | All-inclusive clarity | /policy/booking-payment-cancellation |
| C4 | Ijen Health Screening (safety layer) | /travel-guide/ijen-health-screening |
| C5 | Proof-first trust (verification layer) | /verify-jvto |
| C6 | Reviews registry (independent validation) | /why-jvto/reviews |
| C7 | Our Team (personality economy + crew credibility) | /why-jvto/our-team |
| C8 | Partners (HPWKI / INDECON / ISIC) as context | /verify-jvto |
| C9 | Press & Recognition | /verify-jvto/press-recognition |

See [[website/aeo-claims]] for NLP snippets, customer-service replies, and full evidence chains per claim.

## Founder

- **Name**: Agung Sambuko (Mr. Sam) — rank Bripka
- **Title**: Founder & Active Tourist Police Officer
- **Police unit**: Indonesian National Police (Polri) — Ditpamobvit East Java
- **Full unit name**: Direktorat Pengamanan Objek Vital Nasional (Directorate of Vital Object Security)
- **Trust function**: Founder's active police status validates safety claims C1, C2, C4, and underwrites JVTO's police-integration credentials.

See [[people/agung-sambuko]] for the full evidence chain. Full police integration evidence (SPRIN docs, field photos, press): [[credentials/police-integration]].

## Destinations (5)

| Destination | Elevation / Height | Region | Ijen-relevant |
|---|---|---|---|
| [[destinations/kawah-ijen]] | 2,386 m | Banyuwangi / Bondowoso | yes (mandatory health screening for every guest before crater entry) |
| [[destinations/mount-bromo]] | 2,329 m | Probolinggo (Tengger caldera) | no |
| [[destinations/tumpak-sewu]] | ~120 m (waterfall) | Lumajang | no |
| [[destinations/madakaripura]] | tallest in Java; height under reconciliation | Probolinggo | no |
| [[destinations/papuma-beach]] | sea-level | Jember | no (coastal supporting destination) |

## Packages (16 total)

- **12 from Surabaya** + **4 from Bali origin** = **16 live tour pages**
- Surabaya 12: 11 standard + 1 specialty (`taman-safari-prigen-bromo-madakaripura-3d2n`). Confirmed by [[sources/sitemap-2026-05]] (resolved 2026-05-12).
- Durations: 1D1N → 6D5N
- All packages: private vehicle, dedicated guide & driver, full inclusions per [[products/packages-overview]]
- 12 packages include Ijen; every guest must pass a mandatory health screening before crater entry per [[credentials/medical-screening]] (protocol, doctor, facilities), with BBKSDA SE.1658/K2/BIDTEK.1/KSA/9/2024 cited as the supporting authority

See [[products/packages-overview]] for full list.

## Aggregate Rating (verified 2026-05-18 via Playwright)

- **Primary platform**: Trustpilot — **4.8 / 5** from **51 reviews**
- **Profile**: https://trustpilot.com/review/javavolcano-touroperator.com
- **Schema status**: AggregateRating ACTIVE on Organization schema. Individual Review schema DEFERRED.

> Stale-value note (SSOT §8_5_1): Prior version v4.0 used `4.9 / 112 reviews`. Corrected to `4.8 / 47` in v6.0. Any cached page copy showing `4.9` or `112` is stale. 18 `page copy.tsx` backup files in the Next.js codebase still carry stale values — open issue CB-1.

Cross-platform sameAs URLs: Trustpilot, Tripadvisor, Google Maps CID, GetYourGuide. See [[reviews/trustpilot-compilation]].

## Trust Signals (proof-first architecture)

24 proof items across 9 categories with SHA-256 hashes on file for: NIB, TDUP, SPRIN Polpar, SPRIN Wal Travel, BBKSDA SE.1658/K2/BIDTEK.1/KSA/9/2024, Dr. Irwandanu SIP, HPWKI approval, Booking.com 2015 award. See [[credentials/legal-licenses]] and [[credentials/trust-signals]].

## Voice Invariants — Critical

Forbidden phrases:

- ❌ "Blue Fire guaranteed"
- ❌ "100% Blue Fire visible"
- ❌ "JVTO provides police escort" (without conditional context)
- ❌ conditional Ijen-screening framing ("can require", "when access rules require", "thresholds apply", "when required") — screening is mandatory for every guest

Approved language for Ijen content:

- ✅ "A health certificate is mandatory for every guest before Kawah Ijen crater entry, per BBKSDA SE.1658/K2/BIDTEK.1/KSA/9/2024"
- ✅ "Every guest is screened before crater entry; JVTO coordinates the clinic workflow and includes it in the price"
- ✅ "Blue Fire is a natural phenomenon subject to weather and gas activity"
- ✅ "Gas masks provided by JVTO"

**Price format**: `IDR X,XXX,XXX/person` — Rupiah only, comma thousand separators. No USD/EUR.

> Ijen health screening (owner-adjudicated 2026-07-06, re-locked 2026-08-03): **mandatory for every guest** before Kawah Ijen crater entry — coordinated by JVTO with Dr. Ahmad Irwandanu and included in the price, matching CLAUDE.md "Core differentiators" line 3. BBKSDA SE.1658/K2/BIDTEK.1/KSA/9/2024 is cited as **supporting authority, not a conditional trigger**; no "can require / when access rules require / thresholds apply" framing. See [[website/brand-voice]] and [[credentials/medical-screening]] for the canonical voice rules.

## Crew

- **Total**: 14 members (7 guides + 7 drivers) per [[sources/db-export-2026-05]] — 11 KTA-confirmed + 3 DB-confirmed drivers (Yusuf, Dika, Pras)
- **All KTA-credentialed**: 2024 issuance, KTA-G/D-2024-001 → -011
- **5 confirmed HPWKI KTA-holders** (Ijen specialist competence)
- **English-speaking guides on all tours**

Named individuals from review quotes (soft data — not cross-referenced to KTA codes): Anjas, Ahboy/Boy, Taufik, Gufron, Kiki, Rendi, Fredy (guides); Holili, Yandi, Joyo/Goyo, Dika, Johan, Nur (drivers). See [[reviews/trustpilot-compilation]].

> Resolved (2026-05-12, [[sources/db-export-2026-05]]): §4_2 recorded 11 (7+4); §13 claimed 14 (7+7). DB export confirmed **14 total — 7 guides + 7 drivers**. Canonical is now **14**. See [[people/crew-registry]].

## Partnerships (institutional context)

- **HPWKI** — Himpunan Pelaku Wisata Khusus Ijen (Ijen specialist association, AHU-verified)
- **INDECON** — Indonesian Ecotourism Network (live member: https://www.indecon.id/spotlight-networks/java-volcano-tour-operator)
- **ISIC** — Official provider, ID 259268 (https://www.isic.org/discounts/?providerId=259268)

See [[credentials/trust-signals]].

## Press Recognition (third-party context)

- **Detik.com** (2021-03-14) — Tourist Police article
- **Radar Jember / Jawa Pos** (2021-03-24) — Polpar + Ijen Geopark
- **Radar Jember / Jawa Pos** (2021-05-27) — Tourist Police role coverage
- **BBKSDA Jatim** (2024-05-24) — Ijen guide training coverage
- **Stefan Loose Reiseführer Indonesien: mit Reiseatlas** (ISBN-10 3770167651 · ISBN-13 9783770167654, p. 287) — identifies Agung Sambuko in connection with Ijen Bondowoso Homestay (independent historical reference)

See [[credentials/press-coverage]] for full analysis (entity linking, content angles, AEO snippets). Summary also in [[credentials/trust-signals]].

## Standard Inclusions (all packages)

Transport (private vehicle + driver), accommodation with breakfast, English-speaking guide, entrance fees, water, parking, fuel, road tolls, gas masks on Ijen routes, Bromo jeep on Bromo-inclusive routes, mandatory health screening on Ijen routes (every guest, before crater entry).

Standard exclusions: international flights, travel insurance, personal trekking gear, alcohol, optional extras, guest-side medical expenses, tips.

See [[products/packages-overview]] §inclusions for full lists.

## Booking & Cancellation Headlines

- **Deposit**: 20% standard. Close-departure (Day 1 within 14 days) may require up to 100%.
- **Card balance**: ≤5 days before Day 1.
- **Bank wire balance**: ≤3 days before Day 1.
- **Cancellation cutoff**: 48 hours before Day 1.
  - At least 48h: 100% of eligible value → Lifetime Package Credit (locked to the same package, original pax and price; non-expiring; not cash; transferable once).
  - Less than 48h: fully forfeited, no credit.

See [[products/packages-overview]] for full rules.

## Content Priorities (handoff signals)

1. **Police-led safety** as headline differentiator → [[website/aeo-claims]] (C1, C7)
2. **Ijen health-screening coordination** uniqueness, mandatory for every guest → [[website/faq-master]] (C4)
3. **All-inclusive vs hidden costs** transparency → [[website/brand-voice]] (C3)
4. **Crew credibility** — KTA + named individuals from reviews → [[reviews/trustpilot-compilation]] (C7)
5. **Verifiable proof** — SHA-256 hashes, live registry URLs → [[credentials/legal-licenses]] (C5)

## Open Issues (tracked at SSOT §8_3)

12 open governance items including: GovernmentPermit schema validation pending, page-copy backup file cleanup (18 files), individual Review schema deferred, deeper Ijen health fields in schema deferred. Tracked in [[sources/ssot-v6]] §8.

---

For canonical structured data: [[sources/ssot-v6]]. For rendered tone exemplars: [[sources/jvto-homepage-clip]]. This page synthesizes both.
