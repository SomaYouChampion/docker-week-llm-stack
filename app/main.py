from fastapi import FastAPI
import os,socket
import redis, httpx

qudrant_url = os.getenv("QDRANT_URL", "http://localhost:6333")
redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
app = FastAPI()

@app.get("/health")
def health():
    return {"Status":"live-edit","hostname":socket.gethostname()}

@app.get("/whoami")
def whoami():
    return{"User_ID":os.getuid(),"model":os.getenv("MODEL_NAME","NOT_SET")}

@app.get("/deps")
def deps():
    out = {}
    try:
        out["redis"] = redis.Redis.from_url(redis_url).ping()
    except Exception as e:
        out["redis"] = f"error: {e}"
    try:
        r = httpx.get(f"{qudrant_url}/collections",timeout=3)
        out["qdrant"] = r.json()["result"]
    except Exception as e:
            out["qdrant"] = f"error: {e}"
    return out
    