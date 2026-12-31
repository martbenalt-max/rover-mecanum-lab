ROVER MECANUM LAB — ONLINE DEPLOY
=================================

This package is prepared for Render hosting so students can connect from
different Wi-Fi networks or mobile data. GitHub Pages alone cannot run the
WebSocket backend; this app serves the page and WebSocket relay together.

FILES
- index.html: simulator UI and Three.js rover
- app.py: FastAPI HTTP + WebSocket relay
- requirements.txt: runtime dependencies
- render.yaml: deployment configuration

DEPLOY WITH RENDER
1. Upload/replace these four files in your GitHub repository (root).
   Keep index.html, app.py, requirements.txt, render.yaml in repository root.
2. Open https://render.com and create/sign in to an account.
3. Choose New -> Web Service, connect the GitHub repository.
4. Render should detect render.yaml. If asked, use:
   Build: pip install -r requirements.txt
   Start: uvicorn app:app --host 0.0.0.0 --port $PORT
5. Deploy. Wait until service status is Live.
6. Open the public Render URL from your PC. QR is generated in the app.
7. Scan the QR using a phone on any network. Desktop and mobile paired via
   per-page room token; separate desktop tabs generate separate room tokens.

NOTE
- Render free service may sleep when idle and cold-start on first visit.
- The QR image comes from a QR image endpoint, so browser internet access needed.
- Three.js is loaded from CDN; internet access needed for the 3D rendering.
- Avoid entering student names or sensitive personal data.
- This is a visual simulation, not validated real robot physics.

LOCAL TEST (optional)
py -m pip install -r requirements.txt
py -m uvicorn app:app --host 127.0.0.1 --port 8000
Open http://localhost:8000
