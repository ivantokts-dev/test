"""
TicTacToe Application Orchestrator
Coordinates between all layers: UI, Game Logic, AI, and Data Models.
This is the application layer that delegates responsibilities.
"""
import pygame
from models import GameState, GameMode
from game import GameEngine
from ai import AIPlayer
from ui import Renderer, InputHandler


class TicTacToeApplication:
    """
    Main application class that orchestrates the game.
    Acts as a facade between the UI layer and game logic layers.
    """

    def __init__(self):
        """Initialize the application."""
        pygame.init()
        
        # Initialize components
        self.renderer = Renderer()
        self.input_handler = InputHandler(self.renderer)
        self.game_engine = None
        self.ai_player = None
        
        # Timing
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.running = True
        
        # Bot AI state
        self.bot_thinking = False
        self.bot_move_timer = 0
        self.bot_move_delay = 800  # milliseconds
        
        # Application state
        self.app_state = GameState.MODE_SELECTION

    def start_single_player_game(self):
        """Initialize single-player game mode."""
        self.game_engine = GameEngine(GameMode.SINGLE_PLAYER)
        self.ai_player = AIPlayer(ai_symbol="O", player_symbol="X")
        self.app_state = GameState.PLAYING

    def start_multiplayer_game(self):
        """Initialize multiplayer game mode."""
        self.game_engine = GameEngine(GameMode.MULTIPLAYER)
        self.ai_player = None
        self.app_state = GameState.PLAYING

    def reset_game(self):
        """Reset to mode selection."""
        self.app_state = GameState.MODE_SELECTION
        self.game_engine = None
        self.ai_player = None
        self.bot_thinking = False
        self.bot_move_timer = 0

    def handle_mode_selection(self):
        """Handle mode selection screen input."""
        click_pos = self.input_handler.get_click_position()
        if not click_pos:
            return

        sp_button = self.renderer.get_single_player_button_rect()
        mp_button = self.renderer.get_multiplayer_button_rect()

        if sp_button.collidepoint(click_pos):
            self.start_single_player_game()
        elif mp_button.collidepoint(click_pos):
            self.start_multiplayer_game()

    def handle_game_play(self):
        """Handle gameplay input and actions."""
        # Don't process moves while bot is thinking
        if self.bot_thinking:
            return

        click_pos = self.input_handler.get_click_position()
        if not click_pos:
            return

        # Check if play again button was clicked (should not happen during gameplay)
        if self.game_engine.is_game_over():
            if self.renderer.get_play_again_button_rect().collidepoint(click_pos):
                self.reset_game()
            return

        # Convert click position to board coordinates
        row, col = self.renderer.cell_from_click(click_pos)

        # Make move
        if self.game_engine.make_move(row, col):
            # Successful move by player
            if (self.game_engine.game_mode == GameMode.SINGLE_PLAYER 
                    and self.game_engine.game_state == GameState.PLAYING):
                # Trigger bot move
                self.bot_thinking = True
                self.bot_move_timer = 0

    def execute_ai_move(self):
        """Execute the AI move."""
        if not self.ai_player:
            return

        best_move = self.ai_player.get_best_move(self.game_engine.board.cells)
        if best_move:
            row, col = best_move
            self.game_engine.board.set_cell(row, col, "O")
            self.game_engine.current_player = "X"
            self.game_engine.update_game_state()

        self.bot_thinking = False

    def update(self, dt):
        """Update game state (handle timing, AI delays)."""
        if not self.input_handler.process_events():
            self.running = False
            return

        # Handle mode selection
        if self.app_state == GameState.MODE_SELECTION:
            self.handle_mode_selection()
        else:
            # Handle game input
            self.handle_game_play()

            # Handle bot thinking timer
            if self.bot_thinking:
                self.bot_move_timer += dt
                if self.bot_move_timer >= self.bot_move_delay:
                    self.execute_ai_move()

    def render(self):
        """Render the current application state."""
        if self.app_state == GameState.MODE_SELECTION:
            self.renderer.draw_mode_selection()
        else:
            self.renderer.draw_game_board(
                self.game_engine.board.cells,
                self.game_engine.game_mode,
                self.game_engine.game_state,
                self.bot_thinking
            )

        self.renderer.update_display()

    def run(self):
        """Main application loop."""
        while self.running:
            dt = self.clock.tick(self.fps)
            
            self.update(dt)
            self.render()

        pygame.quit()


def main():
    """Initialize and start the application."""
    app = TicTacToeApplication()
    app.run()


if __name__ == "__main__":
    main()
