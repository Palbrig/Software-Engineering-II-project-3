// Add one entry per game. Use the same id for its folder in public/builds/.
export const games = [
  {
    id: "minesweeper",
    title: "Minesweeper",
    description: "Use numbered clues to uncover safe tiles without hitting a mine.",
    goal: "Reveal every safe tile.",
    controls: "Click to reveal a tile. Right-click to mark a suspected mine.",
    rules: "A number counts the mines in the eight surrounding positions. Revealing a mine ends the game."
  },
  {
    id: "snake",
    title: "Snake",
    description: "Guide the snake around the grid, collect food, and grow without crashing.",
    goal: "Eat as much food as possible and achieve the highest score.",
    controls: "Use the Arrow Keys or WASD to move. Press P to pause and resume.",
    rules: "Collect yellow food to grow and increase your score. Avoid hitting the walls or your own body. The game gradually speeds up as your score increases."
  },
  {
    id: "connect4",
    title: "Connect Four",
    description: "A two-player game where you race to connect four of your discs in a row.",
    goal: "Drop discs to build toward a line of four while blocking your opponent.",
    controls: "Click a column to drop a disc, or use the Left/Right arrow keys (or A/D) to move and Space or Enter to drop.",
    rules: "Players take turns dropping one disc at a time. The first player to line up four of their own discs horizontally, vertically, or diagonally wins."
  },
  {
    id: "tetris",
    title: "Tetris",
    description: "Make full lines of tiles with the falling blocks to clear lines and rack up a high score.",
    goal: "Clear as many lines as you can to try and get the highest score.",
    controls: "Use the left and right arrow keys to move the falling blocks. Use up to rotate them and down to make them fall faster for more points.",
    rules: "Clear the board by filling all of a row's tiles. The pieces fall faster as your score goes higher."
  },
  {
    id: "sudoku",
    title: "Sudoku",
    description: "A Sudoku puzzle game with three difficulty levels: Easy, Medium, and Hard. Players can generate new puzzles and check their answers.",
    goal: "Complete the 9x9 Sudoku grid by filling in the missing numbers correctly.",
    controls: "Select a difficulty level, click an empty cell, and enter a number from 1 to 9. Use the New Game button to start another puzzle and the Check Answer button to check your solution.",
    rules: "Fill every row, column, and 3x3 box with the numbers 1 through 9 without repeating any number. The puzzle is complete when all cells are filled correctly."
  },
  {
    id: "breakout",
    title: "Breakout",
    description: "Destroy every brick with three difficulty modes and customizable starting lives.",
    goal: "Clear every brick before you run out of lives.",
    controls: "Choose Easy, Medium, or Hard and 1-3 starting lives. Use Left/Right or A/D to move, Space or click to launch, P to pause, R to restart, and M to return to the menu.",
    rules: "Bounce the ball with the paddle and destroy bricks to score points. Missing the ball costs one heart. Clear every brick to win.",
    scoring: "Bricks award points based on their row. Higher bricks are worth more points, and clearing all bricks wins the game."
  },
  {
    id: "2048",
    title: "2048",
    description: "A sliding-tile puzzle on a 4x4 grid. Slide numbered tiles around the board, and when two tiles with the same number touch, they merge into one tile with double the value.",
    goal: "Merge tiles until you make the 2048 tile. After you win, you can keep playing for a higher score until the board fills up and no moves are left.",
    controls: "Arrow keys or WASD to slide the tiles. On touch screens or with a mouse, swipe or drag in a direction. U (or Backspace / Z) undoes your last move, and N or the New Game button starts over. After reaching 2048, press Enter, Space or click to keep going.",
    rules: "Each move slides every tile as far as it can go in the chosen direction. Two tiles with the same number merge when they collide, and a tile can only merge once per move. After every move that changes the board, a new tile (2, or sometimes 4) appears in a random empty cell. The game ends when the board is full and no two neighboring tiles match.",
    scoring: "Each merge adds the new tile's value to your score (for example, merging two 64s into a 128 earns 128 points). Your best score is saved in the browser and shown next to your current score."
  },
  {
   id: "blackjack",
   title:"BlackJack",
   description: "A simple card game where you and the dealer try to draw a hand worth as close to 21 as possible without going above.",
   goal: "Place your bets and see how much money you can acumulate.",
   controls: "Use the onscreen buttons, 'hit' makes you draw a card and 'stand' passes your turn over to the dealer, letting them play their hand.",
   scoring: "Your money is your score, hands you lose subtract your bet from your score while hands you win add said bet to your score."
}
];
