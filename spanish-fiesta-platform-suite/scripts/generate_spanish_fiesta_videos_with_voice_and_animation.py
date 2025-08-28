import os
from moviepy.editor import ImageClip, TextClip, CompositeVideoClip, AudioFileClip, concatenate_videoclips
from moviepy.video.io.bindings import PIL_to_npimage
from PIL import Image, ImageSequence

# Paths for assets
MASCOT_STATIC_PATH = "assets/parrot_mascot.png"
MASCOT_GIF_PATH = "assets/parrot_mascot_animated.gif"
MASCOT_LOTTIE_PATH = "assets/parrot_mascot_lottie.gif"  # Export Lottie as GIF for MoviePy
LOGO_PATH = "assets/fiesta_logo.png"
AUDIO_DIR = "assets/audio/"

# Example video scripts with corresponding voiceover audio files
YOUTUBE_SCRIPTS = [
    {
        "title": "Welcome to Spanish Fiesta!",
        "lines": [
            {"text": "¡Hola! Welcome to Spanish Fiesta, the most fun way to learn Spanish and English!",
             "audio": AUDIO_DIR + "welcome_spanish_fiesta_1.mp3"},
            {"text": "With 120 interactive games, audio, and videos, you'll master Spanish in no time!",
             "audio": AUDIO_DIR + "welcome_spanish_fiesta_2.mp3"},
            {"text": "Subscribe for daily challenges and join the Fiesta!",
             "audio": AUDIO_DIR + "welcome_spanish_fiesta_3.mp3"},
            {"text": "¡Hasta pronto!",
             "audio": AUDIO_DIR + "welcome_spanish_fiesta_4.mp3"}
        ]
    }
]

TIKTOK_SCRIPTS = [
    {
        "title": "Spanish Word of the Day",
        "lines": [
            {"text": "Mascot: Hola, amigos!", "audio": AUDIO_DIR + "tiktok_word_1.mp3"},
            {"text": "Word: Fiesta", "audio": AUDIO_DIR + "tiktok_word_2.mp3"},
            {"text": "Audio: Native voice - Fiesta", "audio": AUDIO_DIR + "tiktok_word_3.mp3"},
            {"text": "It means 'party' in Spanish! 🎉", "audio": AUDIO_DIR + "tiktok_word_4.mp3"},
            {"text": "Mascot dances!", "audio": AUDIO_DIR + "tiktok_word_5.mp3"}
        ]
    }
]

def get_mascot_animation(duration, resolution):
    # Use GIF mascot animation (Lottie exported as GIF can be used here)
    mascot_gif = Image.open(MASCOT_GIF_PATH)
    frames = []
    for frame in ImageSequence.Iterator(mascot_gif):
        frame = frame.convert("RGBA").resize((180,180))
        img_np = PIL_to_npimage(frame)
        img_clip = ImageClip(img_np).set_duration(duration/mascot_gif.n_frames)
        frames.append(img_clip)
    mascot_anim = concatenate_videoclips(frames, method="compose").set_duration(duration)
    mascot_anim = mascot_anim.set_position(("center", 300))
    return mascot_anim

def generate_video_with_voice_and_animation(script, logo_path, output_path, resolution, mascot_anim_path, duration_per_line=3):
    clips = []
    # Add logo intro
    logo_clip = ImageClip(logo_path).resize(height=120)
    logo_bg = TextClip("Spanish Fiesta", fontsize=70, color="#E53935", font='Arial-Bold', size=resolution).set_duration(2)
    logo_composite = CompositeVideoClip([
        logo_bg.set_duration(2),
        logo_clip.set_position(('center', 100)).set_duration(2)
    ], size=resolution).set_duration(2)
    clips.append(logo_composite)

    # Main content with mascot animation and voiceover
    y_pos = 300 if resolution[1] > 800 else 500
    for line in script["lines"]:
        txt_clip = TextClip(line["text"], fontsize=50, color="#43A047", font='Arial-Bold', size=(resolution[0]-100, None)).set_position(("center", y_pos + 150)).set_duration(duration_per_line)
        bg_clip = TextClip("", bg_color="#FDD835", size=resolution).set_duration(duration_per_line)
        mascot_anim = get_mascot_animation(duration_per_line, resolution)
        audio_clip = AudioFileClip(line["audio"]).set_duration(duration_per_line)
        composite = CompositeVideoClip([bg_clip, mascot_anim, txt_clip], size=resolution).set_duration(duration_per_line)
        composite = composite.set_audio(audio_clip)
        clips.append(composite)

    # Logo outro
    outro_clip = ImageClip(logo_path).resize(height=120).set_position(('center', y_pos)).set_duration(2)
    outro_bg = TextClip("Subscribe & Join the Fiesta!", fontsize=50, color="#E53935", font='Arial-Bold', size=resolution).set_duration(2)
    outro_composite = CompositeVideoClip([
        outro_bg.set_duration(2),
        outro_clip.set_position(('center', y_pos)).set_duration(2)
    ], size=resolution).set_duration(2)
    clips.append(outro_composite)

    final_video = concatenate_videoclips(clips, method="compose")
    final_video.write_videofile(output_path, fps=24)

# Generate YouTube videos (horizontal)
for script in YOUTUBE_SCRIPTS:
    filename = f"assets/videos/youtube_{script['title'].replace(' ', '_').lower()}_voice_anim.mp4"
    generate_video_with_voice_and_animation(script, LOGO_PATH, filename, resolution=(1280, 720), mascot_anim_path=MASCOT_GIF_PATH, duration_per_line=3)

# Generate TikTok videos (vertical)
for script in TIKTOK_SCRIPTS:
    filename = f"assets/videos/tiktok_{script['title'].replace(' ', '_').lower()}_voice_anim.mp4"
    generate_video_with_voice_and_animation(script, LOGO_PATH, filename, resolution=(720, 1280), mascot_anim_path=MASCOT_GIF_PATH, duration_per_line=2)

print("Spanish Fiesta YouTube and TikTok videos with voiceover and mascot animation generated in assets/videos/")