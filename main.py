from fastapi import FastAPI
import base64
import numpy as np
from io import BytesIO
import soundfile as sf

app = FastAPI()

def compute_mode(arr):
  if len(arr) == 0:
    return 0.0
  vals, counts = np.unique(arr, return_counts=True)
  return float(vals[np.argmax(counts)])

@app.post("/")
async def analyze(data: dict):
  audio_base64 = data["audio_base64"]

  # decode
  audio_bytes = base64.b64decode(audio_base64)
  buffer = BytesIO(audio_bytes)

  # read audio (no resampling → deterministic)
  y, sr = sf.read(buffer)

  # if stereo → convert to mono
  if len(y.shape) > 1:
    y = np.mean(y, axis=1)

  y = y.astype(np.float64)

  # stats
  mean = float(np.mean(y))
  std = float(np.std(y))
  var = float(np.var(y))
  min_v = float(np.min(y))
  max_v = float(np.max(y))
  median = float(np.median(y))
  mode = compute_mode(y)
  range_v = float(max_v - min_v)

  return {
    "rows": int(len(y)),
    "columns": ["amplitude"],
    "mean": {"amplitude": mean},
    "std": {"amplitude": std},
    "variance": {"amplitude": var},
    "min": {"amplitude": min_v},
    "max": {"amplitude": max_v},
    "median": {"amplitude": median},
    "mode": {"amplitude": mode},
    "range": {"amplitude": range_v},
    "allowed_values": {},
    "value_range": {"amplitude": [min_v, max_v]},
    "correlation": []
  }
