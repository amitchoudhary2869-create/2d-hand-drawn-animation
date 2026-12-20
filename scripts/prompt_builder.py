import json
from pathlib import Path


def build_prompts(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as file:
        story = json.load(file)

    characters = story.get("characters", [])
    scenes = story.get("scenes", [])

    if not scenes:
        raise ValueError("No scenes found!")

    character_details = "\n".join(
        f"{c['name']}: {c.get('appearance', '')}"
        for c in characters
    )

    prompts = []

    for scene in scenes:
        prompt = f"""
Create a beautiful 2D hand-drawn cartoon illustration.

STYLE:
Traditional hand-drawn cartoon, clean outlines,
expressive faces, vibrant colors, storybook quality.

CHARACTER CONSISTENCY:
{character_details}

SCENE:
{scene.get('title', '')}

BACKGROUND:
{scene.get('background', '')}

ACTION:
{scene.get('action', '')}

IMAGE DESCRIPTION:
{scene.get('image_prompt', '')}

IMPORTANT:
Keep all character appearances consistent.
Do not add text, subtitles or watermarks.
"""
        prompts.append({
            "scene_number": scene.get("scene_number"),
            "prompt": prompt.strip()
        })

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(prompts, file, indent=4, ensure_ascii=False)

    print(f"Created {len(prompts)} image prompts!")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    build_prompts(
        "examples/sample_story.json",
        "output/image_prompts.json"
    )
