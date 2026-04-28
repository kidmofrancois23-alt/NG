<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AgroSense | NGALEU YAMDJA GLORY — 24G2640</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box;}
:root{
  --bg:#f0f7f2;--white:#fff;--border:#c8dfd0;
  --green:#1e7a4a;--gdk:#145534;--glt:#d4edde;
  --gold:#c8860a;--golt:#fdf3dc;
  --red:#c0392b;--rlt:#fdecea;
  --blue:#1a6fa8;--blt:#deeaf7;
  --text:#1a2e23;--mid:#3d5a48;--muted:#6b8f7a;
  --sh:0 2px 10px rgba(30,122,74,.09);
}
body{font-family:'Plus Jakarta Sans',sans-serif;background:var(--bg);color:var(--text);min-height:100vh;display:flex;}
.sb{width:220px;background:var(--gdk);display:flex;flex-direction:column;position:fixed;top:0;left:0;height:100vh;z-index:100;}
.sb-logo{padding:1.4rem 1.2rem 1rem;border-bottom:1px solid rgba(255,255,255,.1);}
.sb-logo h1{font-family:'Syne',sans-serif;font-size:1.2rem;font-weight:800;color:#fff;}
.sb-logo h1 em{color:#7ee8a2;font-style:normal;}
.sb-logo small{color:rgba(255,255,255,.4);font-size:.65rem;display:block;margin-top:3px;}
.sb-sec{padding:.8rem 1rem .3rem;font-size:.6rem;text-transform:uppercase;letter-spacing:.1em;color:rgba(255,255,255,.3);font-weight:700;}
.sb-item{display:flex;align-items:center;gap:10px;padding:10px 1.2rem;color:rgba(255,255,255,.65);cursor:pointer;font-size:.85rem;font-weight:500;border-left:3px solid transparent;transition:.2s;user-select:none;}
.sb-item:hover{background:rgba(255,255,255,.07);color:#fff;}
.sb-item.on{background:rgba(126,232,162,.1);color:#7ee8a2;border-left-color:#7ee8a2;}
.sb-foot{margin-top:auto;padding:1rem 1.2rem;border-top:1px solid rgba(255,255,255,.08);color:rgba(255,255,255,.3);font-size:.66rem;line-height:1.7;}
.wrap{margin-left:220px;flex:1;display:flex;flex-direction:column;}
.topbar{background:var(--white);border-bottom:1px solid var(--border);padding:0 1.8rem;height:56px;display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:50;box-shadow:var(--sh);}
.tb-title{font-family:'Syne',sans-serif;font-size:.92rem;font-weight:800;color:var(--gdk);}
.tb-r{display:flex;align-items:center;gap:.8rem;}
.tb-badge{background:var(--glt);color:var(--green);font-size:.72rem;font-weight:700;padding:4px 12px;border-radius:20px;border:1px solid var(--border);}
.tb-date{font-size:.74rem;color:var(--muted);}
.content{padding:1.6rem;flex:1;}
.pg{display:none;}
.pg.on{display:block;animation:up .3s ease;}
@keyframes up{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
.card{background:var(--white);border:1px solid var(--border);border-radius:13px;padding:1.3rem;box-shadow:var(--sh);margin-bottom:1.2rem;}
.card-hd{font-family:'Syne',sans-serif;font-size:.88rem;font-weight:800;color:var(--gdk);margin-bottom:1.1rem;}
.hero{background:linear-gradient(135deg,var(--gdk),var(--green));border-radius:14px;padding:2rem;color:#fff;margin-bottom:1.2rem;position:relative;overflow:hidden;}
.hero::after{content:'🌿';position:absolute;right:1.5rem;top:50%;transform:translateY(-50%);font-size:4rem;opacity:.12;}
.hero h2{font-family:'Syne',sans-serif;font-size:1.45rem;font-weight:800;margin-bottom:.4rem;}
.hero p{opacity:.82;font-size:.85rem;max-width:460px;line-height:1.6;margin-bottom:1rem;}
.sg{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin-bottom:1.2rem;}
.sc{background:var(--white);border:1px solid var(--border);border-radius:12px;padding:1rem 1.1rem;box-shadow:var(--sh);display:flex;align-items:center;gap:.9rem;}
.sc-ico{width:42px;height:42px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:1.1rem;flex-shrink:0;}
.sc-n{font-family:'Syne',sans-serif;font-size:1.5rem;font-weight:800;color:var(--text);line-height:1;}
.sc-l{font-size:.7rem;color:var(--muted);margin-top:2px;}
.fg{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-bottom:1.2rem;}
.fc{background:var(--white);border:1px solid var(--border);border-radius:12px;padding:1.1rem;box-shadow:var(--sh);cursor:pointer;transition:.2s;}
.fc:hover{transform:translateY(-2px);box-shadow:0 6px 20px rgba(30,122,74,.13);border-color:var(--green);}
.fc-i{font-size:1.6rem;margin-bottom:8px;}
.fc h4{font-family:'Syne',sans-serif;font-size:.84rem;font-weight:800;color:var(--gdk);margin-bottom:4px;}
.fc p{font-size:.76rem;color:var(--muted);line-height:1.5;}
.btn{display:inline-flex;align-items:center;gap:6px;padding:9px 18px;border-radius:8px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:.83rem;cursor:pointer;border:none;transition:.2s;}
.btn-g{background:var(--green);color:#fff;}
.btn-g:hover{background:var(--gdk);}
.btn-w{background:#fff;color:var(--gdk);}
.btn-wh{background:transparent;border:1.5px solid rgba(255,255,255,.4);color:#fff;}
.btn-o{background:transparent;border:1.5px solid var(--border);color:var(--mid);}
.btn-o:hover{border-color:var(--green);color:var(--green);background:var(--glt);}
.btn-gl{background:var(--gold);color:#fff;}
.btn-r{background:var(--red);color:#fff;}
.hbtns{display:flex;gap:.7rem;flex-wrap:wrap;}
.fs{background:var(--white);border:1px solid var(--border);border-radius:13px;padding:1.3rem;margin-bottom:1rem;box-shadow:var(--sh);}
.fs-title{font-family:'Syne',sans-serif;font-size:.85rem;font-weight:800;color:var(--gdk);padding-bottom:.8rem;margin-bottom:1rem;border-bottom:1px solid var(--border);}
.fg2{display:grid;grid-template-columns:1fr 1fr;gap:.9rem;}
.fld{display:flex;flex-direction:column;gap:5px;}
.fld label{font-size:.72rem;font-weight:700;color:var(--mid);text-transform:uppercase;letter-spacing:.04em;}
.fld input,.fld select,.fld textarea{background:var(--bg);border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;color:var(--text);font-family:'Plus Jakarta Sans',sans-serif;font-size:.86rem;font-weight:500;outline:none;transition:.2s;width:100%;}
.fld input::placeholder{color:var(--muted);font-weight:400;}
.fld input:focus,.fld select:focus,.fld textarea:focus{border-color:var(--green);background:#fff;box-shadow:0 0 0 3px rgba(30,122,74,.1);}
.fld select option{background:#fff;color:var(--text);}
.fld textarea{resize:vertical;min-height:75px;}
.span2{grid-column:span 2;}
.rr{display:flex;align-items:center;gap:9px;margin-top:5px;}
.rr input[type=range]{flex:1;accent-color:var(--green);cursor:pointer;border:none;background:none;padding:0;}
.rv{background:var(--glt);color:var(--gdk);font-weight:700;font-size:.8rem;padding:3px 10px;border-radius:20px;min-width:58px;text-align:center;border:1px solid var(--border);}
.sr{display:flex;gap:.8rem;margin-top:1.2rem;flex-wrap:wrap;}
.toast{display:none;align-items:center;gap:9px;padding:10px 14px;border-radius:9px;font-size:.84rem;font-weight:600;margin-top:.8rem;}
.t-ok{background:var(--glt);border:1px solid var(--green);color:var(--gdk);}
.t-er{background:var(--rlt);border:1px solid var(--red);color:var(--red);}
.tw{overflow-x:auto;}
table{width:100%;border-collapse:collapse;}
thead th{text-align:left;padding:8px 12px;font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);background:var(--bg);border-bottom:1px solid var(--border);}
tbody td{padding:9px 12px;font-size:.82rem;color:var(--text);border-bottom:1px solid var(--bg);vertical-align:middle;}
tbody tr:last-child td{border-bottom:none;}
tbody tr:hover td{background:#f8fcf9;}
.badge{display:inline-block;padding:2px 9px;border-radius:20px;font-size:.68rem;font-weight:700;}
.b-g{background:var(--glt);color:var(--gdk);border:1px solid #a8d5bc;}
.b-o{background:var(--golt);color:var(--gold);border:1px solid #f0d08a;}
.b-r{background:var(--rlt);color:var(--red);border:1px solid #f0a8a0;}
.b-b{background:var(--blt);color:var(--blue);border:1px solid #a8c8e8;}
.al{display:flex;align-items:flex-start;gap:8px;padding:10px 12px;border-radius:9px;margin-bottom:6px;font-size:.81rem;}
.al:last-child{margin-bottom:0;}
.al-w{background:var(--golt);border:1px solid #f0d08a;color:#7a5000;}
.al-d{background:var(--rlt);border:1px solid #f0a8a0;color:var(--red);}
.al-ok{background:var(--glt);border:1px solid #a8d5bc;color:var(--gdk);}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:1.1rem;margin-bottom:1.1rem;}
.g3{display:grid;grid-template-columns:1.6fr 1fr;gap:1.1rem;margin-bottom:1.1rem;}
.ai-wrap{display:grid;grid-template-columns:1fr 250px;gap:1.1rem;}
.chat{background:var(--white);border:1px solid var(--border);border-radius:13px;display:flex;flex-direction:column;height:500px;box-shadow:var(--sh);}
.chat-hd{padding:.8rem 1.1rem;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:9px;flex-shrink:0;}
.chat-av{width:34px;height:34px;background:linear-gradient(135deg,var(--green),#4caf7d);border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:.95rem;}
.chat-info strong{font-size:.86rem;color:var(--text);display:block;}
.chat-info small{font-size:.71rem;color:var(--muted);}
.dot{width:7px;height:7px;background:#22c55e;border-radius:50%;display:inline-block;margin-right:4px;}
.msgs{flex:1;overflow-y:auto;padding:.9rem;display:flex;flex-direction:column;gap:10px;}
.msg{display:flex;gap:7px;animation:up .25s ease;}
.msg.u{flex-direction:row-reverse;}
.m-av{width:26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:.78rem;flex-shrink:0;margin-top:2px;}
.msg.ai .m-av{background:var(--glt);}
.msg.u .m-av{background:var(--green);color:#fff;}
.bub{max-width:78%;padding:8px 12px;border-radius:11px;font-size:.83rem;line-height:1.6;}
.msg.ai .bub{background:var(--bg);border:1px solid var(--border);color:var(--text);}
.msg.u .bub{background:var(--green);color:#fff;}
.chat-in{padding:.8rem;border-top:1px solid var(--border);display:flex;gap:7px;flex-shrink:0;}
.chat-in input{flex:1;background:var(--bg);border:1.5px solid var(--border);border-radius:8px;padding:8px 12px;color:var(--text);font-family:'Plus Jakarta Sans',sans-serif;font-size:.84rem;outline:none;transition:.2s;}
.chat-in input::placeholder{color:var(--muted);}
.chat-in input:focus{border-color:var(--green);background:#fff;}
.tp{display:flex;gap:4px;align-items:center;}
.tp span{width:5px;height:5px;background:var(--muted);border-radius:50%;animation:bounce 1.2s infinite;}
.tp span:nth-child(2){animation-delay:.2s;}.tp span:nth-child(3){animation-delay:.4s;}
@keyframes bounce{0%,80%,100%{transform:translateY(0)}40%{transform:translateY(-5px)}}
.qcard{background:var(--white);border:1px solid var(--border);border-radius:13px;padding:1.1rem;box-shadow:var(--sh);}
.qcard h4{font-size:.72rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:8px;}
.qb{display:flex;align-items:center;gap:6px;padding:7px 10px;border-radius:7px;background:var(--bg);border:1px solid var(--border);color:var(--mid);font-size:.78rem;font-weight:500;cursor:pointer;margin-bottom:5px;transition:.2s;width:100%;text-align:left;font-family:'Plus Jakarta Sans',sans-serif;}
.qb:last-child{margin-bottom:0;}
.qb:hover{background:var(--glt);border-color:var(--green);color:var(--gdk);}
.empty{text-align:center;padding:2rem 1rem;color:var(--muted);}
.empty .ei{font-size:2rem;margin-bottom:.6rem;}
.empty p{font-size:.83rem;}
::-webkit-scrollbar{width:4px;height:4px;}
::-webkit-scrollbar-thumb{background:var(--border);border-radius:10px;}
@media(max-width:768px){
  .sb{display:none;}.wrap{margin-left:0;}
  .sg,.fg{grid-template-columns:1fr 1fr;}
  .fg{grid-template-columns:1fr;}
  .g2,.g3,.ai-wrap{grid-template-columns:1fr;}
  .fg2{grid-template-columns:1fr;}
  .span2{grid-column:span 1;}
}
</style>
</head>
<body>

<aside class="sb">
  <div class="sb-logo">
    <h1>🌿 <em>Agro</em>Sense</h1>
    <small>INF232 — EC2<br>NGALEU YAMDJA GLORY · 24G2640</small>
  </div>
  <div class="sb-sec">Navigation</div>
  <div class="sb-item on" onclick="nav('accueil',this)">🏠 &nbsp;Accueil</div>
  <div class="sb-item" onclick="nav('collecte',this)">📋 &nbsp;Nouvelle collecte</div>
  <div class="sb-item" onclick="nav('dashboard',this)">📊 &nbsp;Dashboard</div>
  <div class="sb-item" onclick="nav('ia',this)">🤖 &nbsp;IA Analyse</div>
  <div class="sb-sec" style="margin-top:.5rem;">Outils</div>
  <div class="sb-item" onclick="nav('export',this)">📤 &nbsp;Exporter</div>
  <div class="sb-foot">AgroSense v4.0 · INF232<br>Matricule : 24G2640</div>
</aside>

<div class="wrap">
  <div class="topbar">
    <div class="tb-title" id="tb-title">🏠 Accueil</div>
    <div class="tb-r">
      <div class="tb-date" id="tb-date"></div>
      <div class="tb-badge" id="tb-cnt">0 collectes</div>
    </div>
  </div>

  <div class="content">

    <!-- ACCUEIL -->
    <div class="pg on" id="pg-accueil">
      <div class="hero">
        <h2>🌾 AgroSense — Collecte & Analyse Agricole</h2>
        <p>Plateforme intelligente de collecte de données agricoles avec analyse IA. INF232 EC2 · NGALEU YAMDJA GLORY · 24G2640</p>
        <div class="hbtns">
          <button class="btn btn-w" onclick="nav('collecte',null)">📋 Nouvelle collecte</button>
          <button class="btn btn-wh" onclick="nav('dashboard',null)">📊 Dashboard</button>
        </div>
      </div>
      <div class="sg">
        <div class="sc"><div class="sc-ico" style="background:#e8f5ee;">📋</div><div><div class="sc-n" id="a-tot">0</div><div class="sc-l">Collectes totales</div></div></div>
        <div class="sc"><div class="sc-ico" style="background:#fdf3dc;">🌾</div><div><div class="sc-n" id="a-clt">0</div><div class="sc-l">Cultures suivies</div></div></div>
        <div class="sc"><div class="sc-ico" style="background:#deeaf7;">📐</div><div><div class="sc-n" id="a-sup">0 ha</div><div class="sc-l">Superficie totale</div></div></div>
        <div class="sc"><div class="sc-ico" style="background:#fdecea;">⚠️</div><div><div class="sc-n" id="a-al">0</div><div class="sc-l">Alertes actives</div></div></div>
      </div>
      <div class="fg">
        <div class="fc" onclick="nav('collecte',null)"><div class="fc-i">📋</div><h4>Collecte de données</h4><p>Saisissez les données de vos exploitations agricoles.</p></div>
        <div class="fc" onclick="nav('dashboard',null)"><div class="fc-i">📊</div><h4>Dashboard & Évolution</h4><p>Visualisez l'évolution des rendements en graphiques dynamiques.</p></div>
        <div class="fc" onclick="nav('ia',null)"><div class="fc-i">🤖</div><h4>IA Agronomique</h4><p>Obtenez des recommandations personnalisées par l'IA.</p></div>
      </div>
      <div class="card">
        <div class="card-hd">🕐 5 dernières collectes</div>
        <div class="tw"><table><thead><tr><th>Date</th><th>Agriculteur</th><th>Région</th><th>Culture</th><th>Rendement</th><th>Statut</th></tr></thead><tbody id="a-recent"></tbody></table></div>
      </div>
    </div>

    <!-- COLLECTE -->
    <div class="pg" id="pg-collecte">
      <div class="fs">
        <div class="fs-title">👤 Informations de l'agriculteur</div>
        <div class="fg2">
          <div class="fld"><label>Nom complet *</label><input type="text" id="f-nom" placeholder="Ex : Kouassi Jean-Baptiste"></div>
          <div class="fld"><label>Région / Village *</label><input type="text" id="f-reg" placeholder="Ex : Yamoussoukro"></div>
          <div class="fld"><label>Téléphone</label><input type="tel" id="f-tel" placeholder="+225 07 00 00 00"></div>
          <div class="fld"><label>Date de collecte</label><input type="date" id="f-dat"></div>
        </div>
      </div>
      <div class="fs">
        <div class="fs-title">🌾 Données de la culture</div>
        <div class="fg2">
          <div class="fld"><label>Type de culture *</label>
            <select id="f-cul">
              <option value="">-- Sélectionner --</option>
              <option value="Maïs">🌽 Maïs</option>
              <option value="Manioc">🍠 Manioc</option>
              <option value="Riz">🍚 Riz</option>
              <option value="Café">☕ Café</option>
              <option value="Cacao">🍫 Cacao</option>
              <option value="Igname">🥔 Igname</option>
              <option value="Tomate">🍅 Tomate</option>
              <option value="Arachide">🥜 Arachide</option>
              <option value="Autre">🌿 Autre</option>
            </select>
          </div>
          <div class="fld"><label>Superficie (ha)</label><input type="number" id="f-sup" placeholder="Ex : 2.5" min="0" step="0.1"></div>
          <div class="fld"><label>Stade de croissance</label>
            <select id="f-std">
              <option value="">-- Sélectionner --</option>
              <option>Semis</option><option>Germination</option>
              <option>Croissance végétative</option><option>Floraison</option>
              <option>Maturation</option><option>Récolte</option>
            </select>
          </div>
          <div class="fld"><label>Rendement estimé (kg/ha)</label><input type="number" id="f-ren" placeholder="Ex : 1500" min="0"></div>
        </div>
      </div>
      <div class="fs">
        <div class="fs-title">🌤️ Conditions climatiques</div>
        <div class="fg2">
          <div class="fld"><label>🌡️ Température (°C)</label><div class="rr"><input type="range" id="f-tmp" min="15" max="45" value="28" oninput="setR('v-tmp',this.value,'°C')"><div class="rv" id="v-tmp">28°C</div></div></div>
          <div class="fld"><label>🌧️ Pluviométrie (mm)</label><div class="rr"><input type="range" id="f-plu" min="0" max="500" value="120" oninput="setR('v-plu',this.value,' mm')"><div class="rv" id="v-plu">120 mm</div></div></div>
          <div class="fld"><label>💧 Humidité sol (%)</label><div class="rr"><input type="range" id="f-hum" min="0" max="100" value="60" oninput="setR('v-hum',this.value,'%')"><div class="rv" id="v-hum">60%</div></div></div>
          <div class="fld"><label>Type de sol</label>
            <select id="f-sol"><option>Argilo-limoneux</option><option>Sableux</option><option>Argileux</option><option>Limoneux</option><option>Latéritique</option><option>Ferrallitique</option></select>
          </div>
        </div>
      </div>
      <div class="fs">
        <div class="fs-title">🔬 Intrants & Observations</div>
        <div class="fg2">
          <div class="fld"><label>Engrais utilisé</label><select id="f-eng"><option>Aucun</option><option>NPK</option><option>Urée</option><option>Compost organique</option><option>Fumier animal</option><option>Engrais vert</option></select></div>
          <div class="fld"><label>Maladies / Ravageurs</label><select id="f-mal"><option>Aucune</option><option>Mildiou</option><option>Rouille</option><option>Charbon</option><option>Insectes ravageurs</option><option>Pourriture racinaire</option><option>Autre</option></select></div>
          <div class="fld span2"><label>Observations</label><textarea id="f-obs" placeholder="Décrivez toute observation particulière..."></textarea></div>
        </div>
        <div class="sr">
          <button class="btn btn-g" onclick="save()">✅ Enregistrer</button>
          <button class="btn btn-o" onclick="reset()">🔄 Réinitialiser</button>
          <button class="btn btn-gl" onclick="toAI()">🤖 Analyser avec IA</button>
        </div>
        <div class="toast t-ok" id="tok">✅ Données enregistrées ! Dashboard mis à jour.</div>
        <div class="toast t-er" id="ter">⚠️ Remplissez le nom et le type de culture.</div>
      </div>
    </div>

    <!-- DASHBOARD -->
    <div class="pg" id="pg-dashboard">
      <div class="sg">
        <div class="sc"><div class="sc-ico" style="background:#e8f5ee;">📋</div><div><div class="sc-n" id="d-tot">0</div><div class="sc-l">Collectes</div></div></div>
        <div class="sc"><div class="sc-ico" style="background:#fdf3dc;">📈</div><div><div class="sc-n" id="d-moy">—</div><div class="sc-l">Rendement moyen</div></div></div>
        <div class="sc"><div class="sc-ico" style="background:#deeaf7;">📐</div><div><div class="sc-n" id="d-sup">0 ha</div><div class="sc-l">Superficie totale</div></div></div>
        <div class="sc"><div class="sc-ico" style="background:#fdecea;">⚠️</div><div><div class="sc-n" id="d-al">0</div><div class="sc-l">Alertes</div></div></div>
      </div>
      <div class="card"><div class="card-hd">📈 Évolution des rendements dans le temps</div><canvas id="c-trend" height="100"></canvas></div>
      <div class="g2">
        <div class="card"><div class="card-hd">📊 Rendement moyen par culture (kg/ha)</div><canvas id="c-bar" height="180"></canvas></div>
        <div class="card"><div class="card-hd">🥧 Répartition des cultures</div><canvas id="c-donut" height="180"></canvas></div>
      </div>
      <div class="g2">
        <div class="card"><div class="card-hd">🌡️ Conditions climatiques moyennes</div><canvas id="c-clim" height="150"></canvas></div>
        <div class="card"><div class="card-hd">🚨 Alertes & Recommandations</div><div id="d-alerts"></div></div>
      </div>
      <div class="card">
        <div class="card-hd">📋 Toutes les collectes enregistrées</div>
        <div class="tw"><table><thead><tr><th>Date</th><th>Agriculteur</th><th>Région</th><th>Culture</th><th>Superficie</th><th>Rendement</th><th>Sol</th><th>Engrais</th><th>Maladies</th><th>Statut</th></tr></thead><tbody id="d-table"></tbody></table></div>
      </div>
    </div>

    <!-- IA -->
    <div class="pg" id="pg-ia">
      <div class="ai-wrap">
        <div class="chat">
          <div class="chat-hd">
            <div class="chat-av">🤖</div>
            <div class="chat-info"><strong>AgroIA — Assistant Intelligent</strong><small><span class="dot"></span>En ligne · Agronomie africaine</small></div>
          </div>
          <div class="msgs" id="msgs">
            <div class="msg ai"><div class="m-av">🤖</div><div class="bub">Bonjour ! Je suis <strong>AgroIA</strong>, votre conseiller agronomique. Je peux analyser vos cultures et vous donner des recommandations concrètes. Comment puis-je vous aider ?</div></div>
          </div>
          <div class="chat-in">
            <input type="text" id="ai-in" placeholder="Posez votre question agricole..." onkeydown="if(event.key==='Enter')send()">
            <button class="btn btn-g" onclick="send()">Envoyer</button>
          </div>
        </div>
        <div style="display:flex;flex-direction:column;gap:1rem;">
          <div class="qcard">
            <h4>Questions rapides</h4>
            <button class="qb" onclick="q('Quelles cultures sont adaptées à la saison sèche en Afrique de l\'Ouest ?')">🌞 Cultures saison sèche</button>
            <button class="qb" onclick="q('Comment améliorer le rendement du maïs avec peu d\'intrants ?')">🌽 Améliorer rendement maïs</button>
            <button class="qb" onclick="q('Quels engrais utiliser pour le riz en zone tropicale ?')">🍚 Engrais pour le riz</button>
            <button class="qb" onclick="q('Comment identifier et traiter le mildiou ?')">🔬 Traiter le mildiou</button>
            <button class="qb" onclick="q('Meilleures pratiques de conservation des sols en Afrique ?')">🌱 Conservation des sols</button>
            <button class="qb" onclick="q('Comment irriguer efficacement avec peu d\'eau ?')">💧 Irrigation efficace</button>
          </div>
          <div class="qcard">
            <h4>Système</h4>
            <div style="font-size:.77rem;color:var(--muted);line-height:1.9;">🤖 Claude Sonnet<br>🌍 Agriculture tropicale<br>📋 Collectes : <span id="ia-cnt">0</span></div>
          </div>
        </div>
      </div>
    </div>

    <!-- EXPORT -->
    <div class="pg" id="pg-export">
      <div class="card" style="max-width:520px;">
        <div class="card-hd">📤 Exporter les données</div>
        <p style="color:var(--muted);font-size:.84rem;margin-bottom:1.2rem;">Téléchargez toutes vos collectes dans le format souhaité.</p>
        <div style="display:flex;flex-direction:column;gap:.8rem;">
          <button class="btn btn-g" onclick="xJSON()" style="width:100%;justify-content:center;">📄 Exporter en JSON</button>
          <button class="btn btn-o" onclick="xCSV()" style="width:100%;justify-content:center;">📊 Exporter en CSV</button>
          <button class="btn btn-r" onclick="clearAll()" style="width:100%;justify-content:center;margin-top:.3rem;">🗑️ Effacer toutes les données</button>
        </div>
        <div style="margin-top:1.1rem;padding:.8rem;background:var(--bg);border-radius:9px;font-size:.78rem;color:var(--muted);">
          💡 <strong>Total :</strong> <span id="exp-cnt">0</span> collecte(s) enregistrée(s).
        </div>
      </div>
    </div>

  </div>
</div>

<script>
// DEMO DATA
const DEMO=[
  {id:1,date:'2025-01-10',nom:'Koné Mamadou',reg:'Korhogo',tel:'',cul:'Riz',sup:4.5,std:'Récolte',ren:2200,tmp:30,plu:180,hum:72,sol:'Argilo-limoneux',eng:'NPK',mal:'Aucune',obs:'Bonne saison'},
  {id:2,date:'2025-01-22',nom:'Diabaté Mariam',reg:'Bouaké',tel:'',cul:'Maïs',sup:2.0,std:'Récolte',ren:1600,tmp:32,plu:95,hum:55,sol:'Sableux',eng:'Urée',mal:'Aucune',obs:'Rendement correct'},
  {id:3,date:'2025-02-05',nom:'Bamba Fatou',reg:'Man',tel:'',cul:'Cacao',sup:3.2,std:'Maturation',ren:700,tmp:27,plu:220,hum:80,sol:'Argileux',eng:'Compost organique',mal:'Mildiou',obs:'Mildiou détecté'},
  {id:4,date:'2025-02-18',nom:'Kouassi Jean',reg:'Yamoussoukro',tel:'',cul:'Maïs',sup:1.8,std:'Récolte',ren:1900,tmp:31,plu:110,hum:60,sol:'Latéritique',eng:'NPK',mal:'Aucune',obs:''},
  {id:5,date:'2025-03-02',nom:'Traoré Bakary',reg:'Ferkessédougou',tel:'',cul:'Arachide',sup:2.5,std:'Récolte',ren:1100,tmp:35,plu:60,hum:40,sol:'Sableux',eng:'Aucun',mal:'Aucune',obs:'Saison sèche'},
  {id:6,date:'2025-03-15',nom:'Coulibaly Awa',reg:'Bouaké',tel:'',cul:'Riz',sup:5.0,std:'Récolte',ren:2500,tmp:29,plu:195,hum:78,sol:'Argilo-limoneux',eng:'NPK',mal:'Aucune',obs:'Excellente saison'},
  {id:7,date:'2025-04-01',nom:'Koné Mamadou',reg:'Korhogo',tel:'',cul:'Maïs',sup:4.0,std:'Floraison',ren:1400,tmp:33,plu:75,hum:48,sol:'Latéritique',eng:'Urée',mal:'Insectes ravageurs',obs:'Chenilles légionnaires'},
  {id:8,date:'2025-04-10',nom:'Yao Koffi',reg:'Abengourou',tel:'',cul:'Cacao',sup:6.0,std:'Maturation',ren:920,tmp:26,plu:260,hum:85,sol:'Argileux',eng:'Fumier animal',mal:'Aucune',obs:'Bonne croissance'},
  {id:9,date:'2025-04-18',nom:'Soro Naminata',reg:'Korhogo',tel:'',cul:'Tomate',sup:0.8,std:'Récolte',ren:580,tmp:36,plu:30,hum:35,sol:'Sableux',eng:'NPK',mal:'Insectes ravageurs',obs:'Sécheresse'},
  {id:10,date:'2025-04-20',nom:'Ouattara Adama',reg:'Yamoussoukro',tel:'',cul:'Manioc',sup:3.0,std:'Récolte',ren:3200,tmp:28,plu:140,hum:65,sol:'Ferrallitique',eng:'Compost organique',mal:'Aucune',obs:'Très bon rendement'},
];

let DB=JSON.parse(localStorage.getItem('agrosense_v4')||'null');
if(!DB||DB.length===0){DB=[...DEMO];localStorage.setItem('agrosense_v4',JSON.stringify(DB));}
function saveDB(){localStorage.setItem('agrosense_v4',JSON.stringify(DB));}

// NAVIGATION
const titles={accueil:'🏠 Accueil',collecte:'📋 Nouvelle collecte',dashboard:'📊 Dashboard',ia:'🤖 IA Analyse',export:'📤 Exporter'};
function nav(id,el){
  document.querySelectorAll('.pg').forEach(p=>p.classList.remove('on'));
  document.querySelectorAll('.sb-item').forEach(n=>n.classList.remove('on'));
  document.getElementById('pg-'+id).classList.add('on');
  document.getElementById('tb-title').textContent=titles[id]||'';
  if(el)el.classList.add('on');
  else document.querySelectorAll('.sb-item').forEach(n=>{if(n.getAttribute('onclick')&&n.getAttribute('onclick').includes("'"+id+"'"))n.classList.add('on');});
  if(id==='dashboard')refreshDash();
  if(id==='accueil')refreshHome();
  if(id==='ia')document.getElementById('ia-cnt').textContent=DB.length;
  if(id==='export')document.getElementById('exp-cnt').textContent=DB.length;
}

// DATE
document.getElementById('tb-date').textContent=new Date().toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long',year:'numeric'});
function updCnt(){document.getElementById('tb-cnt').textContent=DB.length+' collecte'+(DB.length>1?'s':'');}
updCnt();

// FORM
document.getElementById('f-dat').valueAsDate=new Date();
function setR(id,v,u){document.getElementById(id).textContent=v+u;}

function save(){
  const nom=document.getElementById('f-nom').value.trim();
  const cul=document.getElementById('f-cul').value;
  if(!nom||!cul){showT('ter');return;}
  const e={
    id:Date.now(),
    date:document.getElementById('f-dat').value,
    nom,reg:document.getElementById('f-reg').value.trim(),
    tel:document.getElementById('f-tel').value.trim(),
    cul,sup:parseFloat(document.getElementById('f-sup').value)||0,
    std:document.getElementById('f-std').value,
    ren:parseInt(document.getElementById('f-ren').value)||0,
    tmp:parseInt(document.getElementById('f-tmp').value),
    plu:parseInt(document.getElementById('f-plu').value),
    hum:parseInt(document.getElementById('f-hum').value),
    sol:document.getElementById('f-sol').value,
    eng:document.getElementById('f-eng').value,
    mal:document.getElementById('f-mal').value,
    obs:document.getElementById('f-obs').value.trim()
  };
  DB.unshift(e);saveDB();updCnt();showT('tok');reset();
}

function showT(id){
  document.getElementById('tok').style.display='none';
  document.getElementById('ter').style.display='none';
  document.getElementById(id).style.display='flex';
  setTimeout(()=>document.getElementById(id).style.display='none',4000);
}

function reset(){
  ['f-nom','f-reg','f-tel','f-sup','f-ren','f-obs'].forEach(i=>document.getElementById(i).value='');
  document.getElementById('f-cul').value='';
  document.getElementById('f-std').value='';
  document.getElementById('f-dat').valueAsDate=new Date();
  document.getElementById('f-tmp').value=28;setR('v-tmp',28,'°C');
  document.getElementById('f-plu').value=120;setR('v-plu',120,' mm');
  document.getElementById('f-hum').value=60;setR('v-hum',60,'%');
}

// HOME
function refreshHome(){
  document.getElementById('a-tot').textContent=DB.length;
  document.getElementById('a-clt').textContent=[...new Set(DB.map(e=>e.cul))].length;
  document.getElementById('a-sup').textContent=DB.reduce((a,e)=>a+(e.sup||0),0).toFixed(1)+' ha';
  document.getElementById('a-al').textContent=DB.filter(e=>e.ren>0&&e.ren<800).length;
  const tb=document.getElementById('a-recent');
  if(!DB.length){tb.innerHTML='<tr><td colspan="6"><div class="empty"><div class="ei">📋</div><p>Aucune collecte. <a href="#" onclick="nav(\'collecte\',null)" style="color:var(--green)">Commencer ici</a></p></div></td></tr>';return;}
  tb.innerHTML=DB.slice(0,5).map(rowH).join('');
}

// DASHBOARD
let cT,cB,cD,cC;
function refreshDash(){
  document.getElementById('d-tot').textContent=DB.length;
  const rs=DB.filter(e=>e.ren>0).map(e=>e.ren);
  const moy=rs.length?Math.round(rs.reduce((a,b)=>a+b,0)/rs.length):0;
  document.getElementById('d-moy').textContent=moy?moy+' kg/ha':'—';
  document.getElementById('d-sup').textContent=DB.reduce((a,e)=>a+(e.sup||0),0).toFixed(1)+' ha';
  document.getElementById('d-al').textContent=DB.filter(e=>e.ren>0&&e.ren<800).length;
  buildCharts();buildTable();buildAlerts();
}

function col(c){
  const m={Maïs:'#c8860a',Riz:'#1a6fa8',Cacao:'#8b5cf6',Café:'#92400e',Manioc:'#4caf7d',Igname:'#f59e0b',Tomate:'#e05c5c',Arachide:'#d97706',Autre:'#6b8f7a'};
  return m[c]||'#1e7a4a';
}

function buildCharts(){
  // TREND
  const sorted=[...DB].filter(e=>e.ren>0).sort((a,b)=>new Date(a.date)-new Date(b.date));
  if(cT)cT.destroy();
  cT=new Chart(document.getElementById('c-trend').getContext('2d'),{
    type:'line',
    data:{
      labels:sorted.length?sorted.map(e=>fmt(e.date)+' ('+e.cul+')'):['Aucune donnée'],
      datasets:[{label:'Rendement (kg/ha)',data:sorted.length?sorted.map(e=>e.ren):[0],borderColor:'#1e7a4a',backgroundColor:'rgba(30,122,74,0.07)',pointBackgroundColor:sorted.map(e=>col(e.cul)),pointBorderColor:'#fff',pointBorderWidth:2,pointRadius:6,tension:0.4,fill:true}]
    },
    options:{responsive:true,plugins:{legend:{display:false}},scales:{x:{grid:{display:false},ticks:{color:'#6b8f7a',font:{size:10},maxRotation:35}},y:{grid:{color:'rgba(0,0,0,0.04)'},ticks:{color:'#6b8f7a'}}}}
  });

  // BAR
  const cm={};
  DB.forEach(e=>{if(!e.cul)return;if(!cm[e.cul])cm[e.cul]={t:0,n:0};if(e.ren>0){cm[e.cul].t+=e.ren;cm[e.cul].n++;}});
  const bl=Object.keys(cm);
  if(cB)cB.destroy();
  cB=new Chart(document.getElementById('c-bar').getContext('2d'),{
    type:'bar',
    data:{labels:bl.length?bl:['—'],datasets:[{data:bl.map(l=>cm[l].n>0?Math.round(cm[l].t/cm[l].n):0),backgroundColor:bl.map(l=>col(l)),borderRadius:8,borderSkipped:false}]},
    options:{responsive:true,plugins:{legend:{display:false}},scales:{x:{grid:{display:false},ticks:{color:'#6b8f7a'}},y:{grid:{color:'rgba(0,0,0,0.04)'},ticks:{color:'#6b8f7a'}}}}
  });

  // DONUT
  const dm={};DB.forEach(e=>{if(e.cul)dm[e.cul]=(dm[e.cul]||0)+1;});
  const dl=Object.keys(dm);
  if(cD)cD.destroy();
  cD=new Chart(document.getElementById('c-donut').getContext('2d'),{
    type:'doughnut',
    data:{labels:dl.length?dl:['Aucune donnée'],datasets:[{data:dl.length?dl.map(l=>dm[l]):[1],backgroundColor:dl.map(l=>col(l)),borderWidth:3,borderColor:'#fff',hoverOffset:8}]},
    options:{responsive:true,cutout:'58%',plugins:{legend:{position:'bottom',labels:{color:'#3d5a48',font:{size:11},padding:10}}}}
  });

  // CLIM
  const at=DB.length?Math.round(DB.reduce((a,e)=>a+(e.tmp||0),0)/DB.length):0;
  const ap=DB.length?Math.round(DB.reduce((a,e)=>a+(e.plu||0),0)/DB.length):0;
  const ah=DB.length?Math.round(DB.reduce((a,e)=>a+(e.hum||0),0)/DB.length):0;
  if(cC)cC.destroy();
  cC=new Chart(document.getElementById('c-clim').getContext('2d'),{
    type:'bar',
    data:{labels:['Température (°C)','Pluviométrie (mm/10)','Humidité sol (%)'],datasets:[{data:[at,Math.round(ap/10),ah],backgroundColor:['#c8860a','#1a6fa8','#1e7a4a'],borderRadius:8,borderSkipped:false}]},
    options:{responsive:true,indexAxis:'y',plugins:{legend:{display:false}},scales:{x:{grid:{color:'rgba(0,0,0,0.04)'},ticks:{color:'#6b8f7a'}},y:{grid:{display:false},ticks:{color:'#6b8f7a'}}}}
  });
}

function buildTable(){
  const tb=document.getElementById('d-table');
  if(!DB.length){tb.innerHTML='<tr><td colspan="10"><div class="empty"><div class="ei">📊</div><p>Aucune donnée.</p></div></td></tr>';return;}
  tb.innerHTML=DB.map(e=>{
    const r=e.ren||0;
    const bc=r>1500?'b-g':r>800?'b-o':r>0?'b-r':'b-b';
    const bt=r>1500?'Excellent':r>800?'Bon':r>0?'Faible':'N/A';
    return `<tr><td>${fmt(e.date)}</td><td><strong>${e.nom}</strong></td><td>${e.reg||'—'}</td><td>${e.cul}</td><td>${e.sup?e.sup+' ha':'—'}</td><td><strong>${r?r+' kg/ha':'—'}</strong></td><td>${e.sol||'—'}</td><td>${e.eng||'—'}</td><td>${e.mal||'—'}</td><td><span class="badge ${bc}">${bt}</span></td></tr>`;
  }).join('');
}

function buildAlerts(){
  const box=document.getElementById('d-alerts');
  const low=DB.filter(e=>e.ren>0&&e.ren<800);
  const mal=DB.filter(e=>e.mal&&e.mal!=='Aucune');
  if(!low.length&&!mal.length){box.innerHTML='<div class="al al-ok">✅ Aucune alerte. Tout va bien !</div>';return;}
  let h='';
  low.slice(0,3).forEach(e=>{h+=`<div class="al al-d">⚠️ <div><strong>${e.nom}</strong> (${e.reg||'—'}) : Rendement ${e.cul} = ${e.ren} kg/ha — Faible</div></div>`;});
  mal.slice(0,3).forEach(e=>{h+=`<div class="al al-w">🦠 <div><strong>${e.nom}</strong> : ${e.mal} sur ${e.cul} — Traitement recommandé</div></div>`;});
  box.innerHTML=h;
}

function rowH(e){
  const r=e.ren||0;
  const bc=r>1500?'b-g':r>800?'b-o':r>0?'b-r':'b-b';
  const bt=r>1500?'Excellent':r>800?'Bon':r>0?'Faible':'N/A';
  return `<tr><td>${fmt(e.date)}</td><td><strong>${e.nom}</strong></td><td>${e.reg||'—'}</td><td>${e.cul}</td><td>${r?r+' kg/ha':'—'}</td><td><span class="badge ${bc}">${bt}</span></td></tr>`;
}

function fmt(d){return d?new Date(d).toLocaleDateString('fr-FR'):'—';}

// AI
const SYS=`Tu es AgroIA, expert agronome en agriculture africaine tropicale. Tu réponds en français, de manière concise et pratique. Maximum 3 paragraphes courts par réponse.`;
let hist=[];

async function send(){
  const inp=document.getElementById('ai-in');
  const txt=inp.value.trim();if(!txt)return;
  inp.value='';addMsg('u','👤',txt);hist.push({role:'user',content:txt});showTyp();
  try{
    const r=await fetch('https://api.anthropic.com/v1/messages',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({model:'claude-sonnet-4-20250514',max_tokens:1000,system:SYS,messages:hist})});
    const d=await r.json();hideTyp();
    const rep=d.content?.map(c=>c.text||'').join('')||"Désolé, je n'ai pas pu répondre.";
    hist.push({role:'assistant',content:rep});addMsg('ai','🤖',rep);
  }catch(e){hideTyp();addMsg('ai','🤖','⚠️ Connexion impossible. Vérifiez votre connexion.');}
}

function q(t){document.getElementById('ai-in').value=t;send();}

function addMsg(role,av,txt){
  const box=document.getElementById('msgs');
  const div=document.createElement('div');div.className='msg '+role;
  div.innerHTML=`<div class="m-av">${av}</div><div class="bub">${txt.replace(/\n/g,'<br>')}</div>`;
  box.appendChild(div);box.scrollTop=box.scrollHeight;
}

let tEl=null;
function showTyp(){
  const b=document.getElementById('msgs');
  tEl=document.createElement('div');tEl.className='msg ai';
  tEl.innerHTML='<div class="m-av">🤖</div><div class="bub"><div class="tp"><span></span><span></span><span></span></div></div>';
  b.appendChild(tEl);b.scrollTop=b.scrollHeight;
}
function hideTyp(){if(tEl){tEl.remove();tEl=null;}}

function toAI(){
  const c=document.getElementById('f-cul').value||'non spécifiée';
  const r=document.getElementById('f-ren').value||'non renseigné';
  const txt=`Analyse cette situation : Culture=${c}, Rendement=${r} kg/ha, Température=${document.getElementById('f-tmp').value}°C, Pluie=${document.getElementById('f-plu').value}mm, Sol=${document.getElementById('f-sol').value}, Engrais=${document.getElementById('f-eng').value}, Maladies=${document.getElementById('f-mal').value}. Donne tes recommandations.`;
  nav('ia',null);setTimeout(()=>{document.getElementById('ai-in').value=txt;send();},400);
}

// EXPORT
function xJSON(){if(!DB.length)return alert('Aucune donnée.');const b=new Blob([JSON.stringify(DB,null,2)],{type:'application/json'});dl(b,'agrosense_ngaleu_24g2640.json');}
function xCSV(){
  if(!DB.length)return alert('Aucune donnée.');
  const k=Object.keys(DB[0]);
  const rows=[k.join(','),...DB.map(e=>k.map(ki=>'"'+(e[ki]||'')+'"').join(','))];
  dl(new Blob([rows.join('\n')],{type:'text/csv'}),'agrosense_ngaleu_24g2640.csv');
}
function dl(blob,name){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;a.click();}
function clearAll(){if(confirm('⚠️ Supprimer TOUTES les données ?')){DB=[];saveDB();updCnt();alert('Données effacées.');}}

// INIT
refreshHome();
</script>
</body>
</html>