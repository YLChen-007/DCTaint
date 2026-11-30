# DCTaint vulnerability study and benchmark data

The [revision materials](revision/README.md) provide the supplementary keyword search, annotation agreement assessment, and a response-by-response index of manuscript changes and supporting files.

This release separates the study's vulnerability records and authorization annotations from DCTaint-specific analysis annotations and the evaluation counts reported in the paper. The canonical files are:

| File | Worksheets | Contents |
| --- | --- | --- |
| [benchmark/ground_truth.xlsx](benchmark/ground_truth.xlsx) | `Vulnerabilities`; `Authorization annotations` | 497 study records with source references and commit evidence; 188 authorization annotations with explicit record mappings. |
| [benchmark/dctaint_analysis.xlsx](benchmark/dctaint_analysis.xlsx) | `Reported evaluation`; `Legacy analysis` | 68 paper evaluation groups whose `bug_count` values sum to 96; preserved logging/detection annotations for the 188 authorization rows. |
| [benchmark/SCHEMA.md](benchmark/SCHEMA.md) | — | Every field, identifier, mapping rule, verification status, and known limitation. |

`case_id` identifies a retained study row. It does not certify that two rows with the same CVE or issue identifier represent independent vulnerabilities. The release preserves the original 497-row study population and its classifications. `study_system` records the study's grouping; `repository_url`, `verification_status`, and `commit_notes` describe the audited code attribution.

On 2026-11-28, repeated `source` labels within the same system and vulnerability ID were numbered in original row order: the first value stays unchanged and later values receive suffixes such as `getApp2`, `getFlowRun2`, or `request2`. For a repeated blank source, the first remains blank and later occurrences use explicit missing-value labels such as `__missing_source_2`. Repeated `API` labels in the authorization data follow the same convention. The labels are synchronized between each original workbook and its canonical copy through the existing worksheet/row provenance. [source-numbering-map.csv](source-numbering-map.csv) records every changed label, including its original value and location.

These suffixes distinguish retained records; they are not verified method names and do not prove independent vulnerability instances. In particular, numbering the two populations separately does not establish new links between their rows. Existing `case_id` mappings, unresolved candidates, classifications, component annotations, and reported results are preserved.

As of 2026-11-21, 496 records have a vulnerable source SHA and 495 have both vulnerable and fixed source SHAs. Most pairs identify inspected pre-fix and repaired source snapshots. Some identify vendor release snapshots, dependency updates, downstream packaging changes, or configurable mitigations. These distinctions are recorded per row. A populated SHA pair is not a claim that a case was built or dynamically reproduced, or that every fix is effective under every deployment configuration.

For reuse, select a `case_id`, read its `verification_status` and `commit_notes`, and follow the recorded repository and evidence links. Use `vulnerable_commit` and `fixed_commit` according to their documented scope. The vulnerable SHA generally identifies a pre-fix baseline, not the commit that introduced the vulnerability. The current source anchors do not establish which exact revisions were used in the historical DCTaint evaluation.

To select a record programmatically, run this example from the repository root with Python and `openpyxl` installed:

```python
from openpyxl import load_workbook

book = load_workbook("benchmark/ground_truth.xlsx", read_only=True)
rows = book["Vulnerabilities"].iter_rows(values_only=True)
headers = next(rows)
case = next(dict(zip(headers, row)) for row in rows if row[0] == "DCT-0002")
print(case["ID"], case["repository_url"], case["vulnerable_commit"])
print(case["verification_status"], case["commit_notes"])
book.close()
```

Check out the selected SHA in its recorded repository, inspect the linked defect and fix evidence, and establish the build and trigger appropriate to that system. For a confirmed-positive evaluation set, exclude `issue_conflict` records until their identity is resolved. Review inferred attributions and mitigation/configuration restrictions before deciding eligibility. A fixed snapshot describes the recorded defect's repair scope, not a globally vulnerability-free program. Keep evaluation outputs separate from these reference annotations and record the exact revision and environment used in each new run.

The authorization annotations preserve API names, metadata descriptions, permission-checking mechanisms, and cross-component labels independently of DCTaint results. The original `model` field denotes mechanisms M1–M4, not an analyzer configuration. A component is a statically identified execution unit corresponding to a process-level or thread-level role. Inter-component communication includes RPCs across processes and asynchronous message passing between thread-level units. Runtime instances of the same role are not counted separately. This definition follows the manuscript. Existing component counts and labels are retained; this documentation update does not recompute or newly verify them.

The `Legacy analysis` values are historical annotations whose run conditions are not fully documented. In particular, entries for non-Java systems must not be treated as evidence of DCTaint executions. `Reported evaluation` transcribes the paper's grouped counts and outcomes: 96 instances, comprising 87 reported detections and 9 reported misses. It keeps ambiguous record mappings visible and does not invent individual outcomes for repeated IDs. These reported counts are not new experimental results.

Two commit gaps remain: `ZOOKEEPER-2642` has an unresolved issue-identity conflict and no security pair; `K8S-CVE-2020-8554` has an affected-version anchor but no verified fixed SHA meeting the recorded default-complete criterion. The CVE-2014-0085 row retains its original ZooKeeper label for provenance, while its source anchors refer to the actual affected product, JBoss Fuse/Fabric. See the schema and row notes before filtering by system or interpreting a fix.

Analyzer configuration files and runtime logs are not included in this package. The schema documents the available annotations and results; it does not provide a complete executable reproduction bundle for the historical runs.

The legacy files remain at their existing paths: [dtaintRawdata.xlsx](dtaintRawdata.xlsx), [access-control-vulnerabilities.xlsx](access-control-vulnerabilities.xlsx), and the [commit-enriched source workbook](dtaintRawdata-with-commits-20261121.xlsx). Their repeated source/API labels include the numbering update described above; other values are preserved. Use the two canonical workbooks above for the separated release. Original labels, unresolved records, and apparent duplicates remain traceable through source worksheet and row fields and the label-change map.
