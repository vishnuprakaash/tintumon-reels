"""Usage: HF_HUB_DISABLE_XET=1 python3 engine/check_speech.py reels/<id>/gemini  (pip install faster-whisper). Writes down what each line sounds like; clarity only."""
import sys,glob
import soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
m=WhisperModel("smcproject/vegam-whisper-medium-ml-int8",device="cpu",compute_type="int8",cpu_threads=3)
for f in sorted(glob.glob(sys.argv[1]+'/*.wav')):
    s,_=m.transcribe(resample_poly(sf.read(f)[0],2,3).astype("float32"),language="ml",beam_size=3); print(f[-6:-4],''.join(x.text for x in s),flush=True)
