
import re
import tempfile
from functools import lru_cache

from faster_whisper import WhisperModel


# Load the AI model only once
@lru_cache(maxsize=1)
def load_model():
    return WhisperModel(
        "base",
        device="cpu",
        compute_type="int8"
    )


def transcribe_audio(audio_bytes):

    # Save recorded audio temporarily
    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    ) as audio_file:

        audio_file.write(audio_bytes)
        audio_path = audio_file.name

    try:
        model = load_model()

        segments, info = model.transcribe(
            audio_path,
            beam_size=5
        )

        transcript = " ".join(
            segment.text.strip()
            for segment in segments
        ).strip()

        duration = info.duration

        return transcript, duration

    finally:
        import os
        if os.path.exists(audio_path):
            os.remove(audio_path)


def analyze_speech(transcript, duration):

    words = re.findall(r"\b[\w']+\b", transcript.lower())

    word_count = len(words)

    filler_words = [
        "um", "uh", "actually",
        "basically", "literally",
        "like", "you know"
    ]

    filler_count = sum(
        words.count(word)
        for word in filler_words
    )

    duration_minutes = duration / 60 if duration > 0 else 0

    speaking_speed = (
        round(word_count / duration_minutes)
        if duration_minutes > 0 else 0
    )

    if speaking_speed < 100:
        feedback = "Your speaking pace is relatively slow. Try maintaining a natural conversational speed."
    elif speaking_speed <= 160:
        feedback = "Your speaking pace is within a commonly comfortable conversational range."
    else:
        feedback = "Your speaking pace is relatively fast. Try slowing down and speaking clearly."

    return {
        "word_count": word_count,
        "filler_count": filler_count,
        "speaking_speed": speaking_speed,
        "feedback": feedback
    }
