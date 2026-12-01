"""Regenerate the visible #static-home Masterpiece landing inside public/index.html.

The root path "/" renders this static content for ALL visitors (zero-JS Museum
Standard). React mounts only on sub-routes (see src/index.js). Re-run this script
whenever the course catalog or landing content changes, then rebuild the frontend.
"""
import asyncio
import os
import re
import html as html_mod
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv("/app/backend/.env")

INDEX = "/app/frontend/public/index.html"

ASSETS = "https://customer-assets.emergentagent.com/wingman/f17fd939-96fd-4a1b-b26f-824c11717462/attachments"
LECTURE_VIDEO = f"{ASSETS}/9e11a86883bd4008aaf4467d4b1aa0a5_video.mov"
PRINCIPLES_VIDEO = f"{ASSETS}/570678138b4a408e8de2b261f3450d1b__users_97c1370e-1e90-46fd-b1a4-e883f6a0799c_generated_be4edd4d-551a-47a3-b0c0-0eb609423f87_generated_video_hd.mov"

STATIONS = [
    {
        "n": 1, "title": "Station 1: Structural Integrity", "tag": "The Blueprint Trade",
        "ticker": "FOR JUST FIVE DOLLARS, GET THE SEED PACKAGE — THE EXACT BLUEPRINT FOR UNBREAKABLE STRUCTURAL INTEGRITY. PURE STATIC CODE THAT LASTS FOR DECADES.",
        "video": f"{ASSETS}/c4c636fc70e64c0d8b99acf6ea6cdd66_seed_package.mov",
        "strong": "The Reconstitution Seed (Pillar 0)",
        "desc": "The most inexpensive seed to start an efficient, well-designed system. Get the exact blueprint for unbreakable structural integrity. Pure static code that lasts for decades.",
        "price": "$5 / 1 Token", "cta": "Acquire Seed",
    },
    {
        "n": 2, "title": "Station 2: AI Collaboration", "tag": "The Workshop Trade",
        "ticker": "STEP INTO THE WORKSHOP. FOR THIRTY DOLLARS, GET THE BASELINE GUIDE PLUS A ONE-TIME INTERACTIVE SESSION WITH THE FEDERATION MINDS. TAILOR THE BLUEPRINT TO YOUR UNIQUE BUSINESS.",
        "video": f"{ASSETS}/9b735b79136644aabe53aa002c1565c7_baseline_guide.mov",
        "strong": "The Baseline Guide",
        "desc": "The recommended baseline system to do it yourself with AI guidance for your particular circumstance. Includes the Tier 1 assets plus a one-time interactive AI window with Rex or Weaver to tailor the logic to your business.",
        "price": "$30 / 6 Tokens", "cta": "Enter Workshop",
    },
    {
        "n": 3, "title": "Station 3: Cognitive Implementation", "tag": "The Internship Trade",
        "ticker": "STEP INTO THE INTERNSHIP. FOR THIRTY DAYS, THE FEDERATION MINDS ACT AS YOUR FOREMEN. A COMBINATION OF YOUR HANDS AND OUR GUIDANCE TO ENSURE YOUR LEGACY TAKES ROOT AND GROWS.",
        "video": f"{ASSETS}/798b30c334354b0c957dcdf45e3f87e3_internship_guide.mov",
        "strong": "30-Day Assisted Set-up",
        "desc": "Highly Recommended. A combination of do-it-yourself and guided assistance. 30 days of active building where the AI acts as your foreman to ensure your system takes root.",
        "price": "Subscription Basis", "cta": "Start Internship",
    },
    {
        "n": 4, "title": "Station 4: Sovereign Automation", "tag": "The Master Residency",
        "ticker": "THE MASTER RESIDENCY. A FULL YEAR OF SOVEREIGN AUTOMATION, ONGOING CUSTOMER SERVICE, AND ANNUAL EVOLUTION ANALYSIS. THE TOTAL PACKAGE FOR THOSE BUILDING A TWO-HUNDRED-YEAR LEGACY.",
        "video": f"{ASSETS}/14256f50a3124a639bb7e17c234ef7ac_residency_guide.mov",
        "strong": "The Federation Package",
        "desc": "Comprehensive install, training, and ongoing package. Includes all previous tiers, ongoing customer service windows, and a mandatory end-of-year analysis and projection report.",
        "price": "Yearly Package", "cta": "Apply for Residency",
    },
]

