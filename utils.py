import numpy as np
import math
import pygame

def normalize_vector(vector):
    """Normalize a numpy vector to unit length."""
    magnitude = np.linalg.norm(vector)
    if magnitude > 0:
        return vector / magnitude
    return np.array([0, 0])

def calculate_distance(pos1, pos2):
    """Calculate Euclidean distance between two positions."""
    return np.linalg.norm(np.array(pos1) - np.array(pos2))

def predict_position(current_pos, velocity, time_horizon):
    """
    Predict future position based on current position and velocity.
    
    Args:
        current_pos: Current position (numpy array or list)
        velocity: Current velocity (numpy array or list)
        time_horizon: Time in seconds to predict ahead
        
    Returns:
        Predicted position as numpy array
    """
    current_pos = np.array(current_pos, dtype=float)
    velocity = np.array(velocity, dtype=float)
    return current_pos + velocity * time_horizon

def add_noise_to_direction(direction, noise_level):
    """
    Add random noise to a direction vector.
    
    Args:
        direction: Direction vector (numpy array)
        noise_level: Amount of noise (0 to 1)
        
    Returns:
        Noisy direction vector
    """
    if noise_level <= 0:
        return direction.copy()
    
    # Generate random angle offset
    angle_offset = np.random.uniform(-math.pi * noise_level, math.pi * noise_level)
    
    # Create rotation matrix
    rotation_matrix = np.array([
        [math.cos(angle_offset), -math.sin(angle_offset)],
        [math.sin(angle_offset), math.cos(angle_offset)]
    ])
    
    # Apply rotation to direction vector
    noisy_direction = np.dot(rotation_matrix, direction)
    return normalize_vector(noisy_direction)

def check_collision(pos1, radius1, pos2, radius2):
    """
    Check if two circles collide.
    
    Args:
        pos1, pos2: Center positions of the circles
        radius1, radius2: Radii of the circles
        
    Returns:
        True if collision detected, False otherwise
    """
    distance = calculate_distance(pos1, pos2)
    return distance < (radius1 + radius2)

def draw_text(surface, text, position, font_size=24, color=(255, 255, 255)):
    """Draw text on a surface."""
    font = pygame.font.Font(None, font_size)
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, position)
    
def draw_circle(surface, color, position, radius):
    """Draw a circle with proper position conversion."""
    pygame.draw.circle(surface, color, (int(position[0]), int(position[1])), int(radius))
    
def draw_rect(surface, color, rect):
    """Draw a rectangle with proper position conversion."""
    pygame.draw.rect(surface, color, pygame.Rect(
        int(rect[0]), int(rect[1]), int(rect[2]), int(rect[3])
    ))