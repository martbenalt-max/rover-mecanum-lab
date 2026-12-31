#!/usr/bin/env python3
"""Local Rover Mecanum Lab server: HTTP app + WebSocket relay for same-Wi-Fi phone."""
import asyncio, json, os, socket
from http.server import SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from websockets.asyncio.server import serve
from threading import Thread
from socketserver import TCPServer

ROOT=os.path.dirname(os.path.abspath(__file__))
PORT=8765
clients=set()
desktop=None
def lan_ip():
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    try:s.connect(("8.8.8.8",80));ip=s.getsockname()[0]
    except Exception:ip="127.0.0.1"
    finally:s.close()
    return ip
IP=lan_ip()
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw):super().__init__(*a,directory=ROOT,**kw)
    def do_GET(self):
        p=urlparse(self.path)
        if p.path=="/config":
            data=json.dumps({"mobile_url":f"http://{IP}:{PORT}/?role=mobile"}).encode()
            self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data);return
        if p.path=="/" and parse_qs(p.query).get("role")==["mobile"]:
            self.path="/index.html"
        super().do_GET()
def http_thread():
    class Reuse(TCPServer):allow_reuse_address=True
    with Reuse(("0.0.0.0",PORT),Handler) as http:http.serve_forever()
async def ws_handler(websocket):
    global desktop
    role=parse_qs(urlparse(websocket.request.path).query).get("role",["desktop"])[0]
    clients.add(websocket)
    if role=="desktop":desktop=websocket
    print(f"[WS] {role} connected")
    try:
        async for message in websocket:
            try:data=json.loads(message)
            except:continue
            if data.get("type") in ("control","stop","mode","mission"):
                for peer in list(clients):
                    if peer is not websocket:
                        try:await peer.send(json.dumps(data))
                        except:pass
    finally:
        clients.discard(websocket)
        if desktop is websocket:desktop=None
        print(f"[WS] {role} disconnected")
async def main():
    Thread(target=http_thread,daemon=True).start()
    async with serve(ws_handler,"0.0.0.0",8766):
        print("\nROVER MECANUM LAB")
        print(f"PC browser: http://localhost:{PORT}")
        print(f"PHONE QR URL: http://{IP}:{PORT}/?role=mobile")
        print("Phone and PC must share Wi-Fi. Allow Python through Windows Firewall.")
        print("WebSocket relay: port 8766. Ctrl+C to stop.\n")
        await asyncio.Future()
if __name__=="__main__":
    try:asyncio.run(main())
    except KeyboardInterrupt:print("Server stopped.")
