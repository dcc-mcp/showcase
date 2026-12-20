"""Unit tests for creative-challenges.json schema validation."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

import validate_creative_challenges as validator


def sample_catalog():
    return {
        "schema_version": "1.0.0",
        "catalog_id": "dcc-mcp-creative-challenges",
        "title": "Sample Challenges",
        "description": "Test catalog for validator checks.",
        "entry_contract": "docs/showcase/CONTRACT.md",
        "workflow_guide": "docs/agent-contribution-workflow.md",
        "challenges": [
            {
                "id": "stylized-lantern-prop",
                "title": "Stylized Lantern Prop",
                "difficulty": "intermediate",
                "category": "hero-prop",
                "workflow_type": "cross-dcc",
                "target_dccs": ["Maya", "Blender"],
                "prompt": "Author a brass clockwork lantern in Maya via DCC-MCP, transfer via USD to Blender, and render a studio turntable.",
                "deliverables": ["Hero still PNG", "Turntable MP4"],
                "quality_checklist": ["Clean bevels", "Verified USD scale"],
                "tags": ["hero-prop", "maya", "blender"],
            }
        ],
    }


class CreativeChallengesValidatorTests(unittest.TestCase):
    def test_repository_catalog_passes(self):
        root = Path(__file__).resolve().parents[1]
        errors = validator.validate_file(root / "creative-challenges.json", root=root)
        self.assertEqual(errors, [])

    def test_valid_catalog_with_docs_sync_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "showcase").mkdir(parents=True)
            (root / "docs" / "showcase" / "CONTRACT.md").write_text("# Contract\n", encoding="utf-8")
            (root / "docs" / "agent-contribution-workflow.md").write_text("# Workflow\n", encoding="utf-8")
            (root / "docs" / "creative-challenges.md").write_text(
                "# Challenges\n| `stylized-lantern-prop` | Lantern |\n", encoding="utf-8"
            )
            errors = validator.validate_catalog(sample_catalog(), root=root)
            self.assertEqual(errors, [])

    def test_duplicate_id_rejected(self):
        data = sample_catalog()
        data["challenges"].append(copy.deepcopy(data["challenges"][0]))
        errors = validator.validate_catalog(data)
        self.assertTrue(any("duplicate challenge id" in err for err in errors))

    def test_invalid_difficulty_and_workflow_rejected(self):
        data = sample_catalog()
        data["challenges"][0]["difficulty"] = "expert"
        data["challenges"][0]["workflow_type"] = "multi"
        errors = validator.validate_catalog(data)
        self.assertTrue(any("difficulty" in err for err in errors))
        self.assertTrue(any("workflow_type" in err for err in errors))

    def test_cross_dcc_requires_two_hosts(self):
        data = sample_catalog()
        data["challenges"][0]["target_dccs"] = ["Blender"]
        errors = validator.validate_catalog(data)
        self.assertTrue(any("at least 2 target_dccs" in err for err in errors))

    def test_private_path_rejected(self):
        data = sample_catalog()
        data["challenges"][0]["prompt"] = (
            "Export the render directly to C:\\Users\\alice\\Desktop\\secret.png and upload."
        )
        errors = validator.validate_catalog(data)
        self.assertTrue(any("private path" in err for err in errors))

    def test_missing_doc_entry_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "showcase").mkdir(parents=True)
            (root / "docs" / "showcase" / "CONTRACT.md").write_text("# Contract\n", encoding="utf-8")
            (root / "docs" / "agent-contribution-workflow.md").write_text("# Workflow\n", encoding="utf-8")
            (root / "docs" / "creative-challenges.md").write_text("# Empty\n", encoding="utf-8")
            errors = validator.validate_catalog(sample_catalog(), root=root)
            self.assertTrue(any("missing challenge id" in err for err in errors))

    def test_invalid_json_file_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "creative-challenges.json"
            bad.write_text("{not-json", encoding="utf-8")
            errors = validator.validate_file(bad)
            self.assertTrue(any("invalid JSON" in err for err in errors))

    def test_ref_path_traversal_and_absolute_paths_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            outer = Path(tmp)
            root = outer / "repo"
            (root / "docs" / "showcase").mkdir(parents=True)
            (root / "docs" / "showcase" / "CONTRACT.md").write_text("# Contract\n", encoding="utf-8")
            (root / "docs" / "agent-contribution-workflow.md").write_text("# Workflow\n", encoding="utf-8")
            (root / "docs" / "creative-challenges.md").write_text(
                "# Challenges\n| `stylized-lantern-prop` | Lantern |\n", encoding="utf-8"
            )
            secret = outer / "secret.txt"
            secret.write_text("top-secret\n", encoding="utf-8")

            for bad_ref in ("../secret.txt", "%2e%2e/secret.txt", str(secret), str(secret).replace("\\", "/")):
                data = sample_catalog()
                data["entry_contract"] = bad_ref
                errors = validator.validate_catalog(data, root=root)
                self.assertTrue(
                    any("entry_contract" in err and "escapes repository root" in err for err in errors),
                    f"expected rejection for {bad_ref!r}, got {errors}",
                )

            data = sample_catalog()
            data["workflow_guide"] = str(secret)
            errors = validator.validate_catalog(data, root=root)
            self.assertTrue(
                any("workflow_guide" in err and "escapes repository root" in err for err in errors)
            )

    def test_missing_referenced_doc_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir(parents=True)
            (root / "docs" / "creative-challenges.md").write_text(
                "# Challenges\n| `stylized-lantern-prop` | Lantern |\n", encoding="utf-8"
            )
            errors = validator.validate_catalog(sample_catalog(), root=root)
            self.assertTrue(any("entry_contract" in err for err in errors))
            self.assertTrue(any("workflow_guide" in err for err in errors))

    def test_top_level_and_extended_private_paths_rejected(self):
        for field, value in (
            ("title", "Catalog from D:/work/internal/repo"),
            ("description", r"Loaded from D:\work\private\briefs.json"),
            ("entry_contract", "file:///etc/passwd"),
            ("workflow_guide", "http://172.16.0.10/workflow.md"),
        ):
            data = sample_catalog()
            data[field] = value
            errors = validator.validate_catalog(data)
            self.assertTrue(
                any(err.startswith(f"{field}: contains private path or LAN IP") for err in errors),
                f"expected private path error for {field}={value!r}, got {errors}",
            )

    def test_short_prompt_and_tag_validation(self):
        data = sample_catalog()
        data["challenges"][0]["prompt"] = "Make a lantern."
        data["challenges"][0]["tags"] = ["ValidTag", "maya", "maya"]
        errors = validator.validate_catalog(data)
        self.assertTrue(any("concrete brief (>= 60 characters)" in err for err in errors))
        self.assertTrue(any("invalid format 'ValidTag'" in err for err in errors))
        self.assertTrue(any("duplicate value 'maya'" in err for err in errors))

    def test_single_dcc_requires_exactly_one_host(self):
        data = sample_catalog()
        data["challenges"][0]["workflow_type"] = "single-dcc"
        errors = validator.validate_catalog(data)
        self.assertTrue(any("exactly 1 target_dcc" in err for err in errors))

        data["challenges"][0]["target_dccs"] = ["Blender"]
        self.assertEqual(validator.validate_catalog(data), [])

    def test_stale_doc_entry_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "showcase").mkdir(parents=True)
            (root / "docs" / "showcase" / "CONTRACT.md").write_text("# Contract\n", encoding="utf-8")
            (root / "docs" / "agent-contribution-workflow.md").write_text("# Workflow\n", encoding="utf-8")
            (root / "docs" / "creative-challenges.md").write_text(
                "# Challenges\n"
                "| `stylized-lantern-prop` | Lantern |\n"
                "| `stale-index-id` | Old |\n"
                "### 2. Old Brief (`stale-header-id`)\n"
                "- `stale-bullet-id`\n",
                encoding="utf-8",
            )
            errors = validator.validate_catalog(sample_catalog(), root=root)
            for stale_id in ("stale-index-id", "stale-header-id", "stale-bullet-id"):
                self.assertTrue(
                    any(f"stale or unknown challenge id `{stale_id}`" in err for err in errors),
                    f"expected stale error for {stale_id}, got {errors}",
                )

    def test_trailing_newline_id_and_tag_rejected(self):
        data = sample_catalog()
        data["challenges"][0]["id"] = "stylized-lantern-prop\n"
        data["challenges"][0]["tags"] = ["maya\n", "blender"]
        errors = validator.validate_catalog(data)
        self.assertTrue(any(".id: must be a non-empty kebab-case slug" in err for err in errors))
        self.assertTrue(any("invalid format 'maya\\n'" in err for err in errors))

    def test_non_string_enum_values_rejected_without_type_error(self):
        data = sample_catalog()
        data["challenges"][0]["difficulty"] = []
        data["challenges"][0]["workflow_type"] = {}
        errors = validator.validate_catalog(data)
        self.assertTrue(any("difficulty" in err for err in errors))
        self.assertTrue(any("workflow_type" in err for err in errors))

    def test_missing_quick_index_row_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "showcase").mkdir(parents=True)
            (root / "docs" / "showcase" / "CONTRACT.md").write_text("# Contract\n", encoding="utf-8")
            (root / "docs" / "agent-contribution-workflow.md").write_text("# Workflow\n", encoding="utf-8")
            (root / "docs" / "creative-challenges.md").write_text(
                "# Challenges\n### 1. Lantern (`stylized-lantern-prop`)\n", encoding="utf-8"
            )
            errors = validator.validate_catalog(sample_catalog(), root=root)
            self.assertTrue(
                any("missing quick index row for `stylized-lantern-prop`" in err for err in errors),
                f"expected missing quick index row error, got {errors}",
            )

    def test_main_exit_codes(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(validator.main(["validate_creative_challenges.py", str(root / "creative-challenges.json")]), 0)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text("{invalid", encoding="utf-8")
            self.assertEqual(validator.main(["validate_creative_challenges.py", str(bad)]), 1)


if __name__ == "__main__":
    unittest.main()