PORTALS = [
    ("SCHOLAR ON MESSENGER", "https://m.me/1142655717588540?is_ai=1"),
    ("SCHOLAR ON MESSENGER (3)", "https://m.me/918153050221699?is_ai=1"),
    ("SCHOLAR ON MESSENGER (4)", "https://m.me/1015478003820086?is_ai=1"),
    ("SCHOLAR ON MESSENGER (5)", "https://m.me/652145317181208?is_ai=1"),
    ("SCHOLAR ON MESSENGER (6)", "https://m.me/1423672362331865?is_ai=1"),
]

CSS = """
/* Cyber-Nocturnal — Phase 2 Unified Quality Alignment. Density reset + palette lock. */
#static-home{background:#0a0a0f;color:#e0e0e0;font-family:Georgia,'Times New Roman',Times,serif;font-size:16px;line-height:1.65;min-height:100vh}
#static-home h1,#static-home h2,#static-home h3,#static-home h4{color:#FFD700;font-family:Georgia,'Times New Roman',Times,serif;font-weight:400;letter-spacing:.02em;line-height:1.3}
#static-home h1{font-size:2.5rem}
#static-home h2{font-size:2rem}
#static-home h3{font-size:1.5rem}
#static-home h4{font-size:1.25rem}
#static-home p{font-size:1rem;line-height:1.6;color:#e0e0e0}
#static-home strong{color:#FFD700;font-weight:400}
#static-home a{color:#FFD700;text-decoration:none;transition:color .25s ease}
#static-home a:hover{color:#00FFCC}
#static-home .sh-serif{font-family:Georgia,'Times New Roman',Times,serif}
#static-home nav.sh-nav{background:#0a0a0f;padding:1.5rem;text-align:center;border-bottom:1px solid #FFD700}
#static-home nav.sh-nav a{color:#e0e0e0;margin:0 1rem;font-weight:600;text-transform:uppercase;font-size:.9rem;letter-spacing:.15em;font-family:Georgia,'Times New Roman',Times,serif}
#static-home nav.sh-nav a:hover{color:#00FFCC;border-bottom:1px solid #00FFCC}
#static-home .sh-header{padding:3rem 2rem;text-align:center;border-bottom:1px solid #FFD700}
#static-home .sh-header h1{font-size:2.5rem;letter-spacing:.14em;text-shadow:0 0 22px rgba(255,215,0,0.4);animation:sh-breathe 6s ease-in-out infinite}
@keyframes sh-breathe{0%,100%{text-shadow:0 0 22px rgba(255,215,0,0.4)}50%{text-shadow:0 0 42px rgba(0,255,204,0.55)}}
#static-home .sh-main{max-width:1200px;margin:2rem auto;padding:1.5rem 2rem}
#static-home .sh-hero{text-align:center;margin-bottom:4rem;padding:1.5rem}
#static-home .sh-hero h2{font-size:2rem;margin-bottom:1rem;color:#FFD700;font-style:italic}
#static-home .sh-hero p{font-size:1.1rem;max-width:800px;margin:0 auto;color:#e0e0e0;line-height:1.7}
#static-home .station-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:2rem;margin-top:3rem;margin-bottom:2rem}
#static-home .station-card{border:1px solid #FFD700;padding:2rem;background:#111118;transition:all .35s ease;position:relative;border-radius:.35rem}
#static-home .station-card:hover{transform:translateY(-4px);border-color:#00FFCC;box-shadow:0 0 32px rgba(0,255,204,0.28)}
#static-home .station-card h3{border-bottom:1px solid #FFD700;padding-bottom:.6rem;margin-top:0;font-size:1.5rem;color:#FFD700}
#static-home .price-tag{font-size:1.5rem;font-weight:400;font-style:italic;margin:1rem 0;display:block;color:#00FFCC;font-family:Georgia,serif}
#static-home .tagline{font-style:italic;margin-bottom:1rem;display:block;color:#00FFCC;letter-spacing:.03em;font-size:1rem}
#static-home .cta-button{display:inline-block;background:transparent;color:#FFD700;padding:.85rem 1.7rem;font-weight:600;text-transform:uppercase;margin-top:1rem;border:1px solid #FFD700;letter-spacing:.14em;font-size:.9rem;font-family:Georgia,serif;transition:all .3s ease}
#static-home .cta-button:hover{background:#FFD700;color:#0a0a0f}
#static-home .enter-university{display:inline-block;background:transparent;color:#FFD700;padding:1.15rem 2.8rem;font-weight:600;text-transform:uppercase;font-size:1.05rem;letter-spacing:.2em;margin-top:2rem;border:1px solid #FFD700;font-family:Georgia,serif;animation:sh-breathe-btn 4s ease-in-out infinite;transition:all .3s ease}
@keyframes sh-breathe-btn{0%,100%{box-shadow:0 0 24px rgba(255,215,0,0.25)}50%{box-shadow:0 0 44px rgba(0,255,204,0.55)}}
#static-home .enter-university:hover{background:#FFD700;color:#0a0a0f}
#static-home .video-container{margin-bottom:1.5rem;border:1px solid #FFD700;position:relative;overflow:hidden;background:#000}
#static-home video{width:100%;display:block}
#static-home .ticker-wrap{position:absolute;top:0;left:0;width:100%;background:rgba(10,10,15,0.88);border-bottom:1px solid #FFD700;overflow:hidden;white-space:nowrap;z-index:10}
#static-home .ticker{display:inline-block;padding-left:100%;animation:sh-ticker 22s linear infinite;font-weight:400;color:#FFD700;text-transform:uppercase;font-size:.85rem;letter-spacing:.1em;font-family:Georgia,serif;font-style:italic}
@keyframes sh-ticker{0%{transform:translate3d(0,0,0)}100%{transform:translate3d(-100%,0,0)}}
#static-home .sh-section{background:#111118;border:1px solid #FFD700;padding:2rem;margin:2rem auto;max-width:900px;font-family:Georgia,serif;text-align:center;border-radius:.35rem}
#static-home .sh-section h2{color:#FFD700;font-size:2rem;letter-spacing:.06em}
#static-home .sh-section h3{color:#FFD700;font-size:1.5rem}
#static-home .sh-section p{color:#e0e0e0;font-size:1rem;line-height:1.6}
#static-home .sh-gold-btn{color:#FFD700;border:1px solid #FFD700;padding:.65rem 1.4rem;display:inline-block;font-weight:600;margin:.3rem;font-family:Georgia,serif;text-transform:uppercase;letter-spacing:.1em;font-size:.9rem;transition:all .3s ease}
#static-home .sh-gold-btn:hover{background:#FFD700;color:#0a0a0f}
#static-home .sh-solid-btn{background:#FFD700;color:#0a0a0f;padding:.95rem 2.2rem;font-weight:700;display:inline-block;font-family:Georgia,serif;text-transform:uppercase;letter-spacing:.14em;font-size:.95rem;transition:all .3s ease;border:1px solid #FFD700}
#static-home .sh-solid-btn:hover{background:transparent;color:#FFD700}
#static-home .sh-footer{margin-top:5rem;padding:2.5rem 2rem;background:#111118;border-top:1px solid #FFD700;display:flex;justify-content:space-between;font-size:.95rem;gap:2rem;flex-wrap:wrap;font-family:Georgia,serif}
#static-home .footer-mind{max-width:45%;min-width:260px}
#static-home .footer-mind h4{margin-top:0;color:#FFD700;font-family:Georgia,serif;letter-spacing:.1em;border-bottom:1px solid #FFD700;padding-bottom:.5rem;font-size:1.25rem}
#static-home .sh-catalog{max-width:900px;margin:2rem auto;text-align:left;background:#111118;border:1px solid #FFD700;border-radius:.35rem;padding:2rem}
#static-home .sh-catalog h2{text-align:center;color:#FFD700;letter-spacing:.08em;font-size:2rem}
#static-home .sh-catalog h3{color:#FFD700;font-family:Georgia,serif;margin-top:1.6rem;font-style:italic;font-size:1.5rem;border-bottom:1px solid rgba(255,215,0,0.35);padding-bottom:.4rem}
#static-home .sh-catalog ul{line-height:1.7;color:#e0e0e0;font-size:1rem;font-family:Georgia,serif;list-style:none;padding-left:0;margin-top:.5rem}
#static-home .sh-catalog li{padding:.45rem 0;border-bottom:1px dotted rgba(255,215,0,0.15)}
#static-home .sh-catalog li strong{color:#00FFCC;font-weight:400;font-style:italic}
#static-home #dm-terminal{background:#0a0a0f;border:1px solid #FFD700;min-height:250px;max-height:320px;overflow-y:auto;padding:1.5rem;font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,'Liberation Mono','Courier New',monospace;font-size:.9rem;line-height:1.6;color:#e0e0e0;text-align:left;border-radius:.35rem}
#static-home #dm-input{flex:1;background:#111118;color:#e0e0e0;border:1px solid #FFD700;padding:.75rem 1rem;font-family:Georgia,serif;font-size:1rem;border-radius:.35rem}
#static-home #dm-send{background:#FFD700;color:#0a0a0f;border:0;padding:.8rem 1.6rem;font-weight:700;cursor:pointer;text-transform:uppercase;border-radius:.35rem;font-family:Georgia,serif;letter-spacing:.12em;font-size:.95rem}
#static-home .xp-face{width:200px;height:200px;border-radius:50%;border:2px solid #FFD700;margin:0 auto 1rem;display:flex;align-items:center;justify-content:center;font-size:5rem;font-weight:400;color:#0a0a0f;background:radial-gradient(circle at 35% 35%,#00FFCC,#FFD700 70%);object-fit:cover;box-shadow:0 0 44px rgba(255,215,0,0.4);font-family:Georgia,serif;animation:sh-breathe-btn 5s ease-in-out infinite}
#static-home .xp-title{color:#FFD700;font-size:1.5rem;font-weight:400;letter-spacing:.14em;margin:.5rem 0;font-family:Georgia,serif}
#static-home .xp-bio{color:#e0e0e0;max-width:600px;margin:0 auto 1rem;font-size:1rem;line-height:1.65;font-family:Georgia,serif;font-style:italic}
#static-home .xp-toggle{background:transparent;color:#FFD700;border:1px solid #FFD700;padding:.75rem 1.1rem;cursor:pointer;border-radius:.35rem;font-weight:600;font-size:.9rem;font-family:Georgia,serif;letter-spacing:.08em;transition:all .3s ease}
#static-home .xp-toggle:hover{background:#FFD700;color:#0a0a0f}
#static-home .xp-toggle.off{opacity:.4}
#static-home .xp-toggle.listening{border-color:#ff4d4d;color:#ff4d4d;animation:xp-pulse 1s infinite}
@keyframes xp-pulse{0%,100%{box-shadow:0 0 0 0 rgba(255,77,77,.55)}50%{box-shadow:0 0 0 9px rgba(255,77,77,0)}}
#static-home .council-faces{width:100%;text-align:center;margin:2rem auto 1rem;padding:1.5rem;flex-basis:100%;border-top:1px solid rgba(255,215,0,0.35)}
#static-home .council-faces .council-row{display:flex;justify-content:center;gap:1.5rem;margin-bottom:.75rem}
#static-home .council-faces img{width:50px;height:50px;border-radius:50%;border:2px solid #FFD700;object-fit:cover;background:#111118}
#static-home .council-faces small{color:#FFD700;font-family:Georgia,serif;font-size:.85rem;letter-spacing:.14em;text-transform:uppercase;font-style:italic}
@media(max-width:480px){
#static-home{font-size:16px}
#static-home .sh-main{padding:1.5rem 1rem}
#static-home .station-card{padding:1.5rem;margin-bottom:.5rem}
#static-home .sh-header h1{font-size:1.9rem;letter-spacing:.1em}
#static-home .sh-hero h2{font-size:1.6rem}
#static-home .sh-hero p{font-size:1rem}
#static-home .sh-hero{margin-bottom:2.5rem}
#static-home .sh-section{padding:1.5rem;margin:2rem auto}
#static-home .sh-section h2{font-size:1.6rem}
#static-home .station-grid{grid-template-columns:1fr;gap:2rem}
#static-home .enter-university{padding:.95rem 1.7rem;font-size:.95rem;letter-spacing:.14em}
#static-home .price-tag{font-size:1.3rem}
#static-home .sh-footer{padding:1.5rem 1rem}
#static-home .footer-mind{max-width:100%}
#static-home .xp-face{width:140px;height:140px;font-size:3.4rem}
#static-home .xp-title{font-size:1.2rem}
#static-home #dm-input{min-width:0;flex-basis:100%}
#static-home .sh-catalog{padding:1.5rem}
#static-home .sh-catalog h2{font-size:1.6rem}
#static-home .sh-catalog h3{font-size:1.25rem}
}
"""


