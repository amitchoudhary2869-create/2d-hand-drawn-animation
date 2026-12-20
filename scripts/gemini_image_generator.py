import os
import json
import base64
from pathlib import Path
from google import genai

MODEL = "gemini-3.1-flash-image"

def generate_images(story_file):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing!")

    client = genai.Client(api_key=api_key)

    with open(story_file, "r", encoding="utf-8") as file:
        story = json.load(file)

    output_dir = Path("assets/frames")
    output_dir.mkdir(parents=True, exist_ok=True)

    scenes = story.get("scenes", [])

    if not scenes:
        raise ValueError("No scenes found!")

    for scene in scenes:
        number = scene.get("scene_number")
        prompt = scene.get("image_prompt", "")

        if not prompt.strip():
            raise ValueError(f"Scene {number}: Image prompt missing!")

        full_prompt = f"""
Create a high-quality 2D hand-drawn cartoon scene.

Visual style: Traditional 2D animated storybook,
clean outlines, expressive characters, beautiful
illustrated backgrounds, consistent art style.

Scene: {scene.get('title', '')}
Background: {scene.get('background', '')}
Action: {scene.get('action', '')}

Image instructions:
{prompt}

Do not include subtitles, text or watermarks.
"""

        print(f"Generating image for Scene {number}...")

        response = client.interactions.create(
            model=MODEL,
            input=full_prompt,
            response_format={
                "type": "image",
                "mime_type": "image/jpeg",
                "aspect_ratio": "16:9",
                "image_size": "1K"
            }
        )

        generated_image = response.output_image

        if not generated_image or not generated_image.data:
            raise RuntimeError(
                f"Gemini returned no image for Scene {number}"
            )

        image_data = base64.b64decode(generated_image.data)

        if not image_data:
            raise RuntimeError(
                f"Empty image data for Scene {number}"
            )

        image_path = output_dir / f"scene_{number:03d}.jpg"
        image_path.write_bytes(image_data)

        print(f"Saved: {image_path}")

    print("\nAll scene images generated successfully!")


if __name__ == "__main__":
    generate_images("examples/sample_story.json")
