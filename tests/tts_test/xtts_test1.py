# import torch
# from TTS.api import TTS
# from TTS.utils.manage import ModelManager

# # pip uninstall torch torchaudio torchvision -y
# # pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
# pip uninstall transformers 
# pip install -U transformers==4.41.0
# pip install torch==2.2.2 torchaudio==2.2.2

# # Get device
# device = "cuda" if torch.cuda.is_available() else "cpu"
# manager = ModelManager()

# # print(manager.list_models())

# # List available 🐸TTS models
# print(TTS().list_models())

# tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=True).to(device)



import torch
from TTS.api import TTS

# IMPORTANT FIX
torch.serialization._use_new_zipfile_serialization = False

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2", gpu=True)

tts.tts_to_file(text="sure bavin....i agree with you....i'll do what you say", 
                speaker_wav="/home/bavin/my_ws/personal_agent/Sigmund.mp3", 
                language="en", 
                file_path="output.wav")
