export const boards = {
  minesweeper: ["Minesweeper", "seconds", true],
  snake: ["Snake", "points", false],
  tetris: ["Tetris", "points", false],
  "2048": ["2048", "points", false],
  connect4: ["Connect Four · wins against CPU", "moves", true]
};
for (const difficulty of ["easy", "medium", "hard"]) {
  boards["sudoku-" + difficulty] = ["Sudoku · " + difficulty, "seconds", true];
  for (const lives of [1, 2, 3]) {
    boards[`breakout-${difficulty}-${lives}`] = [
      `Breakout · ${difficulty} · ${lives} starting ${lives === 1 ? "life" : "lives"}`, "points", false
    ];
  }
}
