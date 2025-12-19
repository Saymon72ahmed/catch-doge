import time
import json
import os

class Scoreboard:
    def __init__(self):
        """Initialize scoreboard with empty records."""
        self.start_time = 0
        self.current_time = 0
        self.best_time = 0
        self.best_params = {}
        self.game_active = False
        self.scores_file = "scores.json"
        
        # Load previous scores if file exists
        self.load_scores()
    
    def start_game(self):
        """Start timing the game."""
        self.start_time = time.time()
        self.game_active = True
        self.current_time = 0
    
    def update(self):
        """Update current time if game is active."""
        if self.game_active:
            self.current_time = time.time() - self.start_time
    
    def end_game(self, ai_params):
        """
        End the game and record the score if it's a new best.
        
        Args:
            ai_params: Dictionary of AI parameters used in this game
        """
        self.game_active = False
        
        # Check if this is a new best score
        if self.current_time > self.best_time:
            self.best_time = self.current_time
            self.best_params = ai_params.copy()
            self.save_scores()
        
        return self.current_time
    
    def get_formatted_time(self, time_seconds=None):
        """Get formatted time string (MM:SS.mmm)."""
        if time_seconds is None:
            time_seconds = self.current_time if self.game_active else self.current_time
        
        minutes = int(time_seconds // 60)
        seconds = int(time_seconds % 60)
        milliseconds = int((time_seconds % 1) * 1000)
        
        return f"{minutes:02d}:{seconds:02d}.{milliseconds:03d}"
    
    def load_scores(self):
        """Load best scores from file."""
        try:
            if os.path.exists(self.scores_file):
                with open(self.scores_file, 'r') as f:
                    data = json.load(f)
                    self.best_time = data.get('best_time', 0)
                    self.best_params = data.get('best_params', {})
        except Exception as e:
            print(f"Error loading scores: {e}")
    
    def save_scores(self):
        """Save best scores to file."""
        try:
            data = {
                'best_time': self.best_time,
                'best_params': self.best_params
            }
            with open(self.scores_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving scores: {e}")
    
    def reset(self):
        """Reset the scoreboard for a new game."""
        self.current_time = 0
        self.game_active = False