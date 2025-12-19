import pygame
import numpy as np
import sys
import time
from settings import *
from player import Player
from chaser_ai import ChaserAI
from scoreboard import Scoreboard
from utils import draw_text, check_collision

def initialize_game():
    """Initialize pygame and game window."""
    pygame.init()
    pygame.display.set_caption("Catch-and-Dodge")
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    clock = pygame.time.Clock()
    return screen, clock

def draw_menu(screen, scoreboard, selected_option=0, param_values=None):
    """Draw the main menu screen."""
    screen.fill((30, 30, 30))
    
    # Title
    draw_text(screen, "CATCH-AND-DODGE", (WINDOW_WIDTH//2 - 150, 50), 48, (255, 200, 0))
    
    # Best score
    best_time_text = f"Best Time: {scoreboard.get_formatted_time(scoreboard.best_time)}"
    draw_text(screen, best_time_text, (WINDOW_WIDTH//2 - 100, 120), 28, (200, 255, 200))
    
    if scoreboard.best_time > 0:
        params_text = f"Best Settings: Speed={scoreboard.best_params.get('speed_multiplier', 1.0):.1f}, " \
                     f"Delay={scoreboard.best_params.get('reaction_delay', 0.5):.1f}s, " \
                     f"Predict={scoreboard.best_params.get('prediction_horizon', 0.3):.1f}s"
        draw_text(screen, params_text, (WINDOW_WIDTH//2 - 250, 160), 20, (200, 200, 255))
    
    # Menu options
    menu_options = [
        "Start Game (Medium Difficulty)",
        "Adjust Parameters",
        "Easy Difficulty",
        "Hard Difficulty",
        "Quit Game"
    ]
    
    for i, option in enumerate(menu_options):
        color = (255, 255, 0) if i == selected_option else (200, 200, 200)
        draw_text(screen, option, (WINDOW_WIDTH//2 - 150, 250 + i * 50), 28, color)
    
    # Instructions
    draw_text(screen, "Use UP/DOWN arrows to select, ENTER to confirm", 
              (WINDOW_WIDTH//2 - 200, WINDOW_HEIGHT - 60), 20, (150, 150, 150))
    
    pygame.display.flip()

def draw_parameter_menu(screen, params, selected_param=0):
    """Draw parameter adjustment menu."""
    screen.fill((30, 30, 30))
    
    draw_text(screen, "ADJUST AI PARAMETERS", (WINDOW_WIDTH//2 - 150, 50), 40, (255, 200, 0))
    
    param_names = [
        "Speed Multiplier (1.0 = player speed)",
        "Reaction Delay (seconds)",
        "Prediction Horizon (seconds)",
        "Noise Level (0-1)"
    ]
    
    param_ranges = [
        (0.5, 2.0),  # speed_multiplier
        (0.0, 2.0),  # reaction_delay
        (0.0, 1.0),  # prediction_horizon
        (0.0, 1.0)   # noise_level
    ]
    
    param_keys = ['speed_multiplier', 'reaction_delay', 'prediction_horizon', 'noise_level']
    
    for i, (name, (min_val, max_val)) in enumerate(zip(param_names, param_ranges)):
        key = param_keys[i]
        current_val = params[key]
        
        color = (255, 255, 0) if i == selected_param else (200, 200, 200)
        
        # Parameter name
        draw_text(screen, name, (50, 150 + i * 80), 24, color)
        
        # Current value
        val_text = f"{current_val:.2f}"
        draw_text(screen, val_text, (WINDOW_WIDTH - 150, 150 + i * 80), 24, color)
        
        # Range indicators
        draw_text(screen, f"Min: {min_val:.1f}", (50, 180 + i * 80), 18, (150, 150, 150))
        draw_text(screen, f"Max: {max_val:.1f}", (WINDOW_WIDTH - 150, 180 + i * 80), 18, (150, 150, 150))
    
    # Instructions
    draw_text(screen, "UP/DOWN: Select parameter", (50, WINDOW_HEIGHT - 100), 20, (200, 200, 200))
    draw_text(screen, "LEFT/RIGHT: Adjust value", (50, WINDOW_HEIGHT - 70), 20, (200, 200, 200))
    draw_text(screen, "ENTER: Start game", (50, WINDOW_HEIGHT - 40), 20, (200, 200, 200))
    draw_text(screen, "ESC: Back to main menu", (50, WINDOW_HEIGHT - 10), 20, (200, 200, 200))
    
    pygame.display.flip()

def draw_game_over(screen, survival_time, scoreboard):
    """Draw game over screen."""
    screen.fill((30, 30, 30))
    
    draw_text(screen, "GAME OVER", (WINDOW_WIDTH//2 - 100, 100), 48, (255, 100, 100))
    
    time_text = f"Survived: {scoreboard.get_formatted_time(survival_time)}"
    draw_text(screen, time_text, (WINDOW_WIDTH//2 - 150, 200), 36, (255, 255, 255))
    
    best_time_text = f"Best Time: {scoreboard.get_formatted_time(scoreboard.best_time)}"
    draw_text(screen, best_time_text, (WINDOW_WIDTH//2 - 150, 260), 28, (200, 255, 200))
    
    draw_text(screen, "Press R to Restart", (WINDOW_WIDTH//2 - 100, 350), 28, (200, 200, 255))
    draw_text(screen, "Press M for Main Menu", (WINDOW_WIDTH//2 - 120, 400), 28, (200, 200, 255))
    draw_text(screen, "Press ESC to Quit", (WINDOW_WIDTH//2 - 100, 450), 28, (200, 200, 255))
    
    pygame.display.flip()

def draw_game(screen, player, chaser, scoreboard, show_debug=False):
    """Draw the game screen."""
    screen.fill((40, 40, 60))
    
    # Draw grid for better visibility (optional)
    grid_color = (50, 50, 70)
    grid_size = 50
    for x in range(0, WINDOW_WIDTH, grid_size):
        pygame.draw.line(screen, grid_color, (x, 0), (x, WINDOW_HEIGHT), 1)
    for y in range(0, WINDOW_HEIGHT, grid_size):
        pygame.draw.line(screen, grid_color, (0, y), (WINDOW_WIDTH, y), 1)
    
    # Draw player and chaser
    player.draw(screen)
    chaser.draw(screen)
    
    # Draw UI overlay
    ui_surface = pygame.Surface((WINDOW_WIDTH, 60), pygame.SRCALPHA)
    ui_surface.fill(UI_BG_COLOR)
    screen.blit(ui_surface, (0, 0))
    
    # Draw timer
    time_text = f"Time: {scoreboard.get_formatted_time()}"
    draw_text(screen, time_text, (20, 20), 28, UI_TEXT_COLOR)
    
    # Draw speed indicator
    speed_text = f"Chaser Speed: {chaser.ai_params['speed_multiplier']:.1f}x"
    draw_text(screen, speed_text, (WINDOW_WIDTH - 250, 20), 24, UI_TEXT_COLOR)
    
    if show_debug:
        # Debug information
        debug_text = f"Distance: {np.linalg.norm(player.position - chaser.position):.1f}"
        draw_text(screen, debug_text, (20, WINDOW_HEIGHT - 30), 20, (200, 200, 200))
    
    pygame.display.flip()

def handle_parameter_adjustment(params, selected_param, direction):
    """Adjust parameter values based on user input."""
    param_keys = ['speed_multiplier', 'reaction_delay', 'prediction_horizon', 'noise_level']
    param_ranges = [
        (0.5, 2.0),  # speed_multiplier
        (0.0, 2.0),  # reaction_delay
        (0.0, 1.0),  # prediction_horizon
        (0.0, 1.0)   # noise_level
    ]
    
    key = param_keys[selected_param]
    min_val, max_val = param_ranges[selected_param]
    
    # Adjust value based on direction (1 for right/increase, -1 for left/decrease)
    step_size = {
        'speed_multiplier': 0.1,
        'reaction_delay': 0.1,
        'prediction_horizon': 0.1,
        'noise_level': 0.1
    }[key]
    
    new_value = params[key] + direction * step_size
    new_value = max(min_val, min(max_val, new_value))
    params[key] = round(new_value, 2)
    
    return params

def main():
    # Initialize game
    screen, clock = initialize_game()
    scoreboard = Scoreboard()
    
    # Game state variables
    game_state = GAME_STATE_MENU
    selected_menu_option = 0
    selected_param = 0
    current_params = DEFAULT_AI_PARAMS.copy()
    
    # Game objects (will be initialized when game starts)
    player = None
    chaser = None
    
    # Timing variables
    last_time = time.time()
    accumulated_time = 0
    
    running = True
    
    while running:
        current_time = time.time()
        dt = current_time - last_time
        last_time = current_time
        
        # Cap delta time to prevent huge jumps
        dt = min(dt, 0.1)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.KEYDOWN:
                if game_state == GAME_STATE_MENU:
                    if event.key == pygame.K_UP:
                        selected_menu_option = (selected_menu_option - 1) % 5
                    elif event.key == pygame.K_DOWN:
                        selected_menu_option = (selected_menu_option + 1) % 5
                    elif event.key == pygame.K_RETURN:
                        if selected_menu_option == 0:  # Start Game (Medium)
                            current_params = DIFFICULTY_PRESETS['medium'].copy()
                            game_state = GAME_STATE_PLAYING
                            player = Player()
                            chaser = ChaserAI(ai_params=current_params)
                            scoreboard.start_game()
                        elif selected_menu_option == 1:  # Adjust Parameters
                            game_state = 20  # Parameter menu state
                        elif selected_menu_option == 2:  # Easy Difficulty
                            current_params = DIFFICULTY_PRESETS['easy'].copy()
                            game_state = GAME_STATE_PLAYING
                            player = Player()
                            chaser = ChaserAI(ai_params=current_params)
                            scoreboard.start_game()
                        elif selected_menu_option == 3:  # Hard Difficulty
                            current_params = DIFFICULTY_PRESETS['hard'].copy()
                            game_state = GAME_STATE_PLAYING
                            player = Player()
                            chaser = ChaserAI(ai_params=current_params)
                            scoreboard.start_game()
                        elif selected_menu_option == 4:  # Quit Game
                            running = False
                
                elif game_state == 20:  # Parameter menu
                    if event.key == pygame.K_UP:
                        selected_param = (selected_param - 1) % 4
                    elif event.key == pygame.K_DOWN:
                        selected_param = (selected_param + 1) % 4
                    elif event.key == pygame.K_LEFT:
                        current_params = handle_parameter_adjustment(current_params, selected_param, -1)
                    elif event.key == pygame.K_RIGHT:
                        current_params = handle_parameter_adjustment(current_params, selected_param, 1)
                    elif event.key == pygame.K_RETURN:
                        game_state = GAME_STATE_PLAYING
                        player = Player()
                        chaser = ChaserAI(ai_params=current_params)
                        scoreboard.start_game()
                    elif event.key == pygame.K_ESCAPE:
                        game_state = GAME_STATE_MENU
                
                elif game_state == GAME_STATE_PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        game_state = GAME_STATE_MENU
                
                elif game_state == GAME_STATE_GAME_OVER:
                    if event.key == pygame.K_r:  # Restart with same settings
                        game_state = GAME_STATE_PLAYING
                        player = Player()
                        chaser = ChaserAI(ai_params=current_params)
                        scoreboard.start_game()
                    elif event.key == pygame.K_m:  # Main menu
                        game_state = GAME_STATE_MENU
                    elif event.key == pygame.K_ESCAPE:
                        running = False
        
        keys_pressed = pygame.key.get_pressed()
        
        if game_state == GAME_STATE_MENU:
            draw_menu(screen, scoreboard, selected_menu_option)
        
        elif game_state == 20:  # Parameter menu
            draw_parameter_menu(screen, current_params, selected_param)
        
        elif game_state == GAME_STATE_PLAYING:
            # Update game objects
            player.update(keys_pressed, dt)
            chaser.update(player.position, player.get_velocity(), scoreboard.current_time, dt)
            scoreboard.update()
            
            # Check for collision
            if check_collision(player.position, player.radius, chaser.position, chaser.radius):
                survival_time = scoreboard.end_game(current_params)
                game_state = GAME_STATE_GAME_OVER
            
            draw_game(screen, player, chaser, scoreboard)
        
        elif game_state == GAME_STATE_GAME_OVER:
            draw_game_over(screen, scoreboard.current_time, scoreboard)
        
        # Cap framerate
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()