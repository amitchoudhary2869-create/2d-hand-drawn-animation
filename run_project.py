from scripts.project_validator import validate_project
from scripts.character_consistency import check_character_consistency
from scripts.prompt_builder import build_prompts
from scripts.duration_calculator import calculate_duration


STORY_FILE = "examples/sample_story.json"


def main():
    print("\n================================")
    print("  2D ANIMATION PROJECT RUNNER")
    print("================================")

    print("\n1. Validating project...")
    if not validate_project(STORY_FILE):
        print("\nProject validation failed!")
        return

    print("\n2. Checking character consistency...")
    if not check_character_consistency(STORY_FILE):
        print("\nCharacter check failed!")
        return

    print("\n3. Generating image prompts...")
    build_prompts(
        STORY_FILE,
        "output/image_prompts.json"
    )

    print("\n4. Calculating video duration...")
    calculate_duration(STORY_FILE)

    print("\n================================")
    print("  PROJECT PREPARATION COMPLETE")
    print("================================")
    print("Next: Generate actual scene images.")


if __name__ == "__main__":
    main()
