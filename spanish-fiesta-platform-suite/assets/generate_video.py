import os
from PIL import Image
from moviepy.editor import ImageClip, TextClip, CompositeVideoClip, AudioFileClip

def make_video(script, mascot_path, output_path, bg_color=(253,216,53)):
    # Mascot and logo
    mascot = Image.open(mascot_path).resize((140,140))
    mascot.save("temp_mascot.png")
    txt = TextClip(script, fontsize=40, color='red', font='Arial-Bold', size=(800, None)).set_position(('center', 80)).set_duration(6)
    mascot_clip = ImageClip("temp_mascot.png").set_position((30, 20)).set_duration(6)
    bg = ImageClip("temp_bg.png", ismask=False).set_duration(6)
    final = CompositeVideoClip([bg, mascot_clip, txt])
    final.write_videofile(output_path, fps=24)
    os.remove("temp_mascot.png")

# Generate background
bg_img = Image.new("RGB", (960, 540), (253,216,53))
bg_img.save("temp_bg.png")

# Example usage
make_video("Welcome to Spanish Fiesta!\nLearn Spanish & English with games, videos, and fun!", "parrot_mascot.png", "welcome_spanish_fiesta.mp4")