"""Check the supplied specification fixture before a resolver exists."""

import json
import unittest
from datetime import date
from pathlib import Path

FIXTURE = Path(__file__).parent / "fixtures" / "appendix_b"


def records(name):
    return [json.loads(line) for line in (FIXTURE / name).read_text().splitlines()]


class WorkedExample(unittest.TestCase):
    def setUp(self):
        self.docs = records("documents.jsonl")
        self.queries = records("queries.jsonl")
        self.expected = records("expected.jsonl")

    def test_replay_inputs(self):
        self.assertEqual([row["commit_seq"] for row in self.docs], list(range(1, 8)))
        self.assertEqual(len({d["doc_version_id"] for d in self.docs}), 7)
        published = [date.fromisoformat(row["published_on"]) for row in self.docs]
        self.assertLess(published[3], published[2])  # A late arrival.
        for row in self.docs:
            self.assertEqual(set(row), {"doc_version_id", "commit_seq", "published_on", "text"})
            self.assertTrue(row["text"].strip())

    def test_oracle_alignment_and_support_visibility(self):
        expected_ids = [f"q{n}" for n in range(1, 11)]
        self.assertEqual([q["query_id"] for q in self.queries], expected_ids)
        self.assertEqual([e["query_id"] for e in self.expected], expected_ids)
        for query, expected in zip(self.queries, self.expected, strict=True):
            with self.subTest(query=query["query_id"]):
                cutoff = query["publication_cutoff"]
                self.assertEqual(cutoff is not None, query["mode"] == "PUBLIC_AS_OF")
                visible = {d["doc_version_id"] for d in self.docs
                           if d["commit_seq"] <= query["system_cutoff_seq"]
                           and (cutoff is None or d["published_on"] <= cutoff)}
                self.assertTrue(expected["support_sets"])
                for support in expected["support_sets"]:
                    self.assertTrue(support and set(support) <= visible)
                self.assertTrue({"value", "status", "support_sets"}.isdisjoint(query))

    def test_historical_pairs(self):
        labels = {row["query_id"]: (row["status"], row["value"]) for row in self.expected}
        self.assertEqual((labels["q1"], labels["q2"]), (("ACCEPTED", 50), ("ACCEPTED", 42)))
        self.assertEqual(labels["q1"], labels["q3"])
        self.assertEqual(labels["q5"], ("ANNOUNCED", 60))
        self.assertEqual(labels["q6"], ("UNKNOWN", None))
        self.assertEqual(labels["q7"], labels["q9"])
        self.assertEqual((labels["q7"], labels["q8"]), (("UNKNOWN", None), ("ACCEPTED", 55)))
        self.assertEqual(labels["q8"], labels["q10"])
