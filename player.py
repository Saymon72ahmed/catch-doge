import numpy as np
import pygame
from settings import PLAYER_SPEED, PLAYER_RADIUS

class Player:
    def __init__(self, position=None):
        """
        Initialize player at center of screen if no position is given.
        """
        if position is None:
            # Default to center of screen
            from settings import WINDOW_WIDTH, WINDOW_HEIGHT
            position = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        
        self.position = np.array(position, dtype=float)
        self.velocity = np.array([0.0, 0.0])
        self.speed = PLAYER_SPEED
        self.radius = PLAYER_RADIUS
        self.last_position = self.position.copy()
    
    def update(self, keys_pressed, dt):
        """
        Update player position based on keyboard input.
        
        Args:
            keys_pressed: Dictionary of pressed keys from pygame.key.get_pressed()
            dt: Time delta since last frame (for frame-independent movement)
        """
        # Store last position for velocity calculation
        self.last_position = self.position.copy()
        
        # Reset velocity
        self.velocity = np.array([0.0, 0.0])
        
        # Check for movement keys (WASD and Arrow keys)
        if keys_pressed[pygame.K_w] or keys_pressed[pygame.K_UP]:
            self.velocity[1] = -1
        if keys_pressed[pygame.K_s] or keys_pressed[pygame.K_DOWN]:
            self.velocity[1] = 1
        if keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]:
            self.velocity[0] = -1
        if keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]:
            self.velocity[0] = 1
        
        # Normalize diagonal movement to prevent faster diagonal speed
        if np.linalg.norm(self.velocity) > 0:
            self.velocity = self.velocity / np.linalg.norm(self.velocity) * self.speed
        
        # Update position
        self.position += self.velocity * dt
        
        # Keep player within bounds
        self.constrain_to_bounds()
        
        # Calculate actual velocity based on movement
        actual_velocity = (self.position - self.last_position) / dt if dt > 0 else np.array([0.0, 0.0])
        self.velocity = actual_velocity
    
    def constrain_to_bounds(self):
        """Keep player within the game window bounds."""
        from settings import WINDOW_WIDTH, WINDOW_HEIGHT
        
        # Left bound
        if self.position[0] - self.radius < 0:
            self.position[0] = self.radius
        # Right bound
        if self.position[0] + self.radius > WINDOW_WIDTH:
            self.position[0] = WINDOW_WIDTH - self.radius
        # Top bound
        if self.position[1] - self.radius < 0:
            self.position[1] = self.radius
        # Bottom bound
        if self.position[1] + self.radius > WINDOW_HEIGHT:
            self.position[1] = WINDOW_HEIGHT - self.radius
    
    def get_velocity(self):
        """Get current velocity vector."""
        return self.velocity.copy()
    
    def draw(self, surface):
        """Draw the player on the given surface."""
        from utils import draw_circle
        from settings import PLAYER_COLOR
        
        draw_circle(surface, PLAYER_COLOR, self.position, self.radius)
        
        # Draw direction indicator (small triangle)
        if np.linalg.norm(self.velocity) > 0.1:
            direction = self.velocity / np.linalg.norm(self.velocity)
            tip_pos = self.position + direction * (self.radius + 5)
            pygame.draw.circle(surface, (200, 255, 200), (int(tip_pos[0]), int(tip_pos[1])), 3)