import os, json, secrets
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

ROOT=os.path.dirname(os.path.abspath(__file__))
app=FastAPI(title="Rover Mecanum Lab")
rooms={}
@app.get("/")
async def home():
    return FileResponse(os.path.join(ROOT,"index.html"))
@app.get("/config")
async def config(room: str = "classroom"):
    return JSONResponse({"mobile_url":f"{base_url()}/?role=mobile&room={room}"})
def base_url():
    # Render supplies this public hostname.
    host=os.environ.get("RENDER_EXTERNAL_HOSTNAME")
    if host: return "https://"+host
    return "http://localhost:8000"
@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    role=ws.query_params.get("role","desktop")
    room=ws.query_params.get("room","classroom")
    rooms.setdefault(room,set()).add(ws)
    try:
        while True:
            msg=await ws.receive_text()
            peers=list(rooms.get(room,set()))
            for peer in peers:
                if peer is not ws:
                    try: await peer.send_text(msg)
                    except Exception: rooms.get(room,set()).discard(peer)
    except WebSocketDisconnect:
        rooms.get(room,set()).discard(ws)
        if not rooms.get(room): rooms.pop(room,None)
app.mount("/assets",StaticFiles(directory=ROOT),name="assets")
