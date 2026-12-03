const picker = document.querySelector("#board-game");
const rankings = document.querySelector("#rankings");
const status = document.querySelector("#board-status");
import { boards } from "./boards.js";
for (const [id, [label]] of Object.entries(boards)) picker.add(new Option(label, id));
picker.value = "minesweeper";
let latest = 0;

async function refresh() {
  const id = ++latest;
  const game = picker.value;
  rankings.replaceChildren();
  status.textContent = "Loading scores…";
  try {
    const response = await fetch("/api/scores?game=" + game);
    if (!response.ok) throw new Error();
    const rows = await response.json();
    if (id !== latest) return;
    for (const { player, score } of rows) {
      const row = document.createElement("li");
      row.textContent = player + " — " + score.toLocaleString() + (" " + boards[game][1]);
      rankings.append(row);
    }
    status.textContent = rows.length ? "Top scores by arcade name" : "No scores yet.";
  } catch {
    if (id === latest) status.textContent = "Couldn’t load scores. Select Refresh to retry.";
  }
}

picker.addEventListener("change", refresh);
document.querySelector("#refresh").addEventListener("click", refresh);
refresh();
