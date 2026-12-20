# 2D Cartoon Video Rendering System

## 1. Rendering Engine

Use Python and FFmpeg for video rendering.

## 2. Input Assets

Collect:
- Character artwork
- Background artwork
- Animation frames
- Scene images
- Hindi voiceover
- Background music
- Sound effects

## 3. Image Processing

- Verify every image exists.
- Verify image dimensions.
- Maintain aspect ratio.
- Resize images correctly.
- Avoid blank or corrupted images.
- Preserve image quality.

## 4. Animation Processing

- Combine animation frames in correct order.
- Maintain frame timing.
- Synchronize character movement.
- Composite characters over backgrounds.
- Apply camera movements.
- Render scene transitions.

## 5. Audio Processing

- Add Hindi narration.
- Synchronize narration with scenes.
- Add suitable background music.
- Add sound effects.
- Balance audio levels.
- Avoid audio clipping.

## 6. Video Settings

Default:
- Resolution: 1920x1080
- FPS: 24
- Aspect ratio: 16:9
- Format: MP4
- Codec: H.264
- Audio: AAC

YouTube Shorts:
- Resolution: 1080x1920
- FPS: 24
- Aspect ratio: 9:16

## 7. Error Prevention

Before rendering:
- Check all asset paths.
- Check missing images.
- Check missing audio.
- Check frame sequences.
- Check scene durations.
- Check output directory.

Never generate a blank video.

## 8. Final Validation

After rendering:
- Verify MP4 exists.
- Verify video duration.
- Verify resolution.
- Verify video can be opened.
- Inspect sample frames.
- Confirm visible cartoon artwork.
- Confirm audio synchronization.

Only declare success after validation.
