from moviepy.editor import VideoFileClip, AudioFileClip, CompositeVideoClip, concatenate_videoclips
# Usage: Combine mascot animation with voiceover, backgrounds, text overlays, and confetti GIFs
def create_scene(anim_path, audio_path, bg_path, text, duration, out_path):
    mascot = VideoFileClip(anim_path).set_position(("center", 300)).set_duration(duration)
    bg = VideoFileClip(bg_path).resize((1280, 720)).set_duration(duration)
    txt = TextClip(text, fontsize=60, color="#E53935", font='Arial-Bold', size=(1200, None)).set_position(("center", 100)).set_duration(duration)
    audio = AudioFileClip(audio_path).set_duration(duration)
    composite = CompositeVideoClip([bg, mascot, txt], size=(1280, 720)).set_duration(duration).set_audio(audio)
    composite.write_videofile(out_path, fps=30)