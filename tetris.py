import pygame
import random
import sys
from typing import List, Tuple, Optional

# Initialize Pygame
pygame.init()

# Constants for user-friendly design
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 30
GRID_WIDTH = 10
GRID_HEIGHT = 20
GRID_X = (SCREEN_WIDTH - GRID_WIDTH * GRID_SIZE) // 2
GRID_Y = 50

# Color palette following modern design principles
COLORS = {
    'background': (18, 18, 18),      # Dark background for focus
    'grid': (40, 40, 40),           # Subtle grid lines
    'text': (255, 255, 255),        # High contrast white text
    'text_secondary': (180, 180, 180), # Secondary text
    'accent': (0, 150, 255),        # Blue accent for highlights
    'success': (0, 255, 100),       # Green for success states
    'warning': (255, 150, 0),       # Orange for warnings
    'error': (255, 50, 50),         # Red for errors
    'pieces': [
        (255, 50, 50),    # Red
        (50, 255, 50),    # Green
        (50, 50, 255),    # Blue
        (255, 255, 50),   # Yellow
        (255, 50, 255),   # Magenta
        (50, 255, 255),   # Cyan
        (255, 150, 50),   # Orange
    ]
}

# Tetromino shapes with intuitive design
TETROMINOS = [
    # I piece
    [[1, 1, 1, 1]],
    # O piece
    [[1, 1],
     [1, 1]],
    # T piece
    [[0, 1, 0],
     [1, 1, 1]],
    # S piece
    [[0, 1, 1],
     [1, 1, 0]],
    # Z piece
    [[1, 1, 0],
     [0, 1, 1]],
    # J piece
    [[1, 0, 0],
     [1, 1, 1]],
    # L piece
    [[0, 0, 1],
     [1, 1, 1]]
]

class TetrisGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Tetris - Modern Design")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        self.reset_game()
        
    def reset_game(self):
        """Reset game state with user-friendly defaults"""
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.game_over = False
        self.paused = False
        self.fall_time = 0
        self.fall_speed = 1000  # milliseconds
        
    def new_piece(self) -> dict:
        """Create a new tetromino piece with user-friendly positioning"""
        piece_type = random.randint(0, len(TETROMINOS) - 1)
        return {
            'shape': TETROMINOS[piece_type],
            'x': GRID_WIDTH // 2 - len(TETROMINOS[piece_type][0]) // 2,
            'y': 0,
            'color': COLORS['pieces'][piece_type % len(COLORS['pieces'])]
        }
    
    def valid_position(self, piece: dict, dx: int = 0, dy: int = 0) -> bool:
        """Check if piece position is valid with clear logic"""
        for y, row in enumerate(piece['shape']):
            for x, cell in enumerate(row):
                if cell:
                    new_x = piece['x'] + x + dx
                    new_y = piece['y'] + y + dy
                    
                    if (new_x < 0 or new_x >= GRID_WIDTH or 
                        new_y >= GRID_HEIGHT or 
                        (new_y >= 0 and self.grid[new_y][new_x])):
                        return False
        return True
    
    def place_piece(self):
        """Place current piece on grid with visual feedback"""
        for y, row in enumerate(self.current_piece['shape']):
            for x, cell in enumerate(row):
                if cell:
                    grid_y = self.current_piece['y'] + y
                    if grid_y >= 0:
                        self.grid[grid_y][self.current_piece['x'] + x] = self.current_piece['color']
        
        self.clear_lines()
        self.current_piece = self.next_piece
        self.next_piece = self.new_piece()
        
        if not self.valid_position(self.current_piece):
            self.game_over = True
    
    def clear_lines(self):
        """Clear completed lines with user-friendly scoring"""
        lines_to_clear = []
        for y in range(GRID_HEIGHT):
            if all(self.grid[y]):
                lines_to_clear.append(y)
        
        for line in lines_to_clear:
            del self.grid[line]
            self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
        
        if lines_to_clear:
            self.lines_cleared += len(lines_to_clear)
            self.score += len(lines_to_clear) * 100 * self.level
            self.level = self.lines_cleared // 10 + 1
            self.fall_speed = max(50, 1000 - (self.level - 1) * 50)
    
    def rotate_piece(self):
        """Rotate current piece with intuitive controls"""
        rotated = list(zip(*reversed(self.current_piece['shape'])))
        old_shape = self.current_piece['shape']
        self.current_piece['shape'] = rotated
        
        if not self.valid_position(self.current_piece):
            self.current_piece['shape'] = old_shape
    
    def draw_grid(self):
        """Draw game grid with modern visual design"""
        # Draw background
        pygame.draw.rect(self.screen, COLORS['background'], 
                        (GRID_X - 10, GRID_Y - 10, 
                         GRID_WIDTH * GRID_SIZE + 20, 
                         GRID_HEIGHT * GRID_SIZE + 20))
        
        # Draw grid cells
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                cell_x = GRID_X + x * GRID_SIZE
                cell_y = GRID_Y + y * GRID_SIZE
                
                if self.grid[y][x]:
                    pygame.draw.rect(self.screen, self.grid[y][x],
                                   (cell_x, cell_y, GRID_SIZE, GRID_SIZE))
                    pygame.draw.rect(self.screen, COLORS['text'],
                                   (cell_x, cell_y, GRID_SIZE, GRID_SIZE), 1)
                else:
                    pygame.draw.rect(self.screen, COLORS['grid'],
                                   (cell_x, cell_y, GRID_SIZE, GRID_SIZE), 1)
    
    def draw_current_piece(self):
        """Draw current piece with smooth visual feedback"""
        if self.current_piece:
            for y, row in enumerate(self.current_piece['shape']):
                for x, cell in enumerate(row):
                    if cell:
                        cell_x = GRID_X + (self.current_piece['x'] + x) * GRID_SIZE
                        cell_y = GRID_Y + (self.current_piece['y'] + y) * GRID_SIZE
                        
                        if cell_y >= GRID_Y:
                            pygame.draw.rect(self.screen, self.current_piece['color'],
                                           (cell_x, cell_y, GRID_SIZE, GRID_SIZE))
                            pygame.draw.rect(self.screen, COLORS['text'],
                                           (cell_x, cell_y, GRID_SIZE, GRID_SIZE), 2)
    
    def draw_ui(self):
        """Draw user interface with modern design principles"""
        # Side panel for information
        panel_x = GRID_X + GRID_WIDTH * GRID_SIZE + 30
        panel_width = SCREEN_WIDTH - panel_x - 20
        
        # Background panel
        pygame.draw.rect(self.screen, COLORS['background'],
                        (panel_x, 50, panel_width, SCREEN_HEIGHT - 100))
        
        # Title
        title = self.font_large.render("TETRIS", True, COLORS['accent'])
        self.screen.blit(title, (panel_x + 10, 70))
        
        # Score
        score_text = self.font_medium.render(f"Score: {self.score:,}", True, COLORS['text'])
        self.screen.blit(score_text, (panel_x + 10, 140))
        
        # Level
        level_text = self.font_medium.render(f"Level: {self.level}", True, COLORS['text'])
        self.screen.blit(level_text, (panel_x + 10, 180))
        
        # Lines cleared
        lines_text = self.font_medium.render(f"Lines: {self.lines_cleared}", True, COLORS['text'])
        self.screen.blit(lines_text, (panel_x + 10, 220))
        
        # Next piece preview
        next_text = self.font_medium.render("Next:", True, COLORS['text'])
        self.screen.blit(next_text, (panel_x + 10, 280))
        
        # Draw next piece
        if self.next_piece:
            next_x = panel_x + 50
            next_y = 320
            for y, row in enumerate(self.next_piece['shape']):
                for x, cell in enumerate(row):
                    if cell:
                        pygame.draw.rect(self.screen, self.next_piece['color'],
                                       (next_x + x * 20, next_y + y * 20, 20, 20))
                        pygame.draw.rect(self.screen, COLORS['text'],
                                       (next_x + x * 20, next_y + y * 20, 20, 20), 1)
        
        # Controls
        controls_y = 450
        controls = [
            "Controls:",
            "← → Move",
            "↓ Soft Drop",
            "↑ Rotate",
            "Space Hard Drop",
            "P Pause",
            "R Restart"
        ]
        
        for i, control in enumerate(controls):
            color = COLORS['accent'] if i == 0 else COLORS['text_secondary']
            font = self.font_small
            control_text = font.render(control, True, color)
            self.screen.blit(control_text, (panel_x + 10, controls_y + i * 25))
        
        # Game over overlay
        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(128)
            overlay.fill(COLORS['background'])
            self.screen.blit(overlay, (0, 0))
            
            game_over_text = self.font_large.render("GAME OVER", True, COLORS['error'])
            restart_text = self.font_medium.render("Press R to restart", True, COLORS['text'])
            
            self.screen.blit(game_over_text, 
                           (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, 
                            SCREEN_HEIGHT // 2 - 50))
            self.screen.blit(restart_text, 
                           (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 
                            SCREEN_HEIGHT // 2 + 10))
        
        # Pause overlay
        if self.paused:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(128)
            overlay.fill(COLORS['background'])
            self.screen.blit(overlay, (0, 0))
            
            pause_text = self.font_large.render("PAUSED", True, COLORS['warning'])
            self.screen.blit(pause_text, 
                           (SCREEN_WIDTH // 2 - pause_text.get_width() // 2, 
                            SCREEN_HEIGHT // 2))
    
    def handle_input(self):
        """Handle user input with responsive controls"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.reset_game()
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                elif not self.game_over and not self.paused:
                    if event.key == pygame.K_LEFT:
                        if self.valid_position(self.current_piece, dx=-1):
                            self.current_piece['x'] -= 1
                    elif event.key == pygame.K_RIGHT:
                        if self.valid_position(self.current_piece, dx=1):
                            self.current_piece['x'] += 1
                    elif event.key == pygame.K_DOWN:
                        if self.valid_position(self.current_piece, dy=1):
                            self.current_piece['y'] += 1
                    elif event.key == pygame.K_UP:
                        self.rotate_piece()
                    elif event.key == pygame.K_SPACE:
                        while self.valid_position(self.current_piece, dy=1):
                            self.current_piece['y'] += 1
                        self.place_piece()
        
        return True
    
    def update(self):
        """Update game state with smooth timing"""
        if not self.game_over and not self.paused:
            current_time = pygame.time.get_ticks()
            if current_time - self.fall_time > self.fall_speed:
                if self.valid_position(self.current_piece, dy=1):
                    self.current_piece['y'] += 1
                else:
                    self.place_piece()
                self.fall_time = current_time
    
    def run(self):
        """Main game loop with user-friendly design"""
        running = True
        
        while running:
            running = self.handle_input()
            
            self.update()
            
            # Clear screen with modern background
            self.screen.fill(COLORS['background'])
            
            # Draw game elements
            self.draw_grid()
            self.draw_current_piece()
            self.draw_ui()
            
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = TetrisGame()
    game.run() 