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
                "# Challenges\n- `stylized-lantern-prop`\n", encoding="utf-8"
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


if __name__ == "__main__":
    unittest.main()
