#!/usr/bin/env python3
"""Recompute the released M1 table counts without network or third-party packages."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


BASE = Path(__file__).resolve().parent
# Copied from the final m1_response_statistics.json, not inferred from the 57 reports.
BASELINE = {
    "authentication": 41,
    "authorization": 190,
    "input validation": 164,
    "information flow": 93,
    "fault tolerance": 9,
}
BASELINE_MPC = 113
STATISTICS_ORIGIN = {
    "original_relative_path": "outputs/m1-26-eligibility-20261128/m1_response_statistics.json",
    "original_sha256": "24a388e5f0c9b72788bb3e6575a07067c4f1df2b0b9592346bb2ce8edf5fc893",
    "note": "Baseline category counts retained from final response metadata; MPC count is the original corpus count used in the response.",
}


def values(value):
    return [part.strip() for part in value.split(";") if part.strip()]


def ratio(numerator, denominator):
    return {
        "numerator": numerator,
        "denominator": denominator,
        "percent": round(100 * numerator / denominator, 2),
    }


def recompute():
    csv_path = BASE / "m1-search-results.csv"
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    audit = json.loads((BASE / "search_flow_audit.json").read_text(encoding="utf-8"))
    ids = [row["vulnerability_id"] for row in rows]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate canonical vulnerability IDs in the released table")
    categories = Counter(row["category"] for row in rows)
    if set(categories) - set(BASELINE):
        raise ValueError("Unexpected category in the released table")
    relationships = Counter(row["baseline_relationship"] for row in rows)
    if set(relationships) - {"represented", "unmatched", "unresolved"}:
        raise ValueError("Unexpected baseline relationship in the released table")
    unmatched = [row for row in rows if row["baseline_relationship"] == "unmatched"]
    unmatched_categories = Counter(row["category"] for row in unmatched)
    source_ids = {value for row in rows for value in values(row["source_record_ids"])}
    if len(source_ids) != audit["accepted_sources"]:
        raise ValueError("Distinct released source IDs do not match the accepted-source audit")
    if len(rows) != audit["normalized_official_vulnerability_entries"]:
        raise ValueError("Released report count does not match the audit")
    flow = audit["source_record_flow"]
    remaining = audit["candidate_sources_before_final_cross_channel_merge"] - audit["final_cross_channel_source_duplicates_merged"]
    for step in flow:
        remaining -= step["excluded"]
        if remaining != step["remaining"]:
            raise ValueError("Screening-flow arithmetic mismatch")
    if remaining != len(source_ids):
        raise ValueError("Final screening-flow total does not match the released sources")
    conditional = {category: count + unmatched_categories[category] for category, count in BASELINE.items()}
    two_categories = ("input validation", "information flow")
    return {
        "unit": "canonical official vulnerability report entries; source IDs and original corpus instances are separate units",
        "provenance": {
            "final_table_original_relative_path": "reviewer/m1-search-results.csv",
            "final_table_sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
            "baseline_statistics_origin": STATISTICS_ORIGIN,
            "screening_audit": "search_flow_audit.json",
        },
        "recomputed_from_released_csv": {
            "confirmed_entries": len(rows),
            "distinct_source_records": len(source_ids),
            "category_counts": dict(sorted(categories.items())),
            "baseline_relationship_counts": dict(sorted(relationships.items())),
            "baseline_match_level_counts": dict(sorted(Counter(row["baseline_match_level"] for row in rows).items())),
            "coverage_group_counts": dict(sorted(Counter(row["coverage_group"] for row in rows).items())),
            "unmatched_category_counts": dict(sorted(unmatched_categories.items())),
            "unmatched_coverage_group_counts": dict(sorted(Counter(row["coverage_group"] for row in unmatched).items())),
            "keyword_entry_counts_overlapping": dict(sorted(Counter(value for row in rows for value in values(row["matched_keywords"])).items())),
            "channel_entry_counts_overlapping": dict(sorted(Counter(value for row in rows for value in values(row["discovery_channels"])).items())),
            "input_validation_and_information_flow": ratio(sum(categories[category] for category in two_categories), len(rows)),
        },
        "retained_screening_metadata": {
            "audit_date": audit["audit_date"],
            "candidate_sources_after_final_cross_channel_merge": flow[0]["remaining"],
            "note": "The raw candidate inventory is not included, so only flow arithmetic is checked here.",
        },
        "original_corpus_reference": {
            "instances": sum(BASELINE.values()),
            "category_counts": BASELINE,
            "mpc_instances": BASELINE_MPC,
        },
        "scale_comparison_reports_to_original_instances": ratio(sum(unmatched_categories[category] for category in two_categories), sum(BASELINE[category] for category in two_categories)),
        "conditional_scenario": {
            "assumption": "Each unmatched report adds one distinct vulnerability; original counts remain fixed and the unresolved entry is excluded.",
            "additional_reports": len(unmatched),
            "total": sum(conditional.values()),
            "category_counts": conditional,
            "authorization_share": ratio(conditional["authorization"], sum(conditional.values())),
            "mpc_within_authorization_if_all_added_authorization_reports_are_non_mpc": ratio(BASELINE_MPC, conditional["authorization"]),
            "does_not_update_original_corpus": True,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the released summary without writing files")
    args = parser.parse_args()
    result = recompute()
    if args.check:
        expected = json.loads((BASE / "summary_statistics.json").read_text(encoding="utf-8"))
        if result != expected:
            raise SystemExit("Summary mismatch: compare recomputed JSON with summary_statistics.json")
        print("OK: 57 report entries, 74 distinct sources, screening arithmetic, and conditional calculations match the released summary.")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
