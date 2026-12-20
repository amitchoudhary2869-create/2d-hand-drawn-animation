VIDEO_PRESETS = {
    "youtube": {
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "aspect_ratio": "16:9",
        "format": "mp4"
    },
    "shorts": {
        "width": 1080,
        "height": 1920,
        "fps": 24,
        "aspect_ratio": "9:16",
        "format": "mp4"
    }
}


def get_video_settings(video_type="youtube"):
    if video_type not in VIDEO_PRESETS:
        raise ValueError(
            "Choose 'youtube' or 'shorts'"
        )

    settings = VIDEO_PRESETS[video_type]

    print("----- VIDEO SETTINGS -----")

    for key, value in settings.items():
        print(f"{key}: {value}")

    return settings


if __name__ == "__main__":
    get_video_settings("youtube")
