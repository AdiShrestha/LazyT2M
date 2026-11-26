# Temporal replay architecture

Master plan §§8–17, 22, 25–32 and 34–45 define the scientific contract. This design identifies the data boundaries and the smallest implementation that can test them. It is prospective.

## One read of the collection

1. Read an immutable query with a target date or interval, an issue date, a system cutoff, query mode and optional publication cutoff. Resolve relative time from the recorded issue date.
2. The **snapshot reader** selects committed versions at or before that sequence and, under a publication cutoff, requires a known eligible publication time. Build or select search indexes and statistics from that prefix. Apply the same boundary to aliases, ranking features and cached state. A future document can leak through a corpus statistic even when it never appears in the top results.
3. The **candidate provider** returns an ordered list of eligible versioned passages. Preserve original normalized text, span convention, full rank and scores. Record the subset actually delivered after reranking, truncation and token budgeting.
4. The **extractor** produces typed assertions with source spans, modality, polarity, time precision and links for corrections. Keep model revision, configuration, prompt, allowed and consumed resources. Treat retrieved text as data. The **resolver** is a pure function of admitted assertions, query semantics and policy. It applies scoped corrections to their intersection with the original interval, retaining provenance outside and inside that interval.
5. The **policy** chooses when to compute and retain that same projection. Return a structured decision with status, normalized value or segments, eligible support and conflict IDs, reasons, cutoff and resolver version. Stable ordering enables equality checks.
6. The **evaluator** alone opens labels and qrels. It records candidate recall, sufficient support delivered and grounded decision accuracy separately. An eligible supporting span for one field may be insufficient to support the whole answer. A retry or timeout still contributes to lifecycle cost.

| Contract | Test that changes the design decision |
| --- | --- |
| Valid-time boundaries are half-open. Unknown and unbounded are distinct. | Query both sides of a boundary and an undated assertion. Preserve date granularity. |
| A publication cutoff and a transaction prefix answer different questions. | Commit a document late and compare a past system snapshot with a present reconstruction at an earlier public date. Exclude undated publications under strict public cutoffs. |
| Predicted or canceled events cannot establish confirmed facts. | Compare planning and factual queries across the announcement, cancellation and effective date. |
| Qualified functional slots, multi-valued membership and events have explicit cardinality. | Preserve coexisting members. Equal-authority incompatible values can remain contested. |
| Historical answers retain their visible provenance. | Append a correction, rerun the old prefix from scratch, compare candidate ranks, delivered spans and structured decision. |
| New aliases may make previously unseen documents relevant. | Default to a snapshot-wide generation. Enable local reuse only after uncertainty invalidates all possibly affected entries and randomized tests agree with full reconstruction. |
| Gold is evaluator-only. | Run inference with just public query and snapshot inputs. Inspect opened inputs and retrieved spans with a unique future-only canary. Check realistic input contains no oracle slot, correction or relevance tags. |

## Exact scheduling and text extraction

| Contrast | Fixed inputs | Intended reading |
| --- | --- | --- |
| Eager / query-time / lazy | Shared visible assertions, candidate order, resolver, target, mode and policy | Require equality of status, value, segments and eligible provenance. Measure full-trace cost and latency. |
| Isolated / joint extraction (H5a) | Same eligible ordered union, schema, model, reader, resolver, and aggregate allowance | Estimate context effects within paired trajectories. Record actual calls, tokens, truncation and linking failures. |
| E-HistoryRefresh / Q-History / L-History | Same query-independent slot history compiler and visibility rules | Attribute scheduling on frozen outputs. Audit live differences as retrieval, reuse or model variability. |
| Q-History / Q-ExtractCache | Same compiler and resolver, vary extraction reuse | For unchanged targets report error persistence and rescue among previously wrong opportunities, and new errors among previously correct ones. |
| Q-ExtractCache / L-History | Identical extraction memo key, capacity and eviction | Isolate projection reuse. Charge first reads, invalidation, storage and all writes, including unused refreshes. |
| Practical strategies / tuned RAW-RAG | Paired workloads and equal total trace allowance | Measure quality and cost under a realistic budget. Preserve the native baseline configuration and declare adaptations. |

An extraction memo key binds the complete ordered eligible text and span identities, transform versions, prompt, schema, model revision, decoding and draw policy. A projection key also binds the slot and qualifiers, query class and time scope, both cutoffs or a proved equivalent dependency version, ontology, routing, resolution and selection policy. Exact replay uses frozen draws. A cache hit requires proof of compatible inputs. A miss may be conservative. Eviction can change work while preserving the decision.

## Measurement and build order

Record the paired trajectory, trace, access and query IDs, split, configuration and prefix digests. Keep ranker output, delivered passages and citations distinct. Use blinded pooled passage judgments with admissibility, target-time applicability, stale distractors and alternative sufficient-support sets. Report pooled recall with its judged denominator. Pair the cost of all reads and writes, retries, indexing, extraction, invalidations, fallback and answer generation. Report p95 read latency, write completion, freshness, and actual resource units separately. Repeated reads of one trajectory count toward workload cost and do not create independent samples for quality inference.

G0 supplies the gap decision. G1 starts with versioned JSONL, a prefix reader, an offline stub and an independently checked scorer. G2 adds the tuned raw baseline. G2b uses isolated and contextual eager, fresh and memoized query-time controls and a small lazy prototype when feasible. The full store, optimized invalidation and workload sweep depend on a reviewed GO or scoped NARROW decision. At G3, run cold and warm reads, delayed corrections, disjoint and uncertain writes, historical lookbacks and eviction against independent recomputation. The independent count oracle in Appendix B.1 expects E/Q/L compilation counts of 3/5/2 for demands [0,3,2] before eviction.
