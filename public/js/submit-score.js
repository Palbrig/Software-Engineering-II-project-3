export async function submitScore(game, player, score) {
  const response = await fetch("/api/scores?game=" + encodeURIComponent(game), {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ player, score })
  });
  if (!response.ok) {
    const detail = await response.json().catch(() => ({}));
    throw new Error(detail.error || "Could not save score.");
  }
}
