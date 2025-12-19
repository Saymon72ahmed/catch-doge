# Catch-and-Dodge Game

A 2D game where the player dodges an AI-controlled chaser. The AI has adjustable parameters to make it challenging but beatable.

## Features
- Player movement with WASD/arrow keys
- AI chaser with adjustable parameters:
  - Speed multiplier
  - Reaction delay
  - Prediction horizon
  - Noise/error level
- Collision detection
- Survival time scoring
- Simple parameter UI

## Technologies
- Python 3.9+
- Pygame
- NumPy
- (Optional) PyTorch

## Setup
1. Create virtual environment: `python -m venv venv`
2. Activate environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the game: `python main.py`

## Controls
- Movement: WASD or Arrow keys
- Parameter adjustment: Use arrow keys and Enter in the menu
- Restart: Press R after game over
- Quit: Press ESC or close window