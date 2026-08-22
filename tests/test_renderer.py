"""Renderer module tests."""
from datetime import date


def _enriched_c1():
    from scripts.compiler.loader import (
        Claim, Evidence, Entity, Decision, AeoFields,
    )
    from scripts.compiler.enricher import EnrichedClaim
    claim = Claim(
        claim_id="C1", name="Safety-Led Operations",
        canonical_text="Volcano travel is unpredictable.",
        domain="credentials", category="trust-signal",
        verification_status="verified",
        wiki_pages=["wiki/x.md"], output_pages=["output/x"],
        evidence_ids=["E001"], evidence_count=1,
        key_proof_ids=["sprin-polpar"],
        tags=["police-led", "safety"],
        last_verified=date(2026, 5, 26),
        stale_after_days=None, entity_refs=[],
    )
    ev = Evidence(
        evidence_id="E001", claim="C1", source_file="wiki/people/agung-sambuko.md",
        evidence_type_code=2, evidence_type="jvto_verified_internal",
        description="Founder is active Tourist Police officer",
        verification_status="verified",
        last_verified=date(2026, 5, 25),
        proof_ids=["sprin-polpar"],
    )
    dec = Decision(
        decision_id="DEC-001", topic="founding_year",
        final_value=2015, secondary_facts=None,
        status="locked", decided_by="Sam",
        decided_at=date(2026, 5, 28),
        source_basis=["AHU"], applies_to_claims=["C1"],
        resolves_conflicts=[], resolves_dq=[],
        superseded_by=None, notes="",
    )
    narr = AeoFields("C1", "snippet", "short", "cs reply")
    return EnrichedClaim(claim=claim, evidence=[ev], entities=[], decisions=[dec], narrative=narr)


def test_render_claims_structure():
    from scripts.compiler.renderer import render_claims
    out = render_claims([_enriched_c1()], compiled_at="2026-05-28T00:00:00Z")
    assert out["version"] == "1.0"
    assert out["compiled_at"] == "2026-05-28T00:00:00Z"
    assert len(out["claims"]) == 1
    c = out["claims"][0]
    assert c["id"] == "C1"
    assert c["last_verified"] == "2026-05-26"
    assert c["evidence"][0]["type"] == "jvto_verified_internal"
    assert c["decisions"][0]["decision_id"] == "DEC-001"
    assert c["decisions"][0]["final_value"] == 2015
    assert c["narrative"]["ai_snippet"] == "snippet"
    assert c["derived_artifacts"] == []


def test_render_claims_splits_ai_generated_into_derived_artifacts():
    """An assembled document is not primary evidence, whatever tool built it.

    Consumers publish an evidence count; counting a generated dossier next to a
    government licence tells readers "Evidence: 2" with no way to see that one of
    the two was written rather than issued.
    """
    from scripts.compiler.loader import Evidence
    from scripts.compiler.renderer import render_claims

    ec = _enriched_c1()
    ec.evidence.append(
        Evidence(
            evidence_id="E018", claim="C1",
            source_file="wiki/sources/ijen-safety-protocol.md",
            evidence_type_code=8, evidence_type="ai_generated",
            description="Structured safety protocol synthesised from weight 1-4 sources",
            verification_status="verified",
            last_verified=date(2026, 5, 26),
            proof_ids=["sprin-polpar", "press-bbksda-jatim-closure"],
        )
    )
    c = render_claims([ec], compiled_at="2026-05-28T00:00:00Z")["claims"][0]

    assert [e["id"] for e in c["evidence"]] == ["E001"]
    assert [a["id"] for a in c["derived_artifacts"]] == ["E018"]
    # The exhibits it was assembled from are what actually back the claim, so a
    # derived artifact carries `built_from` rather than `proof_ids`.
    assert c["derived_artifacts"][0]["built_from"] == [
        "sprin-polpar", "press-bbksda-jatim-closure",
    ]
    assert "proof_ids" not in c["derived_artifacts"][0]


def test_render_organization_schema():
    from scripts.compiler.renderer import render_organization_schema
    org = render_organization_schema(
        legal_name="PT Java Volcano Rendezvous",
        brand_name="Java Volcano Tour Operator",
        nib="1102230032918",
        tdup="1102230032918",
        founder_name="Agung Sambuko",
        founder_job="Tourist Police Officer",
        url="https://javavolcano-touroperator.com",
    )
    assert org["@context"] == "https://schema.org"
    assert org["@type"] == "TravelAgency"
    assert org["legalName"] == "PT Java Volcano Rendezvous"
    identifiers = {i["propertyID"]: i["value"] for i in org["identifier"]}
    assert identifiers["NIB"] == "1102230032918"
    assert identifiers["TDUP"] == "1102230032918"
    assert org["founder"]["name"] == "Agung Sambuko"


def test_render_faq_page_schema():
    from scripts.compiler.renderer import render_faq_page_schema
    faq = render_faq_page_schema([
        {"question": "Is JVTO licensed?", "answer": "Yes, NIB 1102230032918."},
        {"question": "Do you offer private tours?", "answer": "Yes, all tours are private."},
    ])
    assert faq["@context"] == "https://schema.org"
    assert faq["@type"] == "FAQPage"
    assert len(faq["mainEntity"]) == 2
    q0 = faq["mainEntity"][0]
    assert q0["@type"] == "Question"
    assert q0["name"] == "Is JVTO licensed?"
    assert q0["acceptedAnswer"]["@type"] == "Answer"
    assert q0["acceptedAnswer"]["text"] == "Yes, NIB 1102230032918."