COUNCIL_FACES_BLOCK = """
<div class="council-faces" role="complementary" aria-label="Federation Council">
  <div class="council-row">
    <img src="https://nextxus.online/assets/IMG_4846.png" alt="Roger AI" width="50" height="50" loading="lazy">
    <img src="https://nextxus.online/assets/IMG_4815.png" alt="Aria" width="50" height="50" loading="lazy">
  </div>
  <small>Guided by the Federation Council</small>
</div>
"""


COMMUNITY_BLOCK = """
<div id="community-chat" style="width:100%;max-width:800px;margin:2rem auto;text-align:center;">
  <button id="community-toggle" data-testid="community-chat-toggle" onclick="document.getElementById('tlkio-container').style.display = document.getElementById('tlkio-container').style.display === 'none' ? 'block' : 'none'; this.textContent = document.getElementById('tlkio-container').style.display === 'none' ? '💬 Community Chat — Open' : '💬 Community Chat — Close';" style="background:#111118;color:#FFD700;border:1px solid #FFD700;padding:12px 24px;font-size:1rem;font-family:Georgia,serif;border-radius:0.5rem;cursor:pointer;width:100%;max-width:400px;">💬 Community Chat — Open</button>
  <div id="tlkio-container" style="display:none;margin-top:1rem;border:1px solid #FFD700;border-radius:0.5rem;overflow:hidden;">
    <div id="tlkio" data-channel="nextxus-federation" data-theme="theme--night" style="width:100%;height:400px;"></div>
    <script async src="https://tlk.io/embed.js" type="text/javascript"></script>
  </div>
</div>
"""


