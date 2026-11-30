# Revision materials

This directory accompanies the revision of **Understanding and Detecting Vulnerabilities in Real-World Distributed Cloud Systems**. The sections below connect the response identifiers to manuscript changes and the materials referenced in those responses. Page numbers refer to the revised 55-page manuscript. The original submitted version has 52 pages; original page references in reviewer comments are not revised-manuscript page references.

## Materials

| Material | Contents |
| --- | --- |
| [Supplementary keyword search](m1-search/README.md) | Search scope, final 57-report evidence table, screening counts, and conditional sensitivity summary. |
| [Annotation assessment](m2-annotation/README.md) | Fixed 100-record sample, original annotation sets, protocol, reproducible agreement statistics, and separate adjudication records. |
| [Tool-independent benchmark](../benchmark/ground_truth.xlsx) | The 497 retained study records and separately mapped authorization annotations. |
| [DCTaint analysis annotations](../benchmark/dctaint_analysis.xlsx) | Historical analysis annotations and reported evaluation mappings, separated from ground truth. |
| [Benchmark schema](../benchmark/SCHEMA.md) | Record granularity, identifiers, field definitions, version anchors, mapping rules, and documented exceptions. |

The supplemental search does not replace the original 497-record study population. Annotation agreement is calculated before adjudication. The manuscript results summarized below retain their original meaning; this directory does not introduce new baseline executions or change the reported vulnerability counts. Original labels and unresolved record mappings remain preserved.

## Response index

