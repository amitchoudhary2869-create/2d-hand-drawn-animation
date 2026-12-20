import json
from pathlib import Path


def check_character_consistency(story_file):
    path = Path(story_file)

    if not path.exists():
        print("ERROR: Story file not found!")
        return False

    with open(path, "r", encoding="utf-8") as file:
        story = json.load(file)

    characters = story.get("characters", [])
    scenes = story.get("scenes", [])

    if not characters:
        print("ERROR: No characters defined!")
        return False

    character_names = set()

    for character in characters:
        name = character.get("name", "").strip()
        appearance = character.get("appearance", "").strip()

        if not name or not appearance:
            print(f"WARNING: Missing details in character: {name}")
            continue

        character_names.add(name)
        print(f"Character verified: {name}")

    for scene in scenes:
        scene_number = scene.get("scene_number", "?")
        action = scene.get("action", "")

        print(f"Checking Scene {scene_number}...")

        for name in character_names:
            if name.lower() in action.lower():
                print(f"  Character found: {name}")

    print("\nCharacter consistency check completed!")
    return True


if __name__ == "__main__":
    check_character_consistency("examples/sample_story.json")
