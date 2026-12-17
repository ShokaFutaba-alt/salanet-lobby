import time
import uuid
from threading import Lock
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(title="SalaNet Lobby Server", version="0.2.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

rooms = {}
lock = Lock()
TTL = 86400
WEB_FILE = Path(__file__).with_name("index.html")


class NewRoom(BaseModel):
    player: str = Field(min_length=1, max_length=24)
    room: str = Field(min_length=1, max_length=32)


class Player(BaseModel):
    player: str = Field(min_length=1, max_length=24)


def cleanup():
    now = time.time()
    for rid in list(rooms):
        if now - rooms[rid]["updated"] > TTL:
            rooms.pop(rid, None)


@app.get("/")
def home():
    if not WEB_FILE.exists():
        raise HTTPException(500, "Ficheiro index.html não encontrado.")
    return FileResponse(WEB_FILE)


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/rooms")
def list_rooms():
    with lock:
        cleanup()
        return {
            "rooms": [
                {
                    "id": k,
                    "room": v["room"],
                    "host": v["host"],
                    "players": len(v["players"]),
                    "capacity": 2,
                }
                for k, v in rooms.items()
            ]
        }


@app.post("/rooms")
def create(data: NewRoom):
    player, room = data.player.strip(), data.room.strip()
    if not player or not room:
        raise HTTPException(400, "Preenche os campos.")
    with lock:
        cleanup()
        rid = uuid.uuid4().hex[:6].upper()
        rooms[rid] = {
            "room": room,
            "host": player,
            "players": [player],
            "updated": time.time(),
        }
    return {"id": rid, "room": room, "host": player}


@app.post("/rooms/{rid}/join")
def join(rid: str, data: Player):
    with lock:
        cleanup()
        r = rooms.get(rid.upper())
        if not r:
            raise HTTPException(404, "Sala não encontrada ou expirada.")
        p = data.player.strip()
        if not p:
            raise HTTPException(400, "Nome obrigatório.")
        if p not in r["players"] and len(r["players"]) >= 2:
            raise HTTPException(409, "Sala cheia.")
        if p not in r["players"]:
            r["players"].append(p)
        r["updated"] = time.time()
        return {
            "joined": True,
            "id": rid.upper(),
            "room": r["room"],
            "players": r["players"],
        }


@app.post("/rooms/{rid}/heartbeat")
def heartbeat(rid: str):
    with lock:
        cleanup()
        if rid.upper() not in rooms:
            raise HTTPException(404, "Sala expirada.")
        rooms[rid.upper()]["updated"] = time.time()
    return {"ok": True}


@app.delete("/rooms/{rid}")
def delete(rid: str):
    with lock:
        return {"deleted": rooms.pop(rid.upper(), None) is not None}
