# M2: Annotation reliability

This supplement contains the fixed 100-record sample, the two original annotation inputs, the pre-adjudication agreement results, and the recorded adjudication. It supports the response to Reviewer 2, M2.

| Decision | Sample size | Agreement | Cohen's kappa |
|---|---:|---:|---:|
| Security mechanism | 100 | 96% | 0.943 |
| MPC status | 100 | 98% | 0.942 |
| Cross-component involvement | 100 | 96% | 0.919 |

The results are computed from the two frozen inputs before adjudication. All three decisions agree on 90 records. The ten disagreements occur on ten separate records.

## Files

- [Protocol](protocol.md): sampling, reviewer workflow, decision definitions, provenance, and assessment limits.
- [Blinded sample](sample-blinded.csv) and [sampling metadata](sampling.json): the fixed sample, original selection method and seed, stratum sizes, and source hashes.
- [Reviewer 1](inputs/review1.csv) and [Reviewer 2](inputs/review2.csv): byte-identical copies of the current annotation inputs.
- [Original evidence-bearing ZIP](inputs/original-evidence.zip): preserved original files with report, patch, repository, and version evidence. Its Chinese yes/no values map to the English yes/no values in the compact inputs; all three decisions agree after that normalization.
- [Metrics](metrics.csv), [analysis details](analysis.json), and [disagreements](disagreements.csv): deterministic outputs from the frozen inputs.
- [Adjudication](adjudication.csv) and [source audit](adjudication-source.json): the ten decisions imported from the author-designated third-reviewer reference workbook.
- [Reference differences](reference-differences.csv): five cases on which both annotators agree but the reference workbook differs. Their recorded pending status is preserved separately from adjudication and agreement calculations.
- [Provenance](provenance.json) and [SHA256 checksums](SHA256SUMS): the authors' independence confirmation and the frozen-file identities.

## Reproduce

Python 3.9 or later is sufficient. No third-party package or network access is needed.

```sh
python recompute.py --check
```

The check is read-only. It verifies record identities, complete labels, the fixed sample and blank annotation fields, the richer ZIP's labels, adjudication coverage, preserved reference differences, deterministic result bytes, and all package checksums. It fails if a frozen input has changed.

```sh
python recompute.py
```

This regenerates only `metrics.csv`, `disagreements.csv`, `analysis.json`, and `SHA256SUMS`. It does not modify the original annotations, sample, adjudication, reference workbook, or pending decisions. Records are joined by `case_id`, not by row position or repeated vulnerability ID.

The CSV files are flat data tables. New exports use UTF-8 with a BOM and CRLF record endings; the two original compact inputs and the ZIP retain their original bytes. Exact kappa values and marginal category counts are available in `analysis.json`.