| Response | Topic | Revised manuscript location |
| --- | --- | --- |
| [R1-C1](#r1-c1) | First definition of data-flow fact | Section 5.2.3, p. 30 |
| [R1-C2](#r1-c2) | CLOUDSTACK case-study line reference | Section 7.5.1 and Figure 17, p. 43 |
| [R2-M1](#r2-m1) | Search protocol and keyword sensitivity | Section 7.7.2, p. 46; supplemental search |
| [R2-M2](#r2-m2) | Annotation protocol and agreement | Response and annotation package; Section 2.2.2, p. 12 |
| [R2-M3](#r2-m3) | Method scope and automation | Abstract; Sections 1, 3, 5, 6 and 7 |
| [R2-M4](#r2-m4) | Confirmed and Critical vulnerability counts | Abstract; Sections 1, 7.3.2, 7.6 and 9; Tables 9-10 |
| [R2-M5](#r2-m5) | Baseline comparison | Section 7.3.4, pp. 40-42; Table 11, p. 41 |
| [R2-M6](#r2-m6) | JVM and non-JVM analysis | Section 2.2.1, p. 8 |
| [R2-C1](#r2-c1) | Benchmark separation and version anchors | Data Availability, pp. 48-49; benchmark package |
| [R2-C2](#r2-c2) | Cross-source deduplication | Section 2.1.2, pp. 6-7 |
| [R2-C3](#r2-c3) | Taxonomy provenance and label rule | Section 2.1.3, p. 7; Section 2.2, p. 8; Section 2.2.1, pp. 11-12 |
| [R2-C4](#r2-c4) | Android inter-component analysis | Section 8.1, pp. 46-47 |
| [R2-C5](#r2-c5) | Type matching and pointer analysis | Section 5.2.1, p. 27; Section 7.1, p. 34 |
| [R2-C6](#r2-c6) | Per-request permission state | Section 6.1, p. 32 |
| [R2-C7](#r2-c7) | Component granularity | Section 2.2.2, p. 12 |
| [R2-C8](#r2-c8) | Figure 4 sink line reference | Section 2.2.2 and Figure 4, p. 14; Section 6.1, p. 32 |
| [R2-C9](#r2-c9) | Permission-check identification precision | Section 1, p. 4; Section 7.2, p. 35 |

<a id="r1-c1"></a>
## R1-C1: Definition of data-flow fact

Section 5.2.3 (p. 30) defines a data-flow fact before using it in the MPC propagation example: it is an abstract property propagated between program points. In this example, `true` represents an unchecked path and `false` represents a path on which a recognized permission check has occurred. Section 6 provides the fuller analysis formulation.

<a id="r1-c2"></a>
## R1-C2: CLOUDSTACK line reference

In the original submitted PDF, Figure 17 on p. 41 placed the logging statement at line 20 while the explanation referred to line 18. The revised listing omits the two intervening blank lines. In the revised Figure 17 and Section 7.5.1 (p. 43), the propagation points are `args` at line 2, `nvp` at line 6, `extraOpts` at line 15, and the logging sink at line 18.

<a id="r2-m1"></a>
## R2-M1: Supplementary keyword search

The [search package](m1-search/README.md) documents independent searches for `command injection`, `XSS`, `path traversal`, `information disclosure`, and `plaintext`, covering the 16 study systems and accessible official subprojects within the stated date window. Screening 1,698 candidate source records retained 74 source records corresponding to 57 confirmed reports. The [final CSV](m1-search/m1-search-results.csv) contains one row per report, with official evidence and baseline correspondence: 30 represented, 26 unmatched, and one unresolved.

The 26 unmatched reports are not added to the canonical corpus. The response's 193/523 and 113/193 calculations are explicitly conditional sensitivity scenarios. The comparison 19/257 is a scale comparison, not recall or a missed-vulnerability rate. Section 7.7.2, the Vulnerability dataset paragraph (p. 46), explicitly discusses keyword-selection bias.

<a id="r2-m2"></a>
## R2-M2: Annotation reliability

The [annotation package](m2-annotation/README.md) retains the fixed 100-record sample across all 16 systems, two original annotation files, the sampling and annotation protocol, and a script that joins records using `case_id` and recomputes agreement before adjudication.

| Decision | Records | Agreement | Cohen's kappa |
| --- | ---: | ---: | ---: |
| Security mechanism | 100 | 96% | 0.943 |
| MPC status | 100 | 98% | 0.942 |
| Cross-component involvement | 100 | 96% | 0.919 |

The ten disagreements and the imported adjudication decisions are separate from the original labels. Additional differences between agreed labels and the designated reference are retained with their existing unresolved status. The protocol and results supplement the response; they are not described as a new table in the manuscript. The benchmark component definition follows Section 2.2.2 (p. 12). High agreement does not establish that every label is correct or that sparsely sampled categories are equally reliable.

<a id="r2-m3"></a>
## R2-M3: Scope and automation

The revised manuscript describes DCTaint as a semi-automated framework combining inference from runtime logs with static taint analysis. The manual configurations are explicit, and automation claims are qualified by those inputs. PoC execution is used for manual reproduction and validation; its traces do not enter the analyzer to resolve call targets or refine taint propagation. Relevant locations include the Abstract (p. 1), Introduction (pp. 3-4), overview (p. 19), inference method (pp. 24-31), static detection core (pp. 31-32), and evaluation setup (p. 33).

<a id="r2-m4"></a>
## R2-M4: Vulnerability counts

The revised Abstract (pp. 1-2), Introduction, Section 7.3.2, Section 7.6, and Conclusion consistently state: 51 new vulnerabilities; 48 confirmed by developers; 43 of those confirmed vulnerabilities rated Critical. Tables 9-10 (pp. 37-38) record the per-vulnerability status, with 25 Fixed, 23 Confirmed, one Pending, and two Submitted entries. Fixed cases are included in the 48 developer-confirmed total. The former statement that all confirmed vulnerabilities were Critical has been removed. This entry summarizes the existing manuscript results.

<a id="r2-m5"></a>
## R2-M5: Baseline comparison

Section 7.3.4 (pp. 40-42) defines the comparison set as the 51 newly discovered vulnerabilities: 44 MPC vulnerabilities for the consistency-checking baseline, and six information leaks plus one input validation vulnerability for FlowDroid. The 96 existing-vulnerability evaluation instances are a different set. Table 11 (p. 41) lists the 13 MPC vulnerabilities detected by the consistency-checking baseline. FlowDroid uses DCTaint's source and sink specifications and reports no detections for the seven non-MPC cases. The discussion distinguishes reported detections from the manual source-level explanations of missed cases and describes the comparison's limitations. This entry summarizes the existing manuscript results.

<a id="r2-m6"></a>
## R2-M6: Language groups and denominators

Section 2.2.1 (p. 8) reports the fraction of authorization vulnerabilities classified as MPC in each group. The population is the 497-row `Vulnerabilities` sheet in [ground_truth.xlsx](../benchmark/ground_truth.xlsx), grouped according to the system languages in manuscript Table 1. The separate 188-row authorization-annotation table is not the population used for these denominators.

| Group | Study systems | MPC | Authorization vulnerabilities | MPC share within authorization |
| --- | --- | ---: | ---: | ---: |
| JVM | HDFS, YARN, MapReduce, HBase, ZooKeeper, CloudStack, Kafka (Java); Spark (Scala) | 67 | 100 | 67.0% |
| Non-JVM | Mesos, MongoDB, Ceph (C++); Memcached, Redis (C); Etcd, Kubernetes (Go); OpenStack (Python) | 46 | 90 | 51.1% |

These are descriptive results for the studied corpus, not a causal estimate of programming-language effects. Scala is included in the JVM group.

<a id="r2-c1"></a>
## R2-C1: Benchmark structure and anchors

[ground_truth.xlsx](../benchmark/ground_truth.xlsx) separates vulnerability facts and manual annotations from [dctaint_analysis.xlsx](../benchmark/dctaint_analysis.xlsx). Stable identifiers connect records where the mapping is established. Full vulnerable snapshot SHAs are provided for 496 of 497 study records; 495 also have fixed snapshot SHAs. The [schema](../benchmark/SCHEMA.md) and [repository README](../README.md) document formats, relationships, evidence, verification statuses, and the remaining exceptions. Snapshot anchors are distinguished from first-fix commits and from historical execution revisions. Data Availability (pp. 48-49) describes the revised package.

<a id="r2-c2"></a>
## R2-C2: Cross-source deduplication

Section 2.1.2 (pp. 6-7) clarifies that CVE and issue-tracker reports were cross-checked using cross-references, linked patches, and affected code, counting the same underlying vulnerability only once. The 169 issue-tracker vulnerabilities are additional to the CVE-derived set; the study total remains 497. The [benchmark schema](../benchmark/SCHEMA.md) describes retained record granularity and mappings. Repeated report identifiers or short API names alone are not sufficient grounds to merge records during release preparation.

<a id="r2-c3"></a>
## R2-C3: Taxonomy provenance and labeling

Section 2.1.3 (p. 7) describes a hybrid derivation: initial security concepts from the three cited studies were followed by open coding of all 497 records and refinement through discussions among three authors. Counting uses one primary label based on the directly defective mechanism; secondary labels may describe other affected mechanisms. The CVE-2018-1002105 example now describes improper handling of backend error responses, with fault tolerance as the primary label and authentication and authorization as affected mechanisms. The opening of Section 2.2 (p. 8) and the discussion in Section 2.2.1 (pp. 11-12) define fault tolerance to include preserving security during failures, recovery, and error handling.

The cited foundations are [Saltzer and Schroeder (1975)](https://doi.org/10.1109/PROC.1975.9939), [Livshits and Lam (2005)](https://www.usenix.org/legacy/events/sec05/tech/full_papers/livshits/livshits.pdf), and [Sabelfeld and Myers (2003)](https://doi.org/10.1109/JSAC.2002.806121).

<a id="r2-c4"></a>
## R2-C4: Android inter-component analysis

Section 8.1 (pp. 46-47) discusses Epicc, IC3, and IccTA and acknowledges the shared idea of linking component boundaries for static analysis. Distributed RPC and custom event mechanisms require additional models for event routing, handler registration, and parameter transfer. Communication modeling is distinguished from the system-specific security specifications required for MPC detection.

<a id="r2-c5"></a>
## R2-C5: Type matching and pointer analysis

Section 5.2.1 (p. 27) explains type-based generalization of log-derived user annotations. Section 7.1 (p. 34) explains how Andersen pointer analysis supplies possible receiver types for resolving virtual-call targets before adding RPC and message-event edges. The revised wording removes the broad claim that DCTaint avoids pointer analysis.

<a id="r2-c6"></a>
## R2-C6: Permission-state isolation

Section 6.1 (p. 32) defines `GLOBAL_PERMISSION` within each request's analysis context. A recognized check affects only that request's propagation paths. At control-flow joins, unchecked facts are merged by union, so an unchecked incoming path remains represented. A successful check in one request cannot suppress an unchecked path of another request.

<a id="r2-c7"></a>
## R2-C7: Component definition

Section 2.2.2 (p. 12) and the [benchmark schema](../benchmark/SCHEMA.md#component-definition) define a component as a statically identified execution unit corresponding to a process-level or thread-level role. Cross-component communication includes cross-process RPCs and asynchronous message passing between thread-level units. Runtime instances of the same role are not counted separately. Updating the definition in the release documentation does not recompute all historical counts or labels.

<a id="r2-c8"></a>
## R2-C8: Figure 4 sink reference

The original explanation on p. 14 referred to the sink as line 16 although the logging sink in Figure 4 is at line 17. The revised explanation in Section 2.2.2 (p. 14) and the example in Section 6.1 (p. 32) both identify the logging sink at line 17.

<a id="r2-c9"></a>
## R2-C9: Permission-check identification precision

The Introduction (p. 4) associates the precision claim specifically with permission-checking API identification. Section 7.2 (p. 35) reports that manual inspection confirmed all 204 identified APIs as genuine permission checks. It separately records five false-positive vulnerability reports attributed to incorrectly identified privileged operations. The latter is a count of reports and is not presented as an API-level privileged-operation precision estimate.
