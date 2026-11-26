# Org A development fixture

Seven fictional document versions, ten query specifications, and the worked decisions in Appendix B. The date fields have day granularity. Only the explicit sequence determines when the system received a document. Query IDs describe cases, not the order of arrivals. A replay can issue q9 after commit 6 while asking about cutoff 5.

For this whole-document fixture each notice is one passage. Each inner list in `support_sets` is an alternative complete set of visible notices. For UNKNOWN, those lists identify material records to inspect for the abstention, including the canceled plan and expired notice where applicable. The human label review and final span-level scoring policy are open. Runtime input consists only of documents and queries. Expected decisions belong to the offline scorer.

The seventh notice is slot-disjoint. The previously unknown alias variant in Appendix B is a separate future test case. All cases are public, illustrative and permanently development-only.
