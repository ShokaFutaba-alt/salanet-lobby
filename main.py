<!doctype html>
<html lang="pt">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#101827">
  <title>SalaNet — Salas online</title>
  <style>
    :root { color-scheme: dark; --bg:#0b1220; --panel:#121d30; --line:#26364f; --muted:#9aabc3; --text:#f3f6fc; --accent:#69e0b1; --blue:#8bb7ff; }
    * { box-sizing:border-box; }
    body { margin:0; background:radial-gradient(ellipse at top,#172943 0,#0b1220 55%); color:var(--text); font:16px system-ui,-apple-system,Segoe UI,sans-serif; min-height:100vh; }
    .wrap { width:min(760px,100%); margin:auto; padding:34px 18px 60px; }
    header { display:flex; align-items:center; justify-content:space-between; gap:12px; margin-bottom:28px; }
    .brand { display:flex; align-items:center; gap:12px; }
    .logo { width:46px; height:46px; display:grid; place-items:center; border-radius:14px; background:linear-gradient(135deg,#69e0b1,#66a9ff); color:#07131d; font-weight:900; font-size:21px; }
    h1 { margin:0; font-size:25px; letter-spacing:.3px; }
    .sub { color:var(--muted); font-size:12px; letter-spacing:2px; margin-top:2px; }
    .status { color:var(--accent); font-size:13px; white-space:nowrap; }
    .intro { margin:0 0 24px; }
    .intro h2 { font-size:25px; margin:0 0 7px; }
    .intro p { color:var(--muted); margin:0; line-height:1.5; }
    .panel { background:rgba(18,29,48,.94); border:1px solid var(--line); border-radius:18px; padding:20px; margin:16px 0; box-shadow:0 12px 32px #0002; }
    .panel h3 { margin:0 0 15px; font-size:17px; }
    label { display:block; color:var(--muted); font-size:13px; margin:12px 0 6px; }
    input { width:100%; border:1px solid var(--line); background:#0b1423; color:var(--text); border-radius:11px; padding:13px 14px; font:inherit; outline:none; }
    input:focus { border-color:var(--blue); }
    button { border:0; border-radius:11px; padding:13px 16px; font:700 15px system-ui; cursor:pointer; }
    button:disabled { opacity:.55; cursor:wait; }
    .primary { background:var(--accent); color:#071a16; width:100%; margin-top:15px; }
    .secondary { background:#263b59; color:var(--text); }
    .joinrow { display:flex; gap:9px; align-items:end; }
    .joinrow .field { flex:1; min-width:0; }
    .joinrow button { margin-bottom:0; }
    .rooms-head { display:flex; align-items:center; justify-content:space-between; gap:12px; margin:26px 0 12px; }
    .rooms-head h3 { margin:0; font-size:19px; }
    .refresh { color:var(--blue); background:transparent; padding:8px; }
    .room { border:1px solid var(--line); background:rgba(18,29,48,.8); border-radius:15px; padding:16px; margin:10px 0; }
    .roomtop { display:flex; justify-content:space-between; gap:12px; align-items:center; }
    .roomname { font-weight:750; overflow-wrap:anywhere; }
    .pill { font-size:12px; padding:5px 9px; border-radius:999px; white-space:nowrap; }
    .open { background:#153d35; color:var(--accent); }
    .full { background:#493322; color:#ffc98a; }
    .meta { color:var(--muted); font-size:13px; margin:9px 0 13px; }
    .roomfoot { display:flex; align-items:center; justify-content:space-between; gap:10px; }
    .roomid { color:var(--blue); font:700 13px ui-monospace,monospace; letter-spacing:1px; }
    .empty { color:var(--muted); text-align:center; padding:26px 12px; border:1px dashed var(--line); border-radius:14px; }
    #notice { display:none; padding:12px 14px; border-radius:11px; margin:14px 0; font-size:14px; line-height:1.4; }
    #notice.show { display:block; background:#17372f; color:#b8f7df; }
    #notice.error { background:#48272c; color:#ffd0d0; }
    footer { color:#71839c; font-size:12px; text-align:center; margin-top:28px; line-height:1.5; }
    @media(max-width:520px) { .wrap{padding:24px 14px 42px}.panel{padding:16px}.joinrow{display:block}.joinrow button{width:100%;margin-top:10px}.status{font-size:11px} }
  </style>
</head>
<body>
  <main class="wrap">
    <header>
      <div class="brand">
        <div class="logo">S</div>
        <div><h1>SalaNet</h1><div class="sub">LOBBY DISCOVERY</div></div>
      </div>
      <div class="status">● Servidor online</div>
    </header>

    <section class="intro">
      <h2>Encontra a tua sala.</h2>
      <p>Cria uma sala ou entra numa que já esteja disponível.</p>
    </section>

    <div id="notice" role="status"></div>

    <section class="panel">
      <h3>Criar uma sala</h3>
      <label for="player">O teu nome</label>
      <input id="player" maxlength="24" placeholder="Ex.: Jamkuraobben" autocomplete="nickname">
      <label for="room">Nome da sala</label>
      <input id="room" maxlength="32" placeholder="Ex.: Partida de teste">
      <button class="primary" id="create">＋ Criar sala</button>
    </section>

    <section class="panel">
      <h3>Entrar com ID</h3>
      <label for="rid">Código da sala</label>
      <div class="joinrow">
        <div class="field"><input id="rid" maxlength="6" placeholder="Ex.: A0D157" autocapitalize="characters"></div>
        <button class="secondary" id="join">Entrar</button>
      </div>
    </section>

    <div class="rooms-head">
      <h3>Salas disponíveis</h3>
      <button class="refresh" id="refresh">↻ Atualizar</button>
    </div>
    <div id="rooms"><div class="empty">A carregar salas…</div></div>

    <footer>SalaNet · Protótipo de descoberta de salas.<br>Encontrar uma sala não cria, por si só, a ligação de jogo.</footer>
  </main>

<script>
const $ = (id) => document.getElementById(id);
function notice(message, error=false) {
  const el = $("notice");
  el.textContent = message;
  el.className = error ? "show error" : "show";
}
function playerName() { return $("player").value.trim(); }
async function request(url, options={}) {
  const response = await fetch(url, {
    headers: {"Content-Type":"application/json", ...(options.headers || {})},
    ...options
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || data.message || `Erro ${response.status}`);
  return data;
}
function normalizeRooms(data) {
  const list = data.rooms || data.quartos || [];
  return list.map(r => ({
    id:r.id, room:r.room ?? r.quarto ?? "Sala sem nome",
    host:r.host ?? "Anfitrião",
    players:r.players ?? r.jogadores ?? 0,
    capacity:r.capacity ?? r.capacidade ?? 2
  }));
}
function renderRooms(list) {
  const root = $("rooms");
  root.replaceChildren();
  if (!list.length) {
    const empty = document.createElement("div");
    empty.className = "empty";
    empty.textContent = "Ainda não há salas. Cria a primeira!";
    root.append(empty);
    return;
  }
  list.forEach(r => {
    const card = document.createElement("article");
    card.className = "room";
    const top = document.createElement("div"); top.className = "roomtop";
    const name = document.createElement("div"); name.className = "roomname"; name.textContent = r.room;
    const pill = document.createElement("span");
    const full = Number(r.players) >= Number(r.capacity);
    pill.className = "pill " + (full ? "full" : "open");
    pill.textContent = full ? "Cheia" : "Disponível";
    top.append(name,pill);
    const meta = document.createElement("div"); meta.className = "meta";
    meta.textContent = `${r.host} · ${r.players}/${r.capacity} jogadores`;
    const foot = document.createElement("div"); foot.className = "roomfoot";
    const id = document.createElement("span"); id.className = "roomid"; id.textContent = `ID ${r.id}`;
    const btn = document.createElement("button"); btn.className = "secondary";
    btn.textContent = full ? "Sala cheia" : "Entrar";
    btn.disabled = full;
    btn.addEventListener("click", () => joinRoom(r.id));
    foot.append(id,btn); card.append(top,meta,foot); root.append(card);
  });
}
async function loadRooms() {
  try {
    const data = await request("/rooms");
    renderRooms(normalizeRooms(data));
  } catch (e) {
    $("rooms").textContent = "Não foi possível carregar as salas. Tenta atualizar.";
    notice(e.message, true);
  }
}
async function createRoom() {
  const player = playerName(), room = $("room").value.trim();
  if (!player || !room) return notice("Preenche o teu nome e o nome da sala.", true);
  $("create").disabled = true;
  try {
    const data = await request("/rooms", {method:"POST", body:JSON.stringify({player,room})});
    $("rid").value = data.id;
    notice(`Sala criada! O teu código é ${data.id}.`);
    await loadRooms();
  } catch(e) { notice(e.message, true); }
  finally { $("create").disabled = false; }
}
async function joinRoom(id) {
  const player = playerName();
  if (!player) return notice("Escreve primeiro o teu nome no campo «O teu nome».", true);
  const code = (id || $("rid").value).trim().toUpperCase();
  if (!code) return notice("Introduz o código da sala.", true);
  $("join").disabled = true;
  try {
    await request(`/rooms/${encodeURIComponent(code)}/join`, {method:"POST", body:JSON.stringify({player})});
    notice(`Entraste na sala ${code}!`);
    $("rid").value = code;
    await loadRooms();
  } catch(e) { notice(e.message, true); }
  finally { $("join").disabled = false; }
}
$("create").addEventListener("click", createRoom);
$("join").addEventListener("click", () => joinRoom());
$("refresh").addEventListener("click", loadRooms);
loadRooms();
setInterval(loadRooms, 15000);
</script>
</body>
</html>
