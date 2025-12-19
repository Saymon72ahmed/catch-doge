import numpy as np
import random
import pygame  # ← REQUIRED for draw() method
from settings import CHASER_SPEED_BASE
from utils import normalize_vector, predict_position, add_noise_to_direction, draw_circle
from settings import CHASER_COLOR

class ChaserAI:
    def __init__(self, position=None, ai_params=None):
        """
        Initialize AI chaser.
        
        Args:
            position: Initial position (x, y). If None, starts at top-left corner.
            ai_params: Dictionary of AI parameters. If None, uses default from settings.
        """
        from settings import WINDOW_WIDTH, WINDOW_HEIGHT
        
        if position is None:
            position = (50, 50)  # Default to top-left corner
        
        self.position = np.array(position, dtype=float)
        self.target_position = np.array(position, dtype=float)
        self.velocity = np.array([0.0, 0.0])
        self.base_speed = CHASER_SPEED_BASE
        self.radius = 20
        
        # AI parameters
        if ai_params is None:
            from settings import DEFAULT_AI_PARAMS
            self.ai_params = DEFAULT_AI_PARAMS.copy()
        else:
            self.ai_params = ai_params.copy()
        
        # Reaction delay timing
        self.last_update_time = 0
        self.current_reaction_delay = 0
        
        # For velocity prediction tracking
        self.player_last_position = None
        self.player_velocity = np.array([0.0, 0.0])
    
    def update_ai_params(self, new_params):
        """Update AI parameters."""
        self.ai_params.update(new_params)
    
    def calculate_target_position(self, player_position, player_velocity, current_time):
        """
        Calculate where the chaser should move to intercept the player.
        
        Args:
            player_position: Current player position (np.array or tuple)
            player_velocity: Current player velocity (np.array)
            current_time: Current game time in seconds
            
        Returns:
            Target position for the chaser (np.array)
        """
        time_since_last_update = current_time - self.last_update_time
        
        if time_since_last_update >= self.current_reaction_delay:
            # Update reaction delay with small randomness
            base_delay = self.ai_params['reaction_delay']
            random_factor = random.uniform(0.8, 1.2)
            self.current_reaction_delay = base_delay * random_factor
            
            # Predict player position using velocity
            prediction_horizon = self.ai_params['prediction_horizon']
            if prediction_horizon > 0 and np.linalg.norm(player_velocity) > 0.1:
                predicted_pos = predict_position(player_position, player_velocity, prediction_horizon)
            else:
                predicted_pos = np.array(player_position)
            
            # Add noise to prediction
            if self.ai_params['noise_level'] > 0:
                noise_amplitude = 100 * self.ai_params['noise_level']  # pixels
                noise_offset = np.random.uniform(-noise_amplitude, noise_amplitude, 2)
                predicted_pos = predicted_pos + noise_offset
            
            self.target_position = predicted_pos
            self.last_update_time = current_time
        
        return self.target_position
    
    def update(self, player_position, player_velocity, current_time, dt):
        """
        Update chaser position based on AI logic.
        
        Args:
            player_position: Current player position
            player_velocity: Current player velocity
            current_time: Current game time in seconds
            dt: Time delta since last frame
        """
        target_pos = self.calculate_target_position(player_position, player_velocity, current_time)
        
        direction = target_pos - self.position
        distance = np.linalg.norm(direction)
        
        if distance < 1.0:
            self.velocity = np.array([0.0, 0.0])
            return
        
        direction = normalize_vector(direction)
        
        # Apply noise to direction
        if self.ai_params['noise_level'] > 0:
            direction = add_noise_to_direction(direction, self.ai_params['noise_level'])
        
        # Compute speed
        speed = self.base_speed * self.ai_params['speed_multiplier']
        self.velocity = direction * speed
        
        # Update position
        self.position += self.velocity * dt
        self.constrain_to_bounds()
    
    def constrain_to_bounds(self):
        """Keep chaser within the game window bounds — bounce on walls."""
        from settings import WINDOW_WIDTH, WINDOW_HEIGHT
        
        radius = self.radius
        
        # Left wall
        if self.position[0] - radius < 0:
            self.position[0] = radius
            self.velocity[0] = abs(self.velocity[0])
        # Right wall
        if self.position[0] + radius > WINDOW_WIDTH:
            self.position[0] = WINDOW_WIDTH - radius
            self.velocity[0] = -abs(self.velocity[0])
        # Top wall
        if self.position[1] - radius < 0:
            self.position[1] = radius
            self.velocity[1] = abs(self.velocity[1])
        # Bottom wall
        if self.position[1] + radius > WINDOW_HEIGHT:
            self.position[1] = WINDOW_HEIGHT - radius
            self.velocity[1] = -abs(self.velocity[1])
    
    def draw(self, surface):
        """Draw the chaser on the given surface using only utils and pygame (imported)."""
        # Main body
        draw_circle(surface, CHASER_COLOR, self.position, self.radius)
        
        # Eyes (only if moving)
        if np.linalg.norm(self.velocity) > 0.1:
            direction = self.velocity / np.linalg.norm(self.velocity)
            left_eye_pos = self.position + np.array([-5, -5]) + direction * 5
            right_eye_pos = self.position + np.array([5, -5]) + direction * 5
            
            # Use draw_circle (already imported) — no raw pygame.draw needed anymore
            draw_circle(surface, (255, 255, 255), left_eye_pos, 4)  # white sclera
            draw_circle(surface, (255, 255, 255), right_eye_pos, 4)
            draw_circle(surface, (0, 0, 0), left_eye_pos, 2)       # black pupil
            draw_circle(surface, (0, 0, 0), right_eye_pos, 2)