from PIL import Image
from pathlib import Path


def compose_scene(
    background_file,
    character_file,
    output_file,
    position=None
):

    background_path = Path(background_file)
    character_path = Path(character_file)

    if not background_path.exists():
        raise FileNotFoundError(
            f"Background not found: {background_file}"
        )

    if not character_path.exists():
        raise FileNotFoundError(
            f"Character not found: {character_file}"
        )

    background = Image.open(
        background_path
    ).convert("RGBA")

    character = Image.open(
        character_path
    ).convert("RGBA")

    # Resize character according to background
    target_height = int(background.height * 0.65)

    scale = target_height / character.height

    target_width = int(character.width * scale)

    character = character.resize(
        (target_width, target_height),
        Image.Resampling.LANCZOS
    )

    # Default character position
    if position is None:
        x = (background.width - character.width) // 2
        y = background.height - character.height
    else:
        x, y = position

    # Composite character over background
    background.alpha_composite(
        character,
        (x, y)
    )

    output_path = Path(output_file)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    background.convert("RGB").save(
        output_path,
        quality=95
    )

    print(f"Scene created successfully: {output_path}")


if __name__ == "__main__":

    compose_scene(
        "assets/backgrounds/background.png",
        "assets/characters/character.png",
        "output/scene_01.png"
    )
