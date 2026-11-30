#!/usr/bin/env python3
"""Recompute the published, pre-adjudication M2 results using Python's stdlib."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
FIELDS = ("security_mechanism", "is_mpc", "is_cross_component")
MECHANISMS = {"authentication", "authorization", "input validation", "information flow", "fault tolerance"}
IDENTITY = ("sample_index", "case_id", "system", "vulnerability_id", "source")
METRIC_HEADER = ["decision", "n", "agreements", "disagreements", "raw_agreement", "expected_agreement", "cohens_kappa"]
DIFF_HEADER = ["sample_index", "case_id", "system", "vulnerability_id", "source", "field", "review1_label", "review2_label"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        require(reader.fieldnames is not None and len(reader.fieldnames) == len(set(reader.fieldnames)), f"Invalid header: {path.name}")
        require(all(None not in row and all(v is not None for v in row.values()) for row in rows), f"Invalid CSV shape: {path.name}")
        return rows


def keyed(rows, name):
    result = {r["case_id"]: r for r in rows}
    require(len(result) == len(rows) and "" not in result, f"Missing or duplicate case_id: {name}")
    return result


def csv_bytes(header, rows):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\r\n")
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8-sig")


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=True, indent=2) + "\n").encode("utf-8")


def calculate():
    sampling = json.loads((ROOT / "sampling.json").read_text(encoding="utf-8"))
    provenance = json.loads((ROOT / "provenance.json").read_text(encoding="utf-8"))
    for name, expected in provenance["frozen_files_sha256"].items():
        require(sha256(ROOT / name) == expected, f"Frozen input changed: {name}")
    a = keyed(read_csv(ROOT / "inputs/review1.csv"), "review1")
    b = keyed(read_csv(ROOT / "inputs/review2.csv"), "review2")
    require(len(a) == len(b) == sampling["sample_size"] == 100 and set(a) == set(b), "Reviewer case_id sets differ or sample size changed")
    order = sorted(a, key=lambda key: int(a[key]["sample_index"]))
    require([int(a[k]["sample_index"]) for k in order] == list(range(1, 101)), "Invalid sample indices")
    require(order == [r["case_id"] for r in sampling["selected_records"]], "Fixed sample order changed")
    sample_rows = read_csv(ROOT / "sample-blinded.csv")
    sample = keyed(sample_rows, "sample-blinded")
    require([r["case_id"] for r in sample_rows] == order, "Blinded sample order differs")
    for key in order:
        require(all(a[key][field] == b[key][field] for field in IDENTITY), f"Reviewer identity mismatch: {key}")
        require(all(sample[key][field] == a[key][field] for field in ("sample_index", "case_id", "system", "vulnerability_id")), f"Blinded sample identity mismatch: {key}")
        require(all(not sample[key][field] for field in sampling["blank_annotation_fields"]), f"Blinded sample contains a label: {key}")
        for row in (a[key], b[key]):
            for field in FIELDS:
                allowed = MECHANISMS if field == "security_mechanism" else {"yes", "no"}
                require(row[field] in allowed, f"Missing or unsupported {field}: {key}")
    strata = Counter(a[key]["system"] for key in order)
    require(strata == Counter({s["study_system"]: s["sample_n"] for s in sampling["strata"]}), "Stratum counts differ")

    # Retained richer files use Chinese yes/no labels. Normalize only in memory.
    with zipfile.ZipFile(ROOT / "inputs/original-evidence.zip") as archive:
        for number, current in ((1, a), (2, b)):
            member = f"review{number}.csv"
            original = keyed(list(csv.DictReader(io.StringIO(archive.read(member).decode("utf-8-sig")))), member)
            require(set(original) == set(current), f"ZIP case_id mismatch: {member}")
            for key in order:
                require(all(original[key][field] == current[key][field] for field in IDENTITY), f"ZIP identity mismatch: {member} {key}")
                for field in FIELDS:
                    label = {"\u662f": "yes", "\u5426": "no"}.get(original[key][field], original[key][field])
                    require(label == current[key][field], f"ZIP label mismatch: {member} {key} {field}")

    metrics, metric_rows, differences = [], [], []
    for field in FIELDS:
        ca = Counter(a[key][field] for key in order)
        cb = Counter(b[key][field] for key in order)
        labels = sorted(set(ca) | set(cb))
        n = len(order)
        agreements = sum(a[key][field] == b[key][field] for key in order)
        po = agreements / n
        pe = sum(ca[label] * cb[label] for label in labels) / (n * n)
        require(pe != 1.0, f"Kappa is undefined for {field}")
        kappa = (po - pe) / (1 - pe)
        record = {"decision": field, "n": n, "agreements": agreements, "disagreements": n - agreements,
                  "raw_agreement": po, "expected_agreement": pe, "cohens_kappa": kappa,
                  "review1_counts": {k: ca[k] for k in labels}, "review2_counts": {k: cb[k] for k in labels}}
        metrics.append(record)
        metric_rows.append([field, n, agreements, n - agreements, f"{po:.12f}", f"{pe:.12f}", f"{kappa:.12f}"])
    for key in order:
        for field in FIELDS:
            if a[key][field] != b[key][field]:
                differences.append([a[key][name] for name in IDENTITY] + [field, a[key][field], b[key][field]])

    adjudication = read_csv(ROOT / "adjudication.csv")
    expected = {(row[1], row[5]): (row[6], row[7]) for row in differences}
    actual = {(row["case_id"], row["field"]): (row["review1_label"], row["review2_label"]) for row in adjudication}
    require(len(adjudication) == len(expected) == 10 and actual == expected, "Adjudication does not match the ten disagreements")
    for row in adjudication:
        require(row["final_label"] in (row["review1_label"], row["review2_label"]), "Unexpected adjudicated label")
        require(row["decision_date"] == "", "An unsupported adjudication date was added")
    reference = read_csv(ROOT / "reference-differences.csv")
    require(len(reference) == 5, "Reference-difference count changed")
    for row in reference:
        key, field = row["case_id"], row["field"]
        require(a[key][field] == b[key][field] == row["review1_label"] == row["review2_label"] != row["reference_label"], "Reference comparison no longer matches the original inputs")
        require(row["status"] == "needs evidence review; original independent labels retained", "Reference status changed")
        require(all(row[name] == "" for name in ("resolution", "reason", "evidence_location")), "A pending reference difference was silently resolved")

    analysis = {
        "population_size": sampling["population_size"], "sample_size": len(order), "system_count": len(strata),
        "identity_key": "case_id", "analysis_stage": "pre-adjudication", "weighting": "unweighted sample agreement",
        "formula": "po = agreements/n; pe = sum_j(n1_j*n2_j)/(n*n); kappa = (po-pe)/(1-pe)",
        "complete_cases": len(order), "excluded_cases": 0, "metrics": metrics,
        "all_three_decisions_agree": sum(all(a[k][f] == b[k][f] for f in FIELDS) for k in order),
        "disagreement_decisions": len(differences), "disagreement_cases": len({r[1] for r in differences}),
        "adjudicated_decisions": len(adjudication), "pending_agreed_but_reference_different": len(reference),
        "input_sha256": {name: sha256(ROOT / name) for name in ("inputs/review1.csv", "inputs/review2.csv")},
        "limits": ["Agreement describes these three decisions on this fixed 100-record sample.",
                   "Both reviewers assigned only two cases to fault tolerance.",
                   "High agreement does not establish correctness or reliability of every fine-grained annotation."]
    }
    return {"metrics.csv": csv_bytes(METRIC_HEADER, metric_rows), "disagreements.csv": csv_bytes(DIFF_HEADER, differences), "analysis.json": json_bytes(analysis)}


def release_files():
    paths = (p for p in ROOT.rglob("*") if p.is_file() and p.name != "SHA256SUMS" and ".build" not in p.relative_to(ROOT).parts and "__pycache__" not in p.relative_to(ROOT).parts)
    return sorted(paths, key=lambda p: p.relative_to(ROOT).as_posix())


def manifest_bytes():
    return "".join(f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}\n" for path in release_files()).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify frozen inputs, output bytes, and SHA256SUMS without writing files")
    args = parser.parse_args()
    outputs = calculate()
    if args.check:
        for name, expected in outputs.items():
            require((ROOT / name).read_bytes() == expected, f"Output differs: {name}")
        require((ROOT / "SHA256SUMS").read_bytes() == manifest_bytes(), "SHA256SUMS differs")
        print("PASS: 100 cases, 16 systems, 3 metrics, 10 disagreements, 5 preserved reference differences; all release checksums match.")
    else:
        for name, content in outputs.items():
            (ROOT / name).write_bytes(content)
        (ROOT / "SHA256SUMS").write_bytes(manifest_bytes())
        print("Wrote metrics.csv, disagreements.csv, analysis.json, and SHA256SUMS. Frozen inputs and decisions were preserved.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, csv.Error, zipfile.BadZipFile) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
