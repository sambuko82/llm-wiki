---
profile: website-copy
page: /tours/from-bali/ijen-papuma-tumpak-sewu-bromo-4d3n
output_date: 2026-05-12
status: reviewed
sources: [packages-overview]
content_source: DB
type: data-structure-spec
ijen_relevant: true
origin: bali
duration: 4D3N
terminus: surabaya
---

# Tour Page Data Structure: /tours/from-bali/ijen-papuma-tumpak-sewu-bromo-4d3n

> Tour data fetched from DB at runtime. This file defines display schema only.
> Tour name (DB): 4 Day Ijen, Papuma Beach, Tumpak Sewu & Bromo Expedition from Bali to Surabaya

## Section Order

1. Hero
2. At a Glance
3. Day-by-Day Itinerary
4. What's Included / Excluded
5. Pricing Table
6. Health Screening Note
7. CTAs

---

## Section Definitions

### 1. Hero

| Field | Source | Notes |
|---|---|---|
| `tour_name` | DB → `tours.name` | Display as H1 |
| `origin_city` | DB → `tours.origin` | Display as badge: "From Bali" |
| `terminus_city` | DB → `tours.terminus` | Display as badge: "Ends in Surabaya" |
| `duration_badge` | DB → `tours.duration` | Display as badge: "4D3N" |
| `key_destinations` | DB → `tours.destinations[]` | Comma-separated list below H1 |
| `hero_image` | DB → `tours.hero_image_url` | Full-width hero |

---

### 2. At a Glance

Rendered as a summary table.

| Label | Source | Notes |
|---|---|---|
| Origin | DB → `tours.origin` | "Bali" |
| Ends In | DB → `tours.terminus` | "Surabaya" — display when terminus ≠ origin |
| Duration | DB → `tours.duration` | "4 Days / 3 Nights" |
| Destinations | DB → `tours.destinations[]` | Listed |
| Group Type | Static | "100% Private — dedicated vehicle, driver, guide" |
| Health Screening | Static | "Health certificate mandatory for every guest (BBKSDA SE.1658/K2/BIDTEK.1/KSA/9/2024); screening coordinated by JVTO" |
| Ferry Crossing | Static | "Bali–Java ferry (Gilimanuk–Ketapang) included" |

---

### 3. Day-by-Day Itinerary

| Field | Source | Notes |
|---|---|---|
| `itinerary_days[]` | DB → `tours.itinerary_days[]` | Array of day objects |
| Each day: `day_number` | DB | e.g., "Day 1" through "Day 4" |
| Each day: `title` | DB | Short day title |
| Each day: `timeline[]` | DB | Array of timed activity entries |
| Each day: `overnight_location` | DB | Hotel/location name; null if departure day |

---

### 4. What's Included / Excluded

**Inclusions** (rendered as checklist):

| Item | Source | Notes |
|---|---|---|
| Private transport | Static (Policy) | "Private AC vehicle — fuel, tolls, parking included" |
| Vehicle type | DB → `tours.vehicle_note` | Allocated by group size per policy |
| Ferry crossing | Static (Policy) | "Bali–Java ferry tickets (Gilimanuk–Ketapang) included" |
| Accommodation + breakfast | DB → `tours.accommodation_note` | Per itinerary overnight stays |
| Entrance fees and permits | Static (Policy) | All confirmed itinerary sites |
| Bromo 4WD Jeep | Static (Policy) | Included on Bromo routes; max ±4 guests per jeep |
| Gas mask and trekking poles | Static (Policy) | Provided by JVTO for Ijen crater hike |
| Health screening coordination | Static (Policy) | "Health certificate mandatory for every guest before Kawah Ijen crater entry (BBKSDA SE.1658/K2/BIDTEK.1/KSA/9/2024); JVTO coordinates the mandatory clinic workflow" |
| Daily mineral water | Static (Policy) | In vehicle for all land sectors |
| JVTO travel T-shirt | Static (Policy) | 1 per participant |
| Dedicated crew | Static (Policy) | Driver-guide (1–3 pax) or driver + escort guide (4–11 pax) |

**Exclusions** (rendered as list):

| Item | Source |
|---|---|
| International/domestic flights | Static (Policy) |
| Tips for drivers and guides | Static (Policy) |
| Personal expenses (snacks, souvenirs, laundry) | Static (Policy) |
| Meals not stated in itinerary | Static (Policy) |
| Travel insurance | Static (Policy) |
| Indonesian visa (if applicable) | Static (Policy) |

> Note: Only inclusions on the official tour page AND Official E-Voucher/Invoice (PDF) are binding (Policy 2).

---

### 5. Pricing Table

| Field | Source | Notes |
|---|---|---|
| `pricing_tiers[]` | DB → `tours.pricing_tiers[]` | Array of pax-tier objects |
| Each tier: `pax_label` | DB | e.g., "1 pax (solo)", "2 pax", "3 pax", "4–5 pax" |
| Each tier: `price_idr` | DB | IDR per person, format: IDR X,XXX,XXX |
| Solo surcharge note | Static | "Solo traveller rate includes single-occupancy supplement" |
| Currency note | Static | "All prices in IDR. Pricing confirmed at booking." |

---

### 6. Health Screening Note

> CONDITIONAL: show only when `ijen_relevant: true`

**Approved display text:**
"A health certificate is mandatory for every guest before Kawah Ijen crater entry, per BBKSDA SE.1658/K2/BIDTEK.1/KSA/9/2024. JVTO coordinates the mandatory clinic workflow. Gas masks are provided by JVTO."

---

### 7. CTAs

| Label | Target | Notes |
|---|---|---|
| Book This Tour | Website booking flow (Instant Book) | Primary CTA — booking is website-only; WhatsApp/email are support channels |
| Verify JVTO | /trust | Secondary CTA |
| Browse All Tours | /tours | Tertiary CTA |

---

## Conditional Logic

- **Health Screening section**: SHOW — `ijen_relevant: true`
- **Terminus badge / "Ends in Surabaya" row**: SHOW — `terminus: surabaya`
- **Terminus advisory**: SHOW — "Confirm onward travel from Surabaya before booking."
- **Bromo Jeep line in inclusions**: SHOW — Bromo is in this package
- **Ferry crossing line in inclusions**: SHOW — Bali origin, ferry Gilimanuk–Ketapang included
- **Solo pax tier**: SHOW in pricing table when `pricing_tiers` includes a `1 pax` entry

---

## Notes

- `terminus: surabaya` — this tour starts in Bali and ends in Surabaya.
- Display advisory: "Confirm onward travel from Surabaya before booking."
- Ferry crossing (Gilimanuk–Ketapang) is a standard Bali-origin inclusion.
- Package includes solo (1 pax) tier per pricing benchmarks (IDR 9,050,000/person).
