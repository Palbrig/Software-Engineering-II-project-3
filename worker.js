import { boards } from "./public/js/boards.js";
function reply(data, status = 200) {
  return Response.json(data, { status, headers: { "Cache-Control": "no-store" } });
}
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname !== "/api/scores") return env.ASSETS.fetch(request);
    const game = url.searchParams.get("game");
    if (!Object.hasOwn(boards, game)) return reply({ error: "Unknown game." }, 400);
    const direction = boards[game][2] ? "ASC" : "DESC";
    try {
      if (request.method === "GET") {
        const { results } = await env.DB.prepare(
          `SELECT player, score FROM scores WHERE game = ? ORDER BY score ${direction}, player LIMIT 10`
        ).bind(game).all();
        return reply(results);
      }
      if (request.method !== "POST") return reply({ error: "Unsupported method." }, 405);
      const body = await request.json().catch(() => null);
      const player = typeof body?.player === "string" ? body.player.trim() : "";
      const score = body?.score;
      if (!/^[a-z0-9 _-]{1,24}$/i.test(player) || !Number.isSafeInteger(score) || score < (direction === "ASC" ? 1 : 0)) {
        return reply({ error: "Use a 1–24 character arcade name and a valid whole-number score." }, 400);
      }
      const better = direction === "ASC" ? "<" : ">";
      await env.DB.prepare(
        `INSERT INTO scores(game, player, score) VALUES (?, ?, ?)
         ON CONFLICT(game, player) DO UPDATE SET score = excluded.score
         WHERE excluded.score ${better} scores.score`
      ).bind(game, player, score).run();
      return reply({ ok: true });
    } catch (error) {
      console.error("Leaderboard database request failed", error);
      return reply({ error: "Leaderboard unavailable. Try again later." }, 503);
    }
  }
};
