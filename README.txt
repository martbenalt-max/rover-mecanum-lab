ROVER MECANUM LAB — START HERE
===============================

This project contains a browser-based 3D rover simulator and a small LAN server
for QR-based phone control.

REQUIREMENTS
- Windows 10/11, macOS or Linux
- Python 3.10+
- PC and phone connected to the SAME Wi-Fi
- Internet connection in browser for Three.js CDN and QR image generation

START (Windows)
1. Extract the ZIP to a folder.
2. Open that folder in Explorer.
3. In the folder address bar type cmd and press Enter.
4. Run:
   py -m pip install websockets
   py server.py
5. Open http://localhost:8765 on the PC.
6. Scan the QR shown in the simulator using the phone camera.
7. Allow Python through Windows Firewall if prompted (private network only).

The QR uses the PC's local Wi-Fi IP. Phone access only works while same LAN.
This is a simulation. The phone joystick commands are relayed through the
WebSocket server (port 8766); do not expose ports publicly.

Controls:
- W/S: forward/reverse
- A/D: lateral strafe
- Left/Right arrows: yaw rotation
- Touch joystick: translation
- Manual/autopilot selector; mission selector; stop button.

Notes:
- Uses Three.js for real-time 3D graphics. Wheel and roller animation are a
  visual kinematic model; this is not a validated physical dynamics solver.
- QR image is rendered by an external QR endpoint; don't use it for secrets.
