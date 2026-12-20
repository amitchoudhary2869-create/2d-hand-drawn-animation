import unittest
import tempfile
from pathlib import Path

from scripts.project_validator import validate_project
from scripts.character_consistency import check_character_consistency
from scripts.prompt_builder import build_prompts
from scripts.duration_calculator import calculate_duration


STORY_FILE = "examples/sample_story.json"


class TestAnimationProject(unittest.TestCase):

    def test_project_validation(self):
        self.assertTrue(validate_project(STORY_FILE))

    def test_character_consistency(self):
        self.assertTrue(
            check_character_consistency(STORY_FILE)
        )

    def test_duration_calculation(self):
        duration = calculate_duration(STORY_FILE)
        self.assertEqual(duration, 16)

    def test_prompt_generation(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "prompts.json"

            build_prompts(STORY_FILE, output)

            self.assertTrue(output.exists())
            self.assertGreater(output.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
