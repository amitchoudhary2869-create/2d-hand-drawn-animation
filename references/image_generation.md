# 2D Hand-Drawn Image Generation Workflow

## 1. Character Artwork

Generate actual character artwork using an available AI image generation tool.

Create:
- Character front view
- Character side view
- Character back view
- Character expression sheet
- Character action poses

## 2. Background Artwork

Generate actual illustrated backgrounds for every scene.

Requirements:
- Hand-drawn 2D cartoon style
- Detailed environment
- Consistent colour palette
- Correct perspective
- No unnecessary text
- No watermarks

## 3. Scene Artwork

For every shot:
- Read the shot description.
- Identify required characters.
- Load character reference artwork.
- Generate the appropriate scene artwork.
- Verify the generated image.
- Save the image in the correct asset folder.

## 4. Image Validation

Check:
- Image file exists.
- Image opens successfully.
- Image is not blank.
- Correct dimensions.
- Correct character appearance.
- Correct background.
- No unwanted objects.

## 5. Asset Naming

Use consistent filenames:

characters/character_01.png

backgrounds/scene_01_background.png

frames/scene_01_frame_0001.png

frames/scene_01_frame_0002.png

## 6. Important Rules

- Never create fake image paths.
- Never assume an image was generated.
- Never render missing images.
- Never replace missing artwork with blank frames.
- Verify every generated image before animation.
-
