# Lazy-T2M

When a collection changes, should a retrieval system reconcile evidence at each update, at each query, or on the first query after a change? This study asks when those choices affect the evidence delivered to a reader, the decisions it can support, and the cost across a whole workload.

Consider a notice that sets a limit at 50 in January. In April the issuer corrects the February–June limit to 42. A reader asking in March and a reader looking back from April can both ask about **the same March day** and have different well-supported answers.

The [master plan](plan.md) is the governing v1.2 protocol for an *Information Processing & Management* regular research article. The study is at G0, the literature and scope review. The worked examples are synthetic. Scientific outcomes, data rights, budgets and thresholds are open.

## Reproduce the bootstrap check

From this directory, using CPython 3.12.8, run the following command. It uses the standard library and the development fixtures included here.

```sh
python3 -I -B -m unittest discover -s tests -v
```

The check validates the shape, provenance references and cutoffs of the Appendix B example. The first research milestone is a reviewable gap decision. See the [research questions](research/questions.md), [protocol](research/protocol.md), [architecture](docs/architecture.md) and [work board](research/milestones.md).
