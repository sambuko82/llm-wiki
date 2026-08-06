---
type: credential
title: Surat Sehat — JVTO Ijen Health-Screening Certificate (BSrE-signed)
last_updated: 2026-08-01
sources: [2026-08-01-ijen-screening-owner-brief, ssot-v6]
health_wording_mode: mandatory
claims_supported: [C4]
owner: wiki-llm
stale_after_days: 60
---

# Surat Sehat — the Ijen health-screening certificate

The **surat sehat** (surat keterangan sehat) is the health-clearance certificate every guest must hold before crater access at Kawah Ijen — a health certificate is **mandatory for every guest** before Ijen crater entry, per BBKSDA SE.1658/KSA.9/2024. This page is the single source of truth for the **document itself**: what it is, how it is signed, and why it is verifiable. The screening protocol, personnel, and partner facilities live in -> [[credentials/medical-screening]]; the licensed doctor behind it in -> [[people/dr-ahmad-irwandanu]].

## What the document is

- A bilingual (Indonesian / English) **FORMULIR SKRINING KESEHATAN / Health Screening Form**, issued as the output of JVTO's Ijen pre-hike screening.
- It records the guest's identity and screening result: name and age, measured vitals (blood pressure, oxygen saturation / SpO₂), and the fitness assessment.
- It is issued under **SIP-licensed medical supervision** (Dr. Ahmad Irwandanu — SIP No. 503.446/664/DRU/4/430.9.13/2026; STR QN00001073380217 valid to 2031-01-06, publicly checkable via Kemenkes SatuSehat / KKI).

## How it is signed and verified

- Every issued certificate carries a **BSrE (Balai Sertifikasi Elektronik / BSSN) certified electronic signature** — the document bears the banner *"DOKUMEN INI DITANDATANGANI SECARA ELEKTRONIK MENGGUNAKAN Sertifikat Elektronik yang diterbitkan oleh Balai Sertifikasi Elektronik."* Under UU ITE 2008 (Pasal 5 ayat 1) this is a legally valid, government-recognised electronic document — not a self-printed or forged form.
- A valid certificate is **checked at the crater access gate by BBKSDA staff** — a BBKSDA access requirement. **No valid health certificate = no crater-zone access.**
- The signature is traceable to a licensed SIP-holder, and the certificate ties to a doctor + clinic that are independently auditable.

## Where it sits in the JVTO tour

On JVTO tours that include Ijen, the screening that produces this certificate is **included in the package** (scaled to the number of participants) and conducted **at each guest's hotel, before the Ijen guide's hike briefing** — no clinic detour or queue. JVTO staff handle the bundled Ijen entry administration (entrance tickets, screening results, and the required entry documentation), so guests manage none of it. The guide accompanies and assists throughout.

## Why it counts as a safeguard against fake certificates

Around Ijen, a real risk is a **fake or self-issued *surat sehat*** — a certificate printed carelessly, with no accountable doctor behind it. JVTO's certificate is **accountable and verifiable by design**:

- **Tamper-evident** — the BSrE electronic signature is a national-CA cryptographic seal, not a printed logo that can be copied.
- **Verifiable** — the BSrE electronic signature can be checked against the national Certificate Authority (BSSN), so a copied or self-issued form does not hold up.
- **Traceable** — it carries a real SIP number, so the issuing doctor's licence is checkable in the public registries.

A certificate cannot be produced this way without a valid licensed doctor's identity behind it — which is precisely what a "asal terbit," unaccountable form lacks.

## Evidence

- **E019** — a representative BSrE-signed sample certificate is on file (proof `surat-sehat-sample`; `raw/evidence/credentials/surat-sehat-sample.pdf`), directly evidencing the per-certificate electronic-signature format. Guest PII in the stored document is not reproduced in any published copy.
- **E007** — the issuing doctor's SIP (on file; STR/KKI publicly verifiable).
- **E006** — BBKSDA SE.1658/KSA.9/2024, the regulatory basis making the certificate mandatory.

See also -> [[credentials/medical-screening]] · -> [[people/dr-ahmad-irwandanu]] · -> [[destinations/kawah-ijen]].
