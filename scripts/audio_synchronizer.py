from pathlib import Path
from moviepy import VideoFileClip, AudioFileClip, CompositeAudioClip


def synchronize_audio(
    video_file,
    voiceover_file,
    output_file,
    music_file=None
):

    video_path = Path(video_file)
    voice_path = Path(voiceover_file)

    if not video_path.exists():
        raise FileNotFoundError("Video file not found!")

    if not voice_path.exists():
        raise FileNotFoundError("Voiceover file not found!")

    video = VideoFileClip(str(video_path))
    voiceover = AudioFileClip(str(voice_path))

    audio_tracks = [
        voiceover.with_start(0)
    ]

    music = None

    try:
        if music_file:

            music_path = Path(music_file)

            if not music_path.exists():
                raise FileNotFoundError(
                    "Background music not found!"
                )

            music = AudioFileClip(str(music_path))

            music = (
                music
                .with_volume_scaled(0.15)
                .with_duration(video.duration)
            )

            audio_tracks.append(music)

        final_audio = CompositeAudioClip(audio_tracks)

        final_video = video.with_audio(final_audio)

        output_path = Path(output_file)
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        final_video.write_videofile(
            str(output_path),
            codec="libx264",
            audio_codec="aac",
            fps=24
        )

        print("Audio synchronization completed!")

    finally:
        video.close()
        voiceover.close()

        if music is not None:
            music.close()


if __name__ == "__main__":

    synchronize_audio(
        "output/final_video.mp4",
        "assets/audio/voiceover.mp3",
        "output/final_video_with_audio.mp4"
    )
