import http.server
import socketserver
import webbrowser
import threading

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Project Aegis-Bio | Quantum Bio-Digital Immune System</title>
<style>
  @keyframes pulseGlow {
    0% { box-shadow: 0 0 15px rgba(255, 0, 128, 0.5), inset 0 0 15px rgba(255, 0, 128, 0.2); }
    50% { box-shadow: 0 0 32px rgba(255, 0, 128, 0.9), inset 0 0 22px rgba(255, 0, 128, 0.4); }
    100% { box-shadow: 0 0 15px rgba(255, 0, 128, 0.5), inset 0 0 15px rgba(255, 0, 128, 0.2); }
  }
  body {
    background: radial-gradient(circle at top right, #1a0b2e, #090514 65%);
    color: #f8fafc;
    font-family: 'Segoe UI', system-ui, sans-serif;
    padding: 28px;
    margin: 0;
    min-height: 100vh;
  }
  .header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 22px;
    border-bottom: 1px solid rgba(0, 245, 212, 0.25);
    padding-bottom: 14px;
  }
  h1 {
    background: linear-gradient(90deg, #00f5d4, #00bbf9, #f15bb5, #fee440);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 6px 0;
    font-size: 26px;
    letter-spacing: 0.5px;
  }
  .sub { color: #cbd5e1; font-size: 13px; }
  .badge-top {
    background: linear-gradient(135deg, rgba(0, 245, 212, 0.15), rgba(155, 93, 229, 0.25));
    border: 1px solid #00f5d4;
    color: #00f5d4;
    padding: 8px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: bold;
    box-shadow: 0 0 12px rgba(0, 245, 212, 0.3);
  }
  .controls { margin-bottom: 22px; display: flex; gap: 14px; flex-wrap: wrap; }
  button {
    border: none;
    padding: 12px 20px;
    border-radius: 8px;
    cursor: pointer;
    font-weight: bold;
    font-size: 13px;
    letter-spacing: 0.4px;
    transition: transform 0.15s, box-shadow 0.2s;
    color: #fff;
  }
  button:hover { transform: translateY(-2px); }
  button.danger {
    background: linear-gradient(135deg, #ff0055, #ff5400);
    box-shadow: 0 4px 18px rgba(255, 0, 85, 0.45);
  }
  button.bio {
    background: linear-gradient(135deg, #9b5de5, #f15bb5);
    box-shadow: 0 4px 18px rgba(241, 91, 181, 0.45);
  }
  button.reset {
    background: linear-gradient(135deg, #00bbf9, #00f5d4);
    color: #090514;
    box-shadow: 0 4px 18px rgba(0, 245, 212, 0.4);
  }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; margin-bottom: 22px; }
  .card {
    background: rgba(20, 14, 42, 0.85);
    border: 2px solid #00bbf9;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 0 20px rgba(0, 187, 249, 0.2);
    transition: 0.3s;
  }
  .card.bio-card {
    border-color: #f15bb5;
    box-shadow: 0 0 20px rgba(241, 91, 181, 0.2);
  }
  .card.alert {
    border-color: #ff0055 !important;
    animation: pulseGlow 1s infinite;
  }
  .card-header { display: flex; justify-content: space-between; align-items: center; }
  .status {
    display: inline-block;
    padding: 5px 12px;
    border-radius: 20px;
    font-weight: bold;
    font-size: 11px;
    letter-spacing: 0.5px;
  }
  .ACTIVE { background: rgba(0, 245, 212, 0.18); color: #00f5d4; border: 1px solid #00f5d4; }
  .ISOLATED { background: rgba(255, 0, 85, 0.25); color: #ff4d88; border: 1px solid #ff0055; }
  canvas {
    width: 100%;
    height: 140px;
    background: #070410;
    border-radius: 10px;
    margin-top: 14px;
    border: 1px solid rgba(255, 255, 255, 0.08);
  }
  .metrics {
    display: flex;
    gap: 16px;
    margin-top: 12px;
    font-size: 12px;
    color: #94a3b8;
  }
  .metrics span strong { color: #fee440; }
  .log-title { color: #00f5d4; font-size: 13px; letter-spacing: 0.6px; margin-bottom: 8px; display: block; }
  #log {
    background: rgba(7, 4, 16, 0.92);
    border: 1px solid rgba(155, 93, 229, 0.5);
    border-radius: 12px;
    padding: 16px;
    height: 175px;
    overflow-y: auto;
    font-family: 'Consolas', monospace;
    font-size: 13px;
    line-height: 1.6;
    box-shadow: inset 0 0 20px rgba(0, 0, 0, 0.6);
  }
</style>
</head>
<body>
  <div class="header">
    <div>
      <h1>PROJECT AEGIS-BIO // QUANTUM BIO-DIGITAL IMMUNE SYSTEM</h1>
      <div class="sub">Post-Quantum Telemetry Verification (SHA3-256 / ML-KEM Ready) &bull; Real-Time Bulkhead Breach Containment</div>
    </div>
    <div class="badge-top">SYSTEM SHIELD: ONLINE</div>
  </div>

  <div class="controls">
    <button class="danger" onclick="injectAttack('net')">Simulate Cyber Intrusion (NET_NODE_01)</button>
    <button class="bio" onclick="injectAttack('bio')">Simulate Biosensor Shock (BIO_Q_SENSOR_01)</button>
    <button class="reset" onclick="clearLogs()">Clear Telemetry Log</button>
  </div>

  <div class="grid">
    <div class="card" id="netCard">
      <div class="card-header">
        <strong style="color:#00bbf9;">CHANNEL A: NET_NODE_01 (Clinic Network)</strong>
        <span class="status ACTIVE" id="netStatus">ACTIVE - VERIFIED</span>
      </div>
      <canvas id="netCanvas" width="520" height="140"></canvas>
      <div class="metrics">
        <span>Containment Speed: <strong>0.4 ms</strong></span>
        <span>Crypto Integrity: <strong>SHA3-256 / ML-KEM</strong></span>
      </div>
    </div>

    <div class="card bio-card" id="bioCard">
      <div class="card-header">
        <strong style="color:#f15bb5;">CHANNEL B: BIO_Q_SENSOR_01 (Quantum Biosensor)</strong>
        <span class="status ACTIVE" id="bioStatus">ACTIVE - VERIFIED</span>
      </div>
      <canvas id="bioCanvas" width="520" height="140"></canvas>
      <div class="metrics">
        <span>Sensor Type: <strong>NV-Diamond Telemetry</strong></span>
        <span>Equilibrium State: <strong id="bioEq">LOCKED</strong></span>
      </div>
    </div>
  </div>

  <strong class="log-title">LIVE CONTAINMENT &amp; RECOVERY STREAM:</strong>
  <div id="log"></div>

<script>
  let netHistory = Array(55).fill(70), bioHistory = Array(55).fill(70);
  let netState = "ACTIVE", bioState = "ACTIVE";
  const logBox = document.getElementById("log");

  function addLog(msg, color="#e2e8f0") {
    const time = new Date().toLocaleTimeString();
    logBox.innerHTML = `<div style="color:${color}">[${time}] ${msg}</div>` + logBox.innerHTML;
  }

  function clearLogs() {
    logBox.innerHTML = "";
    addLog("Telemetry log cleared. Active dual-channel monitoring running.", "#00f5d4");
  }

  function injectAttack(type) {
    if (type === 'net' && netState === 'ACTIVE') {
      netState = "ISOLATED";
      netHistory.push(12);
      document.getElementById("netCard").className = "card alert";
      document.getElementById("netStatus").className = "status ISOLATED";
      document.getElementById("netStatus").innerText = "ISOLATED -> BACKUP REROUTED";
      addLog("[ALERT] Post-Quantum Signature Mismatch on NET_NODE_01! Bulkhead Seal engaged in 0.4ms.", "#ff4d88");
      setTimeout(() => {
        netState = "ACTIVE";
        document.getElementById("netCard").className = "card";
        document.getElementById("netStatus").className = "status ACTIVE";
        document.getElementById("netStatus").innerText = "ACTIVE - EQUILIBRIUM RESTORED";
        addLog("[RESTORED] NET_NODE_01 verified clean and returned to active service.", "#00f5d4");
      }, 4500);
    }
    if (type === 'bio' && bioState === 'ACTIVE') {
      bioState = "ISOLATED";
      bioHistory.push(12);
      document.getElementById("bioCard").className = "card bio-card alert";
      document.getElementById("bioStatus").className = "status ISOLATED";
      document.getElementById("bioStatus").innerText = "ISOLATED -> REDUNDANT SENSOR ACTIVE";
      document.getElementById("bioEq").innerText = "RECALIBRATING";
      addLog("[ALERT] Sudden Physiological Shock Spike (+46.0) on BIO_Q_SENSOR_01! Channel isolated.", "#fee440");
      setTimeout(() => {
        bioState = "ACTIVE";
        document.getElementById("bioCard").className = "card bio-card";
        document.getElementById("bioStatus").className = "status ACTIVE";
        document.getElementById("bioStatus").innerText = "ACTIVE - EQUILIBRIUM RESTORED";
        document.getElementById("bioEq").innerText = "LOCKED";
        addLog("[RESTORED] BIO_Q_SENSOR_01 baseline equilibrium verified.", "#00f5d4");
      }, 4500);
    }
  }

  function drawGrid(ctx, w, h) {
    ctx.strokeStyle = "rgba(255, 255, 255, 0.05)";
    ctx.lineWidth = 1;
    for (let x = 0; x < w; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    for (let y = 0; y < h; y += 35) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
  }

  function drawWave(canvasId, data, color) {
    const canvas = document.getElementById(canvasId);
    const ctx = canvas.getContext("2d");
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    drawGrid(ctx, canvas.width, canvas.height);

    ctx.save();
    ctx.strokeStyle = color;
    ctx.shadowColor = color;
    ctx.shadowBlur = 12;
    ctx.lineWidth = 3;
    ctx.beginPath();
    data.forEach((val, i) => {
      const x = i * (canvas.width / (data.length - 1));
      if (i === 0) ctx.moveTo(x, val); else ctx.lineTo(x, val);
    });
    ctx.stroke();
    ctx.restore();
  }

  setInterval(() => {
    netHistory.shift();
    netHistory.push(netState === "ACTIVE" ? 70 + (Math.random() * 18 - 9) : 70);
    bioHistory.shift();
    bioHistory.push(bioState === "ACTIVE" ? 70 + Math.sin(Date.now()/180)*24 + (Math.random()*8-4) : 70);
    drawWave("netCanvas", netHistory, netState === "ACTIVE" ? "#00f5d4" : "#fee440");
    drawWave("bioCanvas", bioHistory, bioState === "ACTIVE" ? "#f15bb5" : "#fee440");
  }, 130);

  addLog("System initialized. Dual-channel post-quantum monitoring active.", "#00f5d4");
</script>
</body>
</html>
"""

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(HTML_PAGE.encode())

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", 0), Handler) as httpd:
    port = httpd.server_address[1]
    url = f"http://localhost:{port}"
    print(f"\n>>> CLICK OR OPEN THIS LINK IN YOUR BROWSER: {url} <<<\n")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
httpd.serve_forever()

