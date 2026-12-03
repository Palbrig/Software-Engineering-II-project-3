CREATE TABLE scores (
  game TEXT NOT NULL,
  player TEXT COLLATE NOCASE NOT NULL,
  score INTEGER NOT NULL CHECK(score >= 0),
  PRIMARY KEY(game, player)
);
CREATE INDEX ranked_scores ON scores(game, score, player);
