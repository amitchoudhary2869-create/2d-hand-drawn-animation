from pathlib import Path
import json


def create_frame_sequence(
    frame_directory,
    output_file,
    fps=24
):

    frame_path = Path(frame_directory)

    if not frame_path.exists():
        raise FileNotFoundError(
            f"Frame directory not found: {frame_directory}"
        )

    if fps <= 0:
        raise ValueError("FPS must be greater than zero!")

    valid_extensions = {
        ".png", ".jpg", ".jpeg", ".webp"
    }

    frames = sorted(
        [
            file for file in frame_path.iterdir()
            if file.is_file()
            and file.suffix.lower() in valid_extensions
        ],
        key=lambda file: file.name
    )

    if not frames:
        raise ValueError("No animation frames found!")

    sequence = {
        "animation_type": "2D Frame-by-Frame",
        "fps": fps,
        "total_frames": len(frames),
        "duration_seconds": len(frames) / fps,
        "frames": [
            {
                "frame_number": index,
                "image": str(frame.resolve()),
                "duration": 1 / fps
            }
            for index, frame in enumerate(frames, start=1)
        ]
    }

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            sequence,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Animation sequence created: {output_path}")
    print(f"Total frames: {len(frames)}")
    print(f"Duration: {len(frames) / fps:.2f} seconds")


if __name__ == "__main__":

    create_frame_sequence(
        "assets/frames",
        "output/frame_sequence.json",
        fps=24
    )
