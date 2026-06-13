import sounddevice as sd
import numpy as np
import tempfile
import scipy.io.wavfile as wav
from faster_whisper import WhisperModel

# pip install sounddevice
# sudo apt update
# sudo apt install libportaudio2 portaudio19-dev


model = WhisperModel(
    "small",
    device="cuda",
    compute_type="float16"
)

SAMPLE_RATE = 16000
CHUNK_SECONDS = 1

while True:
    print("Listening...")

    audio = sd.rec(
        int(CHUNK_SECONDS * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype=np.int16
    )

    sd.wait()

    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        wav.write(f.name, SAMPLE_RATE, audio)

        segments, _ = model.transcribe(
            f.name,
            beam_size=1,
            vad_filter=True
        )

        text = "".join(segment.text for segment in segments)

        # if text.strip():
        print(text)