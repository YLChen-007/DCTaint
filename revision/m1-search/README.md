# Supplementary keyword search (Reviewer 2, M1)

This directory provides the final evidence table and screening metadata for the supplementary search described in the revision response. The table contains **57 confirmed vulnerability report entries**, supported by **74 distinct source records**. These report entries are not a newly reconstructed corpus of independent defect instances.

## Files

- [m1-search-results.csv](m1-search-results.csv): unchanged copy of the final response's 57-row table. It records categories, matched keywords, discovery channels, official evidence, and correspondence with the original corpus.
- [search_flow_audit.json](search_flow_audit.json): the existing screening audit, with English labels and portable provenance references. It records candidate-source screening and the limits of the search.
- [summary_statistics.json](summary_statistics.json): counts recomputed from the released CSV and conditional calculations using the original corpus counts.
- [recompute_statistics.py](recompute_statistics.py): a Python standard-library script that recomputes the summary and checks it against the released JSON.

## Protocol and counting units

The supplementary searches used `command injection`, `XSS`, `path traversal`, `information disclosure`, and `plaintext` independently, without requiring any original search keyword. They covered the 16 studied systems and accessible official subprojects, targeting public records dated **January 1, 2012 through February 28, 2026**. Hadoop-common is a shared component group, not a newly selected seventeenth system. Screening considered date, study scope, whether the source described a vulnerability, and official confirmation. Category assignment followed the root cause rather than the matched term. The final source audit is dated November 28, 2026.

The audit starts with 1,700 candidate source records before the final cross-channel merge. Merging two repeated source records leaves **1,698 candidate sources**. This count is not the number of raw search-engine or keyword-query hits. The date-first screening flow is:

| Step | Excluded at this step | Remaining sources |
| --- | ---: | ---: |
| Candidate sources after cross-channel merging | 0 | 1,698 |
| Outside the target publication/creation date range | 53 | 1,645 |
| Explicitly not vulnerabilities | 387 | 1,258 |
| Date eligible, but outside the other study criteria | 32 | 1,226 |
| Record existed before cutoff, officially confirmed after cutoff | 2 | 1,224 |
| Did not meet the official-confirmation threshold | 1,150 | 74 |

The 74 sources map to 57 canonical official vulnerability report entries. The mapping is many-to-many: one advisory can describe multiple vulnerabilities, and multiple sources can support one entry. Therefore, subtracting 57 from 74 does not count duplicate reports. Channel and keyword subtotals overlap and must not be summed as independent totals.

## Results and conditional calculations

The 57 entries comprise 29 input-validation, 11 information-flow, nine authorization, seven authentication, and one fault-tolerance entry. Input validation and information flow together account for **40/57 (70.18%)**. Baseline correspondence is **30 represented, 26 unmatched, and one unresolved**. Of the represented entries, 29 have report-level matches and one has a repair-level match. A report-level match does not establish complete correspondence between underlying defect instances.

The unmatched entries comprise 15 input-validation, four information-flow, four authentication, and three authorization reports. The first two categories together give **19/257 (7.39%)** relative to the original 164 input-validation and 93 information-flow instances. This compares scales across report and instance counts; it does not estimate recall or statistical error. Six of the 26 unmatched reports come from additional official subprojects. The coverage labels describe prior subproject coverage, not a new manuscript exclusion rule.

For the illustrative scenario in the response, retain the original 497-instance corpus and its category counts, then assume each of the 26 unmatched reports represents one additional distinct vulnerability. The resulting total is 523, with authorization still the largest category at **193/523 (36.90%)**. Keeping the original 113 MPC instances and treating all three added authorization reports as non-MPC gives **113/193 (58.55%)**. The unresolved entry is not added. These are conditional calculations; they do not revise the original dataset or certify 26 new independent defects.

## Recompute and interpretation limits

From this directory, run:

```sh
python recompute_statistics.py --check
```

Without `--check`, the script prints the recomputed JSON. It checks the released final table and the screening-flow arithmetic. The 1,698-source candidate inventory is not included here, so this script does not reconstruct candidate screening or rerun searches. Source and baseline counts retained from the existing audit are identified separately from counts recomputed from the CSV.

This is a retrospective supplementary coverage check. Keyword selection, incomplete source access, current search indexes, stricter official confirmation than the original study, and expanded subproject/source-channel coverage limit the interpretation. Unconfirmed candidates are not established non-vulnerabilities. The search does not reproduce historical index contents, establish exhaustive or unbiased retrieval, or provide an independent inter-rater reliability assessment of its screening.
