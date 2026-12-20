import json
from pathlib import Path


def validate_project(story_file):
    story_path = Path(story_file)

    if not story_path.exists():
        print("ERROR: Story file not found!")
        return False

    try:
        with open(story_path, "r", encoding="utf-8") as file:
            story = json.load(file)
    except json.JSONDecodeError:
        print("ERROR: Invalid JSON file!")
        return False

    errors = []

    # Check project information
    if not story.get("project"):
        errors.append("Project information is missing.")

    # Check characters
    characters = story.get("characters", [])

    if not characters:
        errors.append("No characters found.")

    for character in characters:
        if not character.get("name"):
            errors.append("Character name is missing.")

        if not character.get("appearance"):
            errors.append(
                f"Appearance missing for {character.get('name', 'Unknown')}"
            )

    # Check scenes
    scenes = story.get("scenes", [])

    if not scenes:
        errors.append("No scenes found.")

    for scene in scenes:
        number = scene.get("scene_number", "?")

        if not scene.get("background"):
            errors.append(f"Scene {number}: Background missing.")

        if not scene.get("action"):
            errors.append(f"Scene {number}: Action missing.")

        if scene.get("duration", 0) <= 0:
            errors.append(f"Scene {number}: Invalid duration.")

        if not scene.get("image_prompt"):
            errors.append(f"Scene {number}: Image prompt missing.")

    print("\n----- PROJECT VALIDATION REPORT -----")

    if errors:
        for error in errors:
            print("ERROR:", error)

        print(f"\nTotal errors: {len(errors)}")
        return False

    print("SUCCESS: Project structure is valid!")
    print(f"Characters: {len(characters)}")
    print(f"Scenes: {len(scenes)}")

    return True


if __name__ == "__main__":
    validate_project("examples/sample_story.json")
