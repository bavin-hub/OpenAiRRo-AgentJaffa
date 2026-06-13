from faster_whisper import WhisperModel

model_size = "small"

# Run on GPU with FP16
model = WhisperModel(model_size, device="cuda", compute_type="float16")

# # or run on GPU with INT8
# # model = WhisperModel(model_size, device="cuda", compute_type="int8_float16")
# # or run on CPU with INT8
# # model = WhisperModel(model_size, device="cpu", compute_type="int8")

segments, info = model.transcribe("/home/bavin/my_ws/personal_agent/Sigmund.mp3", beam_size=5)

print("Detected language '%s' with probability %f" % (info.language, info.language_probability))

for segment in segments:
    print("[%.2fs -> %.2fs] %s" % (segment.start, segment.end, segment.text))


# tiny.en, 
# tiny, 
# base.en, 
# base, 
# small.en, 
# small, 
# medium.en, 
# medium, 
# large-v1, 
# large-v2, 
# large-v3, 
# large, 
# distil-large-v2, 
# distil-medium.en, 
# distil-small.en, 
# distil-large-v3, 
# distil-large-v3.5, 
# large-v3-turbo, turbo
