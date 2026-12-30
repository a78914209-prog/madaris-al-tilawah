"""Regression tests for the offline Madaris validator; run with unittest."""
import copy
import json
import unittest
from pathlib import Path

import validate_data

DATA = Path(__file__).resolve().parents[1] / "data.json"


class MadarisDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(DATA.read_text(encoding="utf-8"))

    def test_current_data_is_structurally_valid(self):
        errors, _warnings = validate_data.validate(self.rows)
        self.assertEqual(errors, [])

    def test_source_list_inventory_and_confirmed_duplicate_are_preserved(self):
        self.assertEqual(len(self.rows), 96)
        self.assertEqual(self.rows[8]["name"], "احمد احمد نعینع")
        self.assertIn("احمد نعینع", self.rows[8]["aliases"])
        self.assertEqual([row["index"] for row in self.rows], list(range(1, 97)))
        by_index = {row["index"]: row["name"] for row in self.rows}
        self.assertEqual(by_index[43], "شیخ محمد الصیفی")
        self.assertEqual(by_index[81], "محمد الصیفی")
        self.assertEqual(by_index[43], "شیخ " + by_index[81])
        self.assertEqual(self.rows[80].get("same_person_as"), 43)
        self.assertTrue(self.rows[80].get("identity_note"))

    def test_dangling_claim_source_reference_is_an_error(self):
        data = copy.deepcopy(self.rows)
        data[0]["claims"][0]["source_ids"] = ["not-present"]
        errors, _ = validate_data.validate(data)
        self.assertTrue(any("does not resolve" in error for error in errors))

    def test_duplicate_source_ids_are_an_error(self):
        data = copy.deepcopy(self.rows)
        data[0]["sources"][1]["id"] = data[0]["sources"][0]["id"]
        errors, _ = validate_data.validate(data)
        self.assertTrue(any("duplicate local source id" in error for error in errors))

    def test_empty_research_record_is_warning_not_failure(self):
        empty = [{"index": 1, "name": "Example", "aliases": [], "claims": [], "sources": [], "recordings": []}]
        errors, warnings = validate_data.validate(empty)
        self.assertEqual(errors, [])
        self.assertTrue(any("research is pending" in warning for warning in warnings))

    def test_json_schema_file_is_valid_json(self):
        schema_path = Path(__file__).with_name("data.schema.json")
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(schema["type"], "array")


if __name__ == "__main__":
    unittest.main()
