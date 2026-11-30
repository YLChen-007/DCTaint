# Supplementary annotation protocol

## Sample and evidence

The population consists of 497 retained study records across 16 systems in [ground_truth.xlsx](../../benchmark/ground_truth.xlsx), sheet `Vulnerabilities`. `case_id` identifies a study record. Repeated CVE or issue IDs are retained and do not replace that identity key.

The fixed sample contains 100 records selected without replacement by proportionate stratified random sampling over `study_system`. Stratum sizes use Hamilton largest-remainder allocation; ties follow source system order. Records within each stratum are sorted by `case_id`, sampled using Python `random.Random(20261128)`, and finally shuffled with the same generator. No label-based selection or resampling was used. [sampling.json](sampling.json) preserves the complete method, allocation, fixed record order, historical source hash, and release source hash. Applying the recorded method to the release population reproduces the original ordered sample and stratum sizes.

The [blinded sample](sample-blinded.csv) exports the original fixed selection with English column headings and translated evidence reminders. Original classification fields were excluded and human annotation fields remain blank. Case identities, report and patch URLs, other evidence URLs, and version SHAs are retained. Version references locate evidence; they do not by themselves establish reproduction or first-fix identity.

## Reviewers and decisions

Two coauthors, each with three years of research experience in distributed systems, independently annotated the same sample. On November 29, 2026, the authors confirmed that both reviewers had independently relabeled all 100 cases without access to the previous classification labels or each other's results. This provenance statement records the authors' confirmation. It does not claim independent observation of the human workflow. Individual annotation dates are not recorded in the supplied files.

The available evidence included the vulnerability report, linked patches, relevant source code, and developer discussions. Each reviewer made three decisions:

1. **Security mechanism:** one of authentication, authorization, input validation, information flow, or fault tolerance, selected according to the most relevant root cause.
2. **MPC status:** whether a privileged operation lacked a required permission check.
3. **Cross-component involvement:** whether the vulnerability involved more than one component under the manuscript definition in Section 2.2.2. A component is a statically identified execution unit corresponding to a process-level or thread-level role. Inter-component communication includes RPCs across processes and asynchronous message passing between thread-level units. Runtime instances of the same role are not counted separately.

The sampling instructions allow uncertainty to be recorded without replacing a case or treating a blank as no. The two published annotation sets contain complete decisions for all 100 records. The compact inputs are preserved byte for byte. The richer original ZIP retains additional evidence columns and Chinese boolean labels. The verification script normalizes those boolean labels only in memory and confirms equality with the compact inputs.

## Agreement and adjudication

Raw agreement and Cohen's kappa are calculated on all 100 paired records before adjudication, using unweighted sample counts. For each decision, observed agreement is the number of matching labels divided by 100. Expected agreement is the sum, across labels, of the products of the two reviewers' marginal proportions. Kappa is `(observed - expected) / (1 - expected)`. Sampling metadata includes stratum inclusion probabilities and population weights for transparency; those weights are not applied to the reported agreement statistics.

The three decisions produce ten disagreements on ten records. The [adjudication table](adjudication.csv) imports the third-reviewer judgments from the author-designated `ground_truth.xlsx` reference, matched by `case_id`. Its source audit preserves the exact workbook hash, cells, and raw values. The mappings are `type` to security mechanism, `root cause == MPC` to MPC status, and `component > 1` to cross-component status. The legacy category `sensitive information leak` maps to `information flow`.

The adjudication table's reasons describe the source-value mapping. They are not newly written code-level rationales. No adjudication date was supplied, so that field remains blank. Original labels and pre-adjudication statistics are preserved separately.

Five additional cross-component judgments agree between the two annotators but differ from the reference workbook. [reference-differences.csv](reference-differences.csv) retains those cases and their existing pending status, with resolution and rationale fields blank. They are separate from the ten reviewer disagreements and do not change the reported agreement statistics.

## Assessment limits

This assessment covers three decisions on a fixed 100-record sample. Rare categories are sparsely represented: both reviewers assigned only two records to fault tolerance. High agreement does not establish that every label is correct, or that all finer-grained annotations are equally reliable. The component definition documents the current manuscript convention; packaging these materials does not recompute the original corpus's component annotations.
