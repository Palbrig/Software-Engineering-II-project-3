# Breakout - EECS 581 Project 3

## Included files

- main.py - starts the game
- game.py - gameplay, collisions, score, lives, win/loss
- menu.py - difficulty and life selection
- ui.py - fonts, buttons, hearts, overlays
- settings.py - constants and difficulty values
- requirements.txt - Python dependency

## Features

- Easy / Medium / Hard
- Different ball speed, paddle width, brick rows per difficulty
- Choose 1, 2, or 3 lives
- Heart life display
- Score system
- Increasing ball speed
- Pause
- Restart
- Return to menu
- Keyboard + mouse controls
- Win and game-over screens

## Desktop run

From inside the `breakout` folder:

```powershell
python -m pip install -r requirements.txt
python main.py
```

## Web build

From inside the `breakout` folder:

```powershell
python -m pip install pygbag
python -m pygbag --build .
```

Generated files:

```text
build\web\
```

Copy everything inside `build\web\` into:

```text
public\builds\breakout\
```
