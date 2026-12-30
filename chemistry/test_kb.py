import re
import unittest
from pathlib import Path

import kb


class KnowledgeBaseTests(unittest.TestCase):
    def test_topics_are_unique_and_structured(self):
        records = list(kb.records())
        self.assertGreaterEqual(len(records), 12)
        self.assertEqual(len(records), len({r["id"] for r in records}))
        for record in records:
            for heading in ("Concepts", "Worked example", "Limitations and safety", "Further reading"):
                self.assertIn("## " + heading, record["content"])
            self.assertIn("Tags:", record["content"])
            self.assertEqual(len(record["sha256"]), 64)

    def test_search(self):
        for query, expected in [("stoichiometry molar concentration", "stoichiometry-and-solutions"),
                                ("spectroscopy calibration", "measurement-and-spectroscopy"),
                                ("RAMP hazard SDS", "research-safety"),
                                ("SMILES descriptor molecular", "molecular-data-and-modeling"),
                                ("vapor pressure phase transitions", "phase-transitions"),
                                ("equilibrium calculations", "equilibrium-calculations"),
                                ("repeatability standard uncertainty", "measurement-uncertainty"),
                                ("Margules nonideal solutions", "nonideal-solutions"),
                                ("tetrahedral chirality", "stereochemistry"),
                                ("octahedral coordination geometric isomerism", "coordination-geometries"),
                                ("functional groups molecular graph motifs", "functional-groups"),
                                ("cubic unit cells packing fraction", "cubic-unit-cells"),
                                ("monoprotic acid charge balance", "monoprotic-acid-equilibrium"),
                                ("diprotic coupled equilibrium", "diprotic-equilibrium"),
                                ("correlated combined uncertainty covariance", "combined-uncertainty"),
                                ("molecular graph topology descriptors", "molecular-graph-descriptors"),
                                ("grouped molecular benchmark splits", "grouped-benchmark-split"),
                                ("quantum particle infinite well", "quantum-infinite-well"),
                                ("independent measurement uncertainty budget", "uncertainty-budget"),
                                ("coupled ideal monoprotic equilibria", "mixed-monoprotic-equilibrium"),
                                ("reduced Lennard Jones pair potential", "lennard-jones-potential")]:
            with self.subTest(query=query):
                self.assertIn(expected, [r["id"] for _, r in kb.search(query)[:3]])
        self.assertEqual(kb.search("zzzznotachemistryterm"), [])

    def test_index_contains_each_topic(self):
        for filename in ("INDEX.md", "llms.txt"):
            index = (kb.ROOT / filename).read_text(encoding="utf-8")
            for record in kb.records():
                self.assertIn("(" + record["path"] + ")", index)

    def test_relative_markdown_links_exist(self):
        for path in kb.ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" in link or link.startswith("#"):
                    continue
                self.assertTrue((path.parent / link.split("#")[0]).exists(), f"{path}: {link}")


if __name__ == "__main__":
    unittest.main()
