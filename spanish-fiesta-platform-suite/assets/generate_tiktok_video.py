from moviepy.editor import *
def make_tiktok_word_video(word, meaning, mascot_path, output_path):
    bg = ColorClip(size=(1080,1920), color=(253,216,53)).set_duration(8)
    mascot = ImageClip(mascot_path).resize(height=400).set_position(('center',300)).set_duration(8)
    txt = TextClip(f"{word}: {meaning}", fontsize=90, color='red', font='Arial-Bold', size=(900, None)).set_position(('center',900)).set_duration(8)
    final = CompositeVideoClip([bg, mascot, txt])
    final.write_videofile(output_path, fps=30)
make_tiktok_word_video("Fiesta", "Party 🎉", "parrot_mascot.png", "tiktok_word_fiesta.mp4")