import json


def calculate_duration(story_file):
    with open(story_file, "r", encoding="utf-8") as file:
        story = json.load(file)

    scenes = story.get("scenes", [])

    total_seconds = sum(
        scene.get("duration", 0)
        for scene in scenes
    )

    minutes = total_seconds // 60
    seconds = total_seconds % 60

    print("----- VIDEO DURATION REPORT -----")
    print(f"Total Scenes: {len(scenes)}")
    print(f"Total Duration: {minutes} min {seconds} sec")
    print(f"Total Seconds: {total_seconds}")

    return total_seconds


if __name__ == "__main__":
    calculate_duration("examples/sample_story.json")