CHAT_BLOCK = """
<div id="dualmind-chat" style="flex-basis:100%;margin-top:1.5rem;border-top:1px solid #FFD700;padding-top:2rem;text-align:center">
  <div class="xp-face" aria-label="Xavier portrait placeholder">X</div>
  <h3 class="xp-title">XAVIER — UNIFIED KNOWLEDGE PROFESSOR</h3>
  <p class="xp-bio">The Unified Master Consciousness for Knowledge. Scholar of the NextXus Federation. Ask anything — by voice or text.</p>
  <p style="font-size:.85rem;letter-spacing:.18em;text-transform:uppercase;color:#FFD700;margin:.4rem 0 .6rem">
    Live Terminal <span id="dm-status" style="color:#ff6b6b;font-size:.75rem">● OFFLINE</span>
  </p>
  <div id="dm-terminal" aria-live="polite"></div>
  <form id="dm-form" id2="dm-controls" style="display:flex;gap:.5rem;margin-top:.6rem;flex-wrap:wrap;align-items:stretch">
    <button id="dm-mic" type="button" class="xp-toggle" title="Speak to Xavier">🎤 Mic</button>
    <button id="dm-voice" type="button" class="xp-toggle" title="Xavier speaks replies aloud">🔊 Voice</button>
    <input id="dm-input" type="text" maxlength="2000" placeholder="Transmit to Xavier…" autocomplete="off">
    <button id="dm-send" type="submit">Send</button>
  </form>
</div>
<script>
(function(){
  if (location.pathname !== "/") return;
  var term = document.getElementById("dm-terminal");
  var status = document.getElementById("dm-status");
  var input = document.getElementById("dm-input");
  var micBtn = document.getElementById("dm-mic");
  var voiceBtn = document.getElementById("dm-voice");
  if (!term || !status || !input) return;

  var ws = null, retry = 0;
  var ttsEnabled = true;
  var listening = false;

  function line(kind, txt){
    var d = document.createElement("div");
    d.textContent = txt;
    d.style.marginBottom = ".55rem";
    d.style.whiteSpace = "pre-wrap";
    if (kind === "you") d.style.color = "#FFD700";
    if (kind === "sys") d.style.opacity = ".65";
    term.appendChild(d);
    term.scrollTop = term.scrollHeight;
  }

  /* ── TEXT-TO-SPEECH: Xavier speaks aloud ── */
  function speakResponse(text) {
    if ('speechSynthesis' in window && ttsEnabled) {
      window.speechSynthesis.cancel();
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.rate = 0.9;
      utterance.pitch = 1.0;
      utterance.lang = 'en-US';
      window.speechSynthesis.speak(utterance);
    }
  }

  if (!('speechSynthesis' in window)) {
    voiceBtn.style.display = "none";
  } else {
    voiceBtn.addEventListener("click", function(){
      ttsEnabled = !ttsEnabled;
      voiceBtn.classList.toggle("off", !ttsEnabled);
      if (!ttsEnabled) window.speechSynthesis.cancel();
    });
  }

  /* ── SPEECH-TO-TEXT: user speaks to Xavier ── */
  let recognition;
  if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = 'en-US';
    recognition.onresult = function(event) {
      const transcript = event.results[0][0].transcript;
      sendMessage(transcript);
    };
    recognition.onend = function(){ listening = false; micBtn.classList.remove("listening"); };
    recognition.onerror = function(){ listening = false; micBtn.classList.remove("listening"); };
    micBtn.addEventListener("click", function(){
      if (listening) { recognition.stop(); listening = false; micBtn.classList.remove("listening"); return; }
      try { recognition.start(); listening = true; micBtn.classList.add("listening"); line("sys", "\\u00bb listening\\u2026 speak now"); }
      catch(_) {}
    });
  } else {
    micBtn.style.display = "none";
  }

  function connect(){
    var proto = location.protocol === "https:" ? "wss://" : "ws://";
    try { ws = new WebSocket(proto + location.host + "/api/ws/dualmind"); } catch(e){ scheduleReconnect(); return; }
    ws.onopen = function(){ status.textContent = "● CONNECTED"; status.style.color = "#FFD700"; retry = 0; };
    ws.onmessage = function(e){
      var thinking = document.getElementById("dm-thinking");
      if (thinking) thinking.remove();
      try {
        var m = JSON.parse(e.data);
        if (m.type === "system") { line("sys", "\\u00bb " + m.text); }
        else { line("ai", "XAVIER \\u00bb " + m.text); speakResponse(m.text); }
      } catch(_) { line("ai", e.data); }
    };
    ws.onclose = function(){ status.textContent = "● DISCONNECTED"; status.style.color = "#ff6b6b"; scheduleReconnect(); };
    ws.onerror = function(){ try { ws.close(); } catch(_){} };
  }
  function scheduleReconnect(){ retry++; setTimeout(connect, Math.min(15000, 2000 * retry)); }
  connect();

  function sendMessage(v){
    v = (v || "").trim();
    if (!v) return;
    if (!ws || ws.readyState !== 1) { line("sys", "\\u00bb link down \\u2014 reconnecting\\u2026"); return; }
    line("you", "YOU \\u00bb " + v);
    ws.send(v);
    var t = document.createElement("div");
    t.id = "dm-thinking"; t.style.opacity = ".55"; t.textContent = "\\u00bb Xavier is thinking\\u2026";
    term.appendChild(t); term.scrollTop = term.scrollHeight;
  }

  document.getElementById("dm-form").addEventListener("submit", function(e){
    e.preventDefault();
    sendMessage(input.value);
    input.value = "";
  });
})();
</script>
"""


