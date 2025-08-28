import os
from moviepy.editor import ImageClip, TextClip, CompositeVideoClip, AudioFileClip, concatenate_videoclips

# Paths for assets
MASCOT_PATH = "assets/parrot_mascot.png"
LOGO_PATH = "assets/fiesta_logo.png"

# Example video scripts
YOUTUBE_SCRIPTS = [
    {
        "title": "Welcome to Spanish Fiesta!",
        "lines": [
            "¡Hola! Welcome to Spanish Fiesta, the most fun way to learn Spanish and English!",
            "With 120 interactive games, audio, and videos, you'll master Spanish in no time!",
            "Subscribe for daily challenges and join the Fiesta!",
            "¡Hasta pronto!"
        ]
    },
    {
        "title": "Top 10 Fun Spanish Learning Games",
        "lines": [
            "Here are the Top 10 Spanish Fiesta games to boost your Spanish!",
            "Wordsearch, Hangman, Memory, Matching, Pig Latin, Bingo, Spelling Bee, Sentence Builder, Flashcard Race, Grammar Quiz.",
            "Play now and have fun learning!",
            "¡Viva el aprendizaje!"
        ]
    }
]
TIKTOK_SCRIPTS = [
    {
        "title": "Spanish Word of the Day",
        "lines": [
            "Mascot: Hola, amigos!",
            "Word: Fiesta",
            "Audio: Native voice - Fiesta",
            "It means 'party' in Spanish! 🎉",
            "Mascot dances!"
        ]
    },
    {
        "title": "Pig Latin in 10 Seconds!",
        "lines": [
            "Mascot: Let's play Pig Latin!",
            "Word: Fiesta",
            "Pig Latin: iestafay",
            "Try it yourself!",
            "Logo outro"
        ]
    }
]

def generate_video(script, mascot_path, logo_path, output_path, resolution, duration_per_line=2.5):
    clips = []
    # Add logo intro
    logo_clip = ImageClip(logo_path).resize(height=120)
    logo_bg = TextClip("Spanish Fiesta", fontsize=70, color="#E53935", font='Arial-Bold', size=resolution).set_duration(2)
    logo_composite = CompositeVideoClip([
        logo_bg.set_duration(2),
        logo_clip.set_position(('center', 100)).set_duration(2)
    ], size=resolution).set_duration(2)
    clips.append(logo_composite)

    # Main content
    y_pos = 300 if resolution[1] > 800 else 500
    for i, line in enumerate(script["lines"]):
        mascot_clip = ImageClip(mascot_path).resize(height=180).set_position(("center", y_pos)).set_duration(duration_per_line)
        txt_clip = TextClip(line, fontsize=50, color="#43A047", font='Arial-Bold', size=(resolution[0]-100, None)).set_position(("center", y_pos + 150)).set_duration(duration_per_line)
        bg_clip = TextClip("", bg_color="#FDD835", size=resolution).set_duration(duration_per_line)
        composite = CompositeVideoClip([bg_clip, mascot_clip, txt_clip], size=resolution).set_duration(duration_per_line)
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
    filename = f"assets/videos/youtube_{script['title'].replace(' ', '_').lower()}.mp4"
    generate_video(script, MASCOT_PATH, LOGO_PATH, filename, resolution=(1280, 720), duration_per_line=3)

# Generate TikTok videos (vertical)
for script in TIKTOK_SCRIPTS:
    filename = f"assets/videos/tiktok_{script['title'].replace(' ', '_').lower()}.mp4"
    generate_video(script, MASCOT_PATH, LOGO_PATH, filename, resolution=(720, 1280), duration_per_line=2)

print("Spanish Fiesta YouTube and TikTok videos generated in assets/videos/")