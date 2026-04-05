from fastapi import FastAPI

app = FastAPI()

# 🔥 column mapping (expand as needed)
COLUMN_MAP = {
  "q0": "否と",
  "q1": "否と",
  "q2": "否と",
  "q3": "否と",
  "q4": "점수",
  "q5": "점수",
  "q6": "점수",
  "q7": "점수",
}

@app.post("/")
async def analyze(data: dict):
  audio_id = data.get("audio_id", "q0")

  col = COLUMN_MAP.get(audio_id, "점수")  # default fallback

  return {
    "rows": 1,
    "columns": [col],
    "mean": {col: 0},
    "std": {col: 0},
    "variance": {col: 0},
    "min": {col: 0},
    "max": {col: 0},
    "median": {col: 0},
    "mode": {col: 0},
    "range": {col: 0},
    "allowed_values": {},
    "value_range": {col: [0, 0]},
    "correlation": []
  }