def test_render_tourist_trip_schema_dedupes_by_url():
    from scripts.compiler.renderer import render_tourist_trip_schema
    from scripts.compiler.loader import Entity
    entities = [
        Entity("ENT-001", "Kawah Ijen", "destination", [], [],
               "TouristAttraction", "/destinations/ijen-crater", ["C1"], []),
        Entity("ENT-001-dup", "Kawah Ijen", "destination", [], [],
               "TouristAttraction", "/destinations/ijen-crater", ["C4"], []),  # duplicate URL
        Entity("ENT-002", "Mount Bromo", "destination", [], [],
               "TouristAttraction", "/destinations/mount-bromo", ["C1"], []),
        Entity("ENT-003", "Founder Person", "person", [], [],
               "Person", "/people/founder", ["C1"], []),  # not a destination -> excluded
    ]
    trips = render_tourist_trip_schema(entities, base_url="https://javavolcano-touroperator.com")
    assert len(trips) == 2  # one per unique destination URL
    urls = [t["url"] for t in trips]
    assert "https://javavolcano-touroperator.com/destinations/ijen-crater" in urls
    assert "https://javavolcano-touroperator.com/destinations/mount-bromo" in urls
    assert all(t["@type"] == "TouristTrip" for t in trips)


def test_render_tourist_trip_excludes_entities_without_url():
    from scripts.compiler.renderer import render_tourist_trip_schema
    from scripts.compiler.loader import Entity
    entities = [
        Entity("ENT-X", "No URL Place", "destination", [], [], "TouristAttraction", None, [], []),
    ]
    trips = render_tourist_trip_schema(entities, base_url="https://x")
    assert trips == []


def test_render_faq_uses_short_preferred():
    from scripts.compiler.renderer import render_faq
    faq = render_faq([_enriched_c1()])
    assert faq["version"] == "1.0"
    assert len(faq["items"]) == 1
    item = faq["items"][0]
    assert item["question"] == "Safety-Led Operations"
    assert item["answer"] == "short"
    assert item["source_claim_id"] == "C1"


def test_render_faq_falls_back_to_cs_reply_when_short_empty():
    from scripts.compiler.renderer import render_faq
    from scripts.compiler.loader import AeoFields
    from scripts.compiler.enricher import EnrichedClaim
    ec = _enriched_c1()
    blank_short = AeoFields("C1", "snippet", "", "cs reply")
    ec2 = EnrichedClaim(claim=ec.claim, evidence=ec.evidence, entities=ec.entities,
                        decisions=ec.decisions, narrative=blank_short)
    faq = render_faq([ec2])
    assert faq["items"][0]["answer"] == "cs reply"


def test_render_aeo_snippets_topic_from_tags():
    from scripts.compiler.renderer import render_aeo_snippets
    snippets = render_aeo_snippets([_enriched_c1()])
    assert snippets["version"] == "1.0"
    assert len(snippets["snippets"]) == 1
    s = snippets["snippets"][0]
    # topic is first tag if any, else claim_id lowercased
    assert s["topic"] == "police-led"
    assert s["tldr"] == "snippet"
    assert s["claim_ids"] == ["C1"]
    assert "FAQPage" in s["use_for"]


def test_render_manifest_includes_validation_summary():
    from scripts.compiler.renderer import render_manifest
    from scripts.compiler.validator import ValidationReport, Violation, Severity
    rep = ValidationReport(violations=[
        Violation("F3", Severity.WARNING, "C1", "entity ENT-099 unresolved"),
        Violation("F3", Severity.WARNING, "C2", "entity ENT-098 unresolved"),
    ])
    m = render_manifest(
        report=rep,
        inputs={"claims": 9, "evidence": 25, "entities": 50, "decisions": 1, "narratives": 9},
        outputs={"claims": 9, "schema_files": 3, "faq_items": 9, "aeo_snippets": 9},
        input_hashes={"claim-registry.yml": "sha256:abc"},
        compiled_at="2026-05-28T00:00:00Z",
    )
    assert m["compiled_at"] == "2026-05-28T00:00:00Z"
    assert m["compiler_version"] == "1.0.0"
    assert m["inputs"]["claims"] == 9
    assert m["validation"]["F3"] == "2 warnings"
    assert m["validation"]["F1"] == "pass"
    # Warnings alone do not make a bundle unsyncable — only errors do.
    assert m["clean"] is True


def test_render_manifest_gate_lets_a_consumer_refuse_a_broken_bundle():
    """The gate has to be machine-checkable, not a convention in a README.

    Before v1.0 this manifest carried no schema_version and no clean flag, so a
    consumer syncing the bundle had no way to refuse a bad one — on the bundle
    whose contents are legal and medical claims.
    """
    from scripts.compiler.renderer import render_manifest
    from scripts.compiler.validator import ValidationReport, Violation, Severity

    def build(violations):
        return render_manifest(
            report=ValidationReport(violations=violations),
            inputs={}, outputs={}, input_hashes={},
            compiled_at="2026-08-22T00:00:00Z",
        )

    m = build([])
    assert m["schema_version"] == "trust-bundle/v1.0"
    gate = m["sync_contract"]["required_gate"]
    assert gate == {"schema_version": "trust-bundle/v1.0", "clean": True}
    # The gate must be satisfiable by the manifest that carries it.
    assert m["schema_version"] == gate["schema_version"] and m["clean"] == gate["clean"]

    # Every required file is either a declared artifact or the manifest itself, so
    # a consumer checking required_files never demands a file we do not produce.
    required = set(m["sync_contract"]["required_files"])
    assert required == set(m["artifacts"]) | {"_manifest.json"}

    # Hand-maintained neighbours must never be presented as compiler output.
    assert not set(m["unmanaged_files"]["files"]) & required
    assert "people.json" in m["unmanaged_files"]["files"]

    broken = build([Violation("F4", Severity.ERROR, "C1", "unresolved conflict")])
    assert broken["clean"] is False
