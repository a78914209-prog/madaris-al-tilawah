"""Regression tests for the offline Madaris validator; run with unittest."""
import copy
import hashlib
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

    def test_first_ten_refresh_preserves_catalogue_names_and_later_records(self):
        self.assertEqual(len(self.rows), 96)
        self.assertEqual(self.rows[6]["name"], "یوسف البهتیمی")
        self.assertIn("كامل يوسف البهتيمي", self.rows[6]["aliases"])
        identity_note = next(c for c in self.rows[6]["claims"] if "محمد زكي يوسف" in c["fa"])
        self.assertIn("نه سند ثبت احوال", identity_note["fa"])
        self.assertTrue(all(len(row["recordings"]) >= 3 for row in self.rows[:10]))
        unchanged_tail = json.dumps(
            self.rows[10:], ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")
        self.assertEqual(hashlib.sha256(unchanged_tail).hexdigest(),
                         "e4a0678857c6bc24f3a582211c5268f66eeed45e522d7c683371f8801a8229c3")

    def test_qurantv_updates_are_legitimate_and_legacy_recordings_are_preserved(self):
        expected_pages = {
            1: ["https://qurantv.ir/content/12143", "https://qurantv.ir/content/7714"],
            2: ["https://qurantv.ir/info/8475"],
            3: ["https://qurantv.ir/info/79603"],
            4: ["https://qurantv.ir/info/68969"],
        }
        observed_pages = {}
        for row in self.rows[:4]:
            works = [item for item in row["recordings"]
                     if item.get("official_source") == "iran-quran-tv-official"
                     and item.get("official_source_verified") is True]
            observed_pages[row["index"]] = [item["provider_page"] for item in works]
            self.assertTrue(all(item.get("url") is None for item in works))
        self.assertEqual(observed_pages, expected_pages)

        newly_added_pages = {url for index, urls in expected_pages.items() if index > 1 for url in urls}
        legacy_recordings = [item for row in self.rows for item in row["recordings"]
                             if item.get("provider_page") not in newly_added_pages]
        legacy_bytes = json.dumps(
            legacy_recordings, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")
        self.assertEqual(hashlib.sha256(legacy_bytes).hexdigest(),
                         "87260f262deb531a080b4650ca65af85d19b5ef7bfbdd350f371002e6a6e4c1f")
        self.assertTrue(any(claim["section"] == "style" for row in self.rows[:10] for claim in row["claims"]))

    def test_first_reciter_has_two_verified_qurantv_pages_and_no_unverified_direct_media(self):
        row = self.rows[0]
        works = [item for item in row["recordings"] if item.get("official_source_verified") is True]
        self.assertEqual([work["provider_page"] for work in works], [
            "https://qurantv.ir/content/12143", "https://qurantv.ir/content/7714"
        ])
        self.assertTrue(all(work["url"] is None and work["official_source"] == "iran-quran-tv-official" for work in works))
        self.assertEqual([item["title"] for item in row["recordings"][:3]], [
            "الفاتحه (۱)؛ کامل، حفص", "التوبه (۹)؛ کامل، حفص", "الانشقاق (۸۴)؛ کامل، حفص"
        ])
        errors, _warnings = validate_data.validate(self.rows)
        self.assertEqual(errors, [])
        invalid = copy.deepcopy(self.rows)
        invalid[0]["recordings"][-1]["provider_page"] = "https://qurantv.ir.evil/content/7714"
        errors, _warnings = validate_data.validate(invalid)
        self.assertTrue(any("verified QuranTV work must link" in error for error in errors))

    def test_first_reciter_presentation_is_trilingual_and_cited(self):
        row = self.rows[0]
        self.assertEqual(set(row["presentation"]), {"introduction", "style"})
        local_ids = {source["id"] for source in row["sources"]}
        for section in row["presentation"].values():
            self.assertTrue(all(section[lang].strip() for lang in ("fa", "ar", "en")))
            self.assertTrue(set(section["source_ids"]).issubset(local_ids))
        for row in self.rows:
            for recording in row["recordings"]:
                self.assertIn("catalogue_api", recording)
                self.assertIn("rights_source", recording)
                self.assertTrue(recording["duration"] is None or isinstance(recording["duration"], str))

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
