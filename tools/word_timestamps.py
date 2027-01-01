#!/usr/bin/env python3
"""WhisperX ka kaam (har word ka exact time) faster-whisper se — CPU par
halka, torch nahi chahiye. Sync ke liye yahi istemal karo.
Usage: python tools/word_timestamps.py voiceover.mp3 [model=small]"""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

def load_audio(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000",
         "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)

def main():
    path = sys.argv[1]
    model_name = sys.argv[2] if len(sys.argv) > 2 else "small"
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(load_audio(path), language="hi",
                                   word_timestamps=True)
    words = [{"word": w.word.strip(), "start": round(w.start, 3),
              "end": round(w.end, 3)}
             for s in segments for w in (s.words or [])]
    print(json.dumps(words, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
