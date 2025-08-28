import gentle
import sys

# You need gentle (pip install gentle) and the gentle English model
# Download: https://github.com/lowerquality/gentle/releases

def extract_phonemes(audio_path, transcript):
    resources = gentle.Resources()
    with gentle.resampled(audio_path) as wavfile:
        aligner = gentle.ForcedAligner(resources, transcript, nthreads=4, disfluency=False)
        result = aligner.transcribe(wavfile)
    for word in result.words:
        for phone in word.phones:
            print(f"{phone['phone']} at {phone['start']} seconds")
    return result

# Usage example:
extract_phonemes("mascot_welcome_en.mp3", "Hello! Welcome to Spanish Fiesta, the most fun way to learn Spanish and English!")