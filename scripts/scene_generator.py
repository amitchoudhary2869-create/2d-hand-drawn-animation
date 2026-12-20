import json
import argparse
from pathlib import Path


def generate_scene_plan(input_file, output_file):

    input_path = Path(input_file)

    if not input_path.exists():
        raise FileNotFoundError(
            f"Story file not found: {input_file}"
        )

    with open(input_path, "r", encoding="utf-8") as file:
        story = json.load(file)

    scenes = story.get("scenes", [])

    if not scenes:
        raise ValueError("No scenes found in story JSON!")

    output_data = {
        "animation_style": "2D Hand-Drawn Cartoon",
        "fps": 24,
        "scenes": []
    }

    for index, scene in enumerate(scenes, start=1):

        scene_data = {
            "scene_number": index,
            "title": scene.get("title", f"Scene {index}"),
            "description": scene.get("description", ""),
            "characters": scene.get("characters", []),
            "background": scene.get("background", ""),
            "shots": scene.get("shots", []),
            "narration": scene.get("narration", "")
        }

        output_data["scenes"].append(scene_data)

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            output_data,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Scene plan created: {output_path}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    generate_scene_plan(args.input, args.output)
