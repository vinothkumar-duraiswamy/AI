import random
import os
import numpy as np
from PIL import Image, ImageFilter
from moviepy.editor import (
    ImageClip, AudioFileClip, CompositeAudioClip,
    CompositeVideoClip, concatenate_videoclips
)
from moviepy.audio.fx.all import audio_loop  # ✅ ADDED for looping background music

# === CONFIGURATION ===
image_folder = r"F:\Projects\AI\scenes"
audio_folder = r"F:\Projects\AI\voiceovers_tamil"
bg_music_path = r"F:\Projects\AI\background\background.mp3"
output_video = "temple_story_cinematic_vertical.mp4"

duration = 6  # seconds per scene
final_resolution = (1080, 1920)  # vertical resolution for YouTube Shorts

# === FUNCTIONS ===
def cinematic_motion(clip):
    """Apply smooth cinematic motion."""
    effect = random.choice(["slide_left", "slide_right", "tilt", "push_in", "pull_out"])
    if effect == "slide_left":
        return clip.set_position(lambda t: (-15 * t, 'center'))
    elif effect == "slide_right":
        return clip.set_position(lambda t: (15 * t, 'center'))
    elif effect == "tilt":
        return clip.rotate(lambda t: 0.5 * t).resize(lambda t: 1.02 + t * 0.01)
    elif effect == "push_in":
        return clip.resize(lambda t: 1 + 0.05 * t)
    elif effect == "pull_out":
        return clip.resize(lambda t: 1.05 - 0.05 * t)
    return clip

def make_vertical_clip(image_path, audio_path):
    """Create vertical clip with blurred background and cinematic motion."""
    # Load image with PIL and blur
    pil_image = Image.open(image_path).convert("RGB")
    pil_image = pil_image.resize(final_resolution, Image.LANCZOS)
    blurred_bg = pil_image.filter(ImageFilter.GaussianBlur(radius=25))
    blurred_clip = ImageClip(np.array(blurred_bg), duration=duration)

    # Foreground image - fit height, keep centered
    fg_clip = ImageClip(image_path, duration=duration).resize(height=final_resolution[1])
    fg_clip = fg_clip.set_position("center")

    # Combine background + foreground
    composite = CompositeVideoClip([blurred_clip, fg_clip], size=final_resolution)

    # Apply cinematic motion
    composite = cinematic_motion(composite)

    # Attach voiceover
    audio_clip = AudioFileClip(audio_path)
    composite = composite.set_audio(audio_clip)

    return composite

def smooth_transition(prev_clip, next_clip):
    """Crossfade for smooth transition (no alpha glitch)."""
    return prev_clip.crossfadeout(0.3), next_clip.crossfadein(0.3)

# === STEP 1: Load Clips ===
clips = []
for i in range(1, 11):
    image_path = os.path.join(image_folder, f"{i}.png")
    audio_path = os.path.join(audio_folder, f"{i}.mp3")
    clips.append(make_vertical_clip(image_path, audio_path))

# === STEP 2: Apply Transitions ===
final_clips = []
for idx in range(len(clips) - 1):
    c1, c2 = smooth_transition(clips[idx], clips[idx + 1])
    if idx == 0:
        final_clips.append(c1)
    final_clips.append(c2)

final_video = concatenate_videoclips(final_clips, method="compose")

# === STEP 3: Add Background Music (FIXED) ===
bg_music = AudioFileClip(bg_music_path).volumex(0.08)
bg_music = audio_loop(bg_music, duration=final_video.duration)  # ✅ Loops or trims perfectly
final_audio = CompositeAudioClip([final_video.audio, bg_music])
final_video = final_video.set_audio(final_audio)

# === STEP 4: Export Final Video ===
final_video.write_videofile(
    output_video,
    fps=30,
    codec="libx264",
    audio_codec="aac",
    threads=4,
    preset="medium"
)
