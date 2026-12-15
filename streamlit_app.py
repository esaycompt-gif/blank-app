import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="NEON RUNNER - 15 Niveaux", layout="centered")
st.title("🎮 NEON RUNNER : Le Labyrinthe")

# Le jeu graphique en HTML/JS/Canvas
game_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body { margin: 0; background: #0a0a12; display: flex; flex-direction: column; align-items: center; font-family: monospace; color: white; }
  canvas { border: 2px solid #00ffcc; border-radius: 10px; box-shadow: 0 0 20px #00ffcc55; background: #05050a; max-width: 100%; touch-action: none; }
  #hud { margin: 10px; font-size: 18px; display: flex; gap: 20px; }
  #controls { display: flex; gap: 15px; margin-bottom: 10px; }
  button { padding: 15px 25px; font-size: 18px; background: #00ffcc22; color: #00ffcc; border: 2px solid #00ffcc; border-radius: 8px; cursor: pointer; }
  button:active { background: #00ffcc; color: black; }
</style>
</head>
<body>

<div id="hud">
  <span>Niveau: <b id="level">1</b>/15</span>
  <span>Vies: <b id="lives">❤️❤️❤️</b></span>
  <span>Score: <b id="score">0</b></span>
</div>

<canvas id="game" width="320" height="480"></canvas>

<div id="controls">
  <button onclick="move(-1,0)">◀</button>
  <button onclick="move(0,-1)">▲</button>
  <button onclick="move(0,1)">▼</button>
  <button onclick="move(1,0)">▶</button>
</div>

<script>
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

let level = 1;
let lives = 3;
let score = 0;
let player = { x: 30, y: 30, r: 12 };
let goal = { x: 270, y: 420, r: 15 };
let enemies = [];
let keys = {};

// Génération de 15 niveaux avec des ennemis mobiles
function initLevel(lvl) {
  player.x = 30; player.y = 30;
  enemies = [];
  let speed = 0.5 + (lvl * 0.2);
  let count = 1 + Math.floor(lvl / 2);
  
  // Position cible aléatoire
  goal.x = 50 + Math.random() * 220;
  goal.y = 80 + Math.random() * 350;

  // Création des ennemis (boules rouges mobiles)
  for (let i = 0; i < count; i++) {
    enemies.push({
      x: 80 + Math.random() * 180,
      y: 80 + Math.random() * 300,
      r: 10 + Math.random() * 8,
      vx: (Math.random() - 0.5) * speed * 4,
      vy: (Math.random() - 0.5) * speed * 4
    });
  }
  updateHUD();
}

function updateHUD() {
  document.getElementById("level").innerText = level;
  document.getElementById("score").innerText = score;
  document.getElementById("lives").innerText = "❤️".repeat(lives);
}

function move(dx, dy) {
  player.x += dx * 35;
  player.y += dy * 35;
  checkCollisions();
}

// Contrôles clavier
window.addEventListener("keydown", e => {
  if (e.key === "ArrowLeft") move(-1, 0);
  if (e.key === "ArrowRight") move(1, 0);
  if (e.key === "ArrowUp") move(0, -1);
  if (e.key === "ArrowDown") move(0, 1);
});

// Collisions
function checkCollisions() {
  // Bords
  player.x = Math.max(15, Math.min(canvas.width - 15, player.x));
  player.y = Math.max(15, Math.min(canvas.height - 15, player.y));

  // Ennemis
  for (let e of enemies) {
    let dist = Math.hypot(player.x - e.x, player.y - e.y);
    if (dist < player.r + e.r) {
      lives--;
      if (lives <= 0) {
        alert("💀 GAME OVER ! Score final : " + score);
        level = 1; lives = 3; score = 0;
      } else {
        player.x = 30; player.y = 30;
      }
      initLevel(level);
      return;
    }
  }

  // Objectif
  let distGoal = Math.hypot(player.x - goal.x, player.y - goal.y);
  if (distGoal < player.r + goal.r) {
    score += 100 * level;
    level++;
    if (level > 15) {
      alert("🏆 FÉLICITATIONS ! Vous avez terminé les 15 niveaux ! Score : " + score);
      level = 1; lives = 3; score = 0;
    }
    initLevel(level);
  }
}

// Boucle de jeu graphique
function update() {
  for (let e of enemies) {
    e.x += e.vx; e.y += e.vy;
    if (e.x < e.r || e.x > canvas.width - e.r) e.vx *= -1;
    if (e.y < e.r || e.y > canvas.height - e.r) e.vy *= -1;
  }

  // Dessin
  ctx.fillStyle = "#05050a";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Grille néon
  ctx.strokeStyle = "#1a1a2e";
  ctx.lineWidth = 1;
  for(let i=0; i<canvas.width; i+=32) { ctx.beginPath(); ctx.moveTo(i,0); ctx.lineTo(i,canvas.height); ctx.stroke(); }
  for(let j=0; j<canvas.height; j+=32) { ctx.beginPath(); ctx.moveTo(0,j); ctx.lineTo(canvas.width,j); ctx.stroke(); }

  // Objectif (Portail vert)
  ctx.beginPath();
  ctx.arc(goal.x, goal.y, goal.r, 0, Math.PI*2);
  ctx.fillStyle = "#00ff88";
  ctx.shadowColor = "#00ff88";
  ctx.shadowBlur = 20;
  ctx.fill();

  // Ennemis (Rouge)
  ctx.shadowColor = "#ff0055";
  for (let e of enemies) {
    ctx.beginPath();
    ctx.arc(e.x, e.y, e.r, 0, Math.PI*2);
    ctx.fillStyle = "#ff0055";
    ctx.fill();
  }

  // Joueur (Cyan)
  ctx.beginPath();
  ctx.arc(player.x, player.y, player.r, 0, Math.PI*2);
  ctx.fillStyle = "#00ffcc";
  ctx.shadowColor = "#00ffcc";
  ctx.fill();
  ctx.shadowBlur = 0;

  requestAnimationFrame(update);
}

initLevel(1);
update();
</script>
</body>
</html>
"""

components.html(game_html, height=720, scrolling=False)