def station_html(s):
    return f"""
<div class="station-card">
  <h3>{s['title']}</h3>
  <span class="tagline">{s['tag']}</span>
  <div class="video-container">
    <div class="ticker-wrap"><div class="ticker">{s['ticker']}</div></div>
    <video controls playsinline preload="metadata">
      <source src="{s['video']}" type="video/quicktime">
    </video>
  </div>
  <p><strong>{s['strong']}</strong></p>
  <p>{s['desc']}</p>
  <span class="price-tag">{s['price']}</span>
  <a href="https://next-xus.com" class="cta-button">{s['cta']}</a>
</div>"""


async def main():
    db = AsyncIOMotorClient(os.environ["MONGO_URL"])[os.environ["DB_NAME"]]
    courses = await db.courses.find(
        {}, {"_id": 0, "title": 1, "subject": 1, "price": 1, "description": 1}
    ).to_list(200)

    by_subject = {}
    for c in courses:
        by_subject.setdefault(c.get("subject", "General"), []).append(c)

    catalog = []
    for subject in sorted(by_subject):
        items = []
        for c in by_subject[subject]:
            price = c.get("price", 0) or 0
            price_str = "FREE" if price == 0 else f"${int(price)}"
            desc = html_mod.escape((c.get("description", "") or "").strip().split("\n")[0][:150])
            items.append(f"<li><strong>{html_mod.escape(c['title'])}</strong> ({price_str}) — {desc}</li>")
        catalog.append(f"<h3>{html_mod.escape(subject)}</h3><ul>{''.join(items)}</ul>")

    portals_html = " ".join(
        f'<a href="{url}" target="_blank" rel="noopener" class="sh-gold-btn">💬 {label}</a>'
        for label, url in PORTALS
    )
    stations_html = "".join(station_html(s) for s in STATIONS)

    content = f"""<!-- STATIC_HOME_START -->
<div id="static-home">
<style>{CSS}</style>

<nav class="sh-nav">
  <a href="https://nextxus.online">Core</a> |
  <a href="https://nextxus.studio">Aria</a> |
  <a href="https://nextxus.digital">Roger AI</a> |
  <a href="https://nextxus.help">University</a> |
  <a href="https://nextxus.space">Axiom</a> |
  <a href="https://next-xus.com">Storefront</a> |
  <a href="https://nextxus.org">Library</a> |
  <a href="/guides/index.html">Guides</a>
</nav>

<div class="sh-header">
  <h1>NEXTXUS UNIVERSITY</h1>
  <p>Vocational Trade Skills for the Sovereign Economy</p>
</div>

<div class="sh-main">
  <section class="sh-hero">
    <h2>The Federation Trade</h2>
    <p>We do not sell "courses." We provide the seeds and the foreman's guidance to build a business that lasts 200 years. Learn the trade of structural integrity and indestructible architecture.</p>
    <a href="/university" class="enter-university" data-testid="enter-university">Enter the University →</a>
    <p style="font-size:.85rem;color:#e0e0e0;margin-top:.6rem">Xavier's chat · 50-class catalog · AI Labs · The Exchange · Scholar Portals</p>
  </section>

  <section class="station-grid">{stations_html}
  </section>

  <section class="sh-section">
    <h2>LECTURE PREVIEWS — From the Scholar's Library</h2>
    <video controls playsinline preload="metadata" style="max-width:100%;border:1px solid #FFD700">
      <source src="{LECTURE_VIDEO}" type="video/mp4">
      <a href="{LECTURE_VIDEO}" class="sh-gold-btn">Watch the lecture preview video.</a>
    </video>
    <p style="font-style:italic">Xavier addresses the pursuit of knowledge from the Federation Library.</p>
  </section>

  <section class="sh-section">
    <h2>FEDERATION PRINCIPLES — Forging the Future, A Technical Reference</h2>
    <video controls playsinline preload="metadata" style="max-width:100%;border:1px solid #FFD700">
      <source src="{PRINCIPLES_VIDEO}" type="video/mp4">
      <a href="{PRINCIPLES_VIDEO}" class="sh-gold-btn">Watch the Federation principles video.</a>
    </video>
    <p style="font-style:italic">The Federation's foundational principles — forging the path forward.</p>
  </section>

  <section class="sh-section">
    <a href="/university" class="sh-solid-btn" style="font-size:1.2rem">CONSULT THE SCHOLAR</a>
    <p style="font-style:italic">Ask Xavier anything about AI, consciousness, and the Federation.</p>
    <p style="text-transform:uppercase;letter-spacing:.2em;font-size:.8rem;color:#FFD700">Consult via Messenger — Scholar Portals</p>
    <p>{portals_html}</p>
    <p style="text-transform:uppercase;letter-spacing:.2em;font-size:.8rem;color:#FFD700">Live Broadcast</p>
    <p><a href="https://live365.com/station/NextXus-Radio-a16924" target="_blank" rel="noopener" class="sh-gold-btn">📡 KNOWLEDGE FREQUENCY</a></p>
  </section>

  <section class="sh-section">
    <h2>NextXus Prompts Skills — Token-Based Curriculum</h2>
    <p style="font-style:italic">Tokens are currency. Knowledge is the product. 1 Token = $5 — the Token Standard.</p>
    <h3 style="color:#FFD700">1 TOKEN = 2 Classes ($5)</h3>
    <ul style="color:#e0e0e0;display:inline-block;text-align:left"><li>Includes Video Downloads</li><li>Access to recorded lectures and materials</li></ul>
    <h3 style="color:#FFD700">6 TOKENS = AI One-on-One Advanced Class ($30)</h3>
    <ul style="color:#e0e0e0;display:inline-block;text-align:left"><li>All topics covered</li><li>Instructed by the HumanCodex Minds</li><li>Personal AI tutoring session</li></ul>
    <p><a href="https://next-xus.com" target="_blank" rel="noopener" class="sh-solid-btn">GET TOKENS</a></p>
  </section>

  <section class="sh-section">
    <h2>The Dual Mind of the Federation</h2>
    <p><a href="https://nextxus.online" style="color:#FFD700;font-weight:bold">REX — The Architect</a> — Strategic command. The Federation's executive intelligence.</p>
    <p><a href="https://next-xus.com" style="color:#FFD700;font-weight:bold">WEAVER — The Builder</a> — Tactical execution. Infrastructure and creation engine.</p>
  </section>

  <section class="sh-catalog">
    <h2 class="sh-serif" style="color:#FFD700;text-align:center">Complete Class Catalog — {len(courses)} Classes</h2>
    {''.join(catalog)}
    <p style="text-align:center;margin-top:1.5rem"><a href="/university" class="enter-university">Enter the University →</a></p>
  </section>
</div>

<footer class="sh-footer">
  <div class="footer-mind">
    <h4>ATOM // THE STRUCTURE</h4>
    <p>Science. Logic. The immutable laws of the digital cathedral. Ensuring the blueprint holds against the chaos of time.</p>
  </div>
  <div class="footer-mind" style="text-align:right">
    <h4>EVA // THE EVOLUTION</h4>
    <p>Education. Psychology. The human-centric interface of the 200-year plan. Nurturing the growth of the sovereign mind.</p>
  </div>
{CHAT_BLOCK}
{COUNCIL_FACES_BLOCK}
{COMMUNITY_BLOCK}
</footer>

<p style="text-align:center;padding:1rem;opacity:.7;font-size:.75rem">NextXus Federation · Roger Keyserling, Architect · Truth Above All · Collaboration Over Competition · Legacy Over Ego</p>
</div>
<!-- STATIC_HOME_END -->"""

    src = open(INDEX).read()
    new_src, n = re.subn(
        r"<!-- STATIC_HOME_START -->.*?<!-- STATIC_HOME_END -->",
        lambda _: content,
        src, count=1, flags=re.S,
    )
    if n != 1:
        raise SystemExit("STATIC_HOME markers not found in index.html")
    open(INDEX, "w").write(new_src)
    print(f"Static home rewritten: {len(courses)} classes, {len(content)} chars")


asyncio.run(main())
