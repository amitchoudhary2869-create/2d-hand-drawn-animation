import cv2
from pathlib import Path


def render_video(
    frame_directory,
    output_file,
    fps=24,
    width=1920,
    height=1080
):

    frame_path = Path(frame_directory)

    if not frame_path.exists():
        raise FileNotFoundError(
            f"Frame directory not found: {frame_directory}"
        )

    frames = sorted(
        frame_path.glob("*.png")
    )

    if not frames:
        raise ValueError("No PNG frames found!")

    output_path = Path(output_file)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        str(output_path),
        fourcc,
        fps,
        (width, height)
    )

    if not writer.isOpened():
        raise RuntimeError("Could not initialize video writer!")

    try:
        for frame_file in frames:

            image = cv2.imread(str(frame_file))

            if image is None:
                raise ValueError(
                    f"Could not read frame: {frame_file}"
                )

            image = cv2.resize(
                image,
                (width, height)
            )

            writer.write(image)

    finally:
        writer.release()

    if not output_path.exists() or output_path.stat().st_size == 0:
        raise RuntimeError("Video rendering failed!")

    print(f"Video rendered successfully: {output_path}")


if __name__ == "__main__":

    render_video(
        "assets/frames",
        "output/final_video.mp4",
        fps=24
    )
