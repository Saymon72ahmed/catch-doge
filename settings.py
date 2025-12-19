import numpy as np

# Game window settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60

# Player settings
PLAYER_SPEED = 5.0
PLAYER_RADIUS = 15
PLAYER_COLOR = (0, 255, 0)  # Green

# Chaser settings
CHASER_SPEED_BASE = 4.0  # Base speed that gets multiplied
CHASER_RADIUS = 20
CHASER_COLOR = (255, 0, 0)  # Red

# Default AI parameters
DEFAULT_AI_PARAMS = {
    'speed_multiplier': 1.1,    # 1.1x player speed
    'reaction_delay': 0.5,      # 0.5 seconds delay
    'prediction_horizon': 0.3,  # 0.3 seconds prediction
    'noise_level': 0.2          # 20% noise
}

# Difficulty presets
DIFFICULTY_PRESETS = {
    'easy': {
        'speed_multiplier': 0.9,
        'reaction_delay': 0.7,
        'prediction_horizon': 0.1,
        'noise_level': 0.4
    },
    'medium': {
        'speed_multiplier': 1.2,
        'reaction_delay': 0.4,
        'prediction_horizon': 0.3,
        'noise_level': 0.2
    },
    'hard': {
        'speed_multiplier': 1.5,
        'reaction_delay': 0.2,
        'prediction_horizon': 0.5,
        'noise_level': 0.1
    }
}

# UI settings
UI_FONT_SIZE = 24
UI_TEXT_COLOR = (255, 255, 255)  # White
UI_BG_COLOR = (50, 50, 50, 200)  # Semi-transparent dark gray

# Game states
GAME_STATE_MENU = 0
GAME_STATE_PLAYING = 1
GAME_STATE_GAME_OVER = 2

# Current game settings
current_params = DEFAULT_AI_PARAMS.copy()
current_difficulty = 'medium'
game_state = GAME_STATE_MENU