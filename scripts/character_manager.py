import json
from pathlib import Path


def create_character_profiles(characters, output_file):

    if not isinstance(characters, list):
        raise ValueError("Characters must be a list!")

    profiles = {}

    for character in characters:

        if "id" not in character or "name" not in character:
            raise ValueError(
                "Every character needs an id and name!"
            )

        character_id = character["id"]

        if character_id in profiles:
            raise ValueError(
                f"Duplicate character ID: {character_id}"
            )

        profiles[character_id] = {
            "id": character_id,
            "name": character["name"],
            "age": character.get("age", ""),
            "appearance": character.get("appearance", ""),
            "face": character.get("face", ""),
            "hair": character.get("hair", ""),
            "clothing": character.get("clothing", ""),
            "body_type": character.get("body_type", ""),
            "colors": character.get("colors", {}),
            "expressions": character.get(
                "expressions",
                ["happy", "sad", "angry", "surprised"]
            )
        }

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            profiles,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Character profiles saved: {output_path}")


if __name__ == "__main__":

    sample_characters = [
        {
            "id": "character_01",
            "name": "Rahul",
            "age": "12",
            "appearance": "Young cartoon boy",
            "face": "Round face, expressive eyes",
            "hair": "Short black hair",
            "clothing": "Yellow shirt and blue trousers",
            "body_type": "Slim",
            "colors": {
                "hair": "black",
                "shirt": "yellow",
                "trousers": "blue"
            }
        }
    ]

    create_character_profiles(
        sample_characters,
        "output/character_profiles.json"
    )
