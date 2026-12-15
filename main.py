from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from ytmusicapi import YTMusic

app = FastAPI()
yt = YTMusic()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "ok"}

@app.get("/search")
def search(
    q: str = Query(..., description="Search query"),
    filter: str = Query("songs"),
    limit: int = Query(20),
):
    return {"results": yt.search(q, filter=filter, limit=limit)}
