"""UI Renderer - handles all Pygame rendering logic."""
import pygame
from models import GameState, GameMode


class ColorScheme:
    """Define application color palette."""
    BACKGROUND = (245, 245, 245)      # Light gray
    GRID = (50, 50, 50)               # Dark gray
    X = (52, 152, 219)                # Blue
    O = (230, 126, 34)                # Orange
    TEXT = (50, 50, 50)               # Dark gray
    BUTTON = (52, 152, 219)           # Button color
    BUTTON_HOVER = (41, 128, 185)     # Darker blue on hover
    WHITE = (255, 255, 255)           # White


class Renderer:
    """Handles all rendering operations for the game."""

    def __init__(self, width: int = 600, height: int = 700):
        """Initialize the renderer."""
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Tic-Tac-Toe")

        # Font setup
        self.font_large = pygame.font.Font(None, 80)
        self.font_medium = pygame.font.Font(None, 50)
        self.font_small = pygame.font.Font(None, 36)
        self.font_button = pygame.font.Font(None, 32)

        # Game board parameters
        self.cell_size = width // 3
        self.line_width = 12
        self.mark_size = self.cell_size // 2 - 20

        # Button configuration
        self.button_width = 200
        self.button_height = 50
        self.button_spacing = 30
        self.button_y = 620

        # Button rects
        self.single_player_button = pygame.Rect(
            self.width // 2 - self.button_width - self.button_spacing // 2,
            200,
            self.button_width,
            self.button_height
        )
        self.multiplayer_button = pygame.Rect(
            self.width // 2 + self.button_spacing // 2,
            200,
            self.button_width,
            self.button_height
        )
        self.play_again_button = pygame.Rect(
            self.width // 2 - self.button_width // 2,
            self.button_y,
            self.button_width,
            self.button_height
        )

    def draw_mode_selection(self):
        """Draw the game mode selection screen."""
        self.screen.fill(ColorScheme.BACKGROUND)

        # Draw title
        title = self.font_large.render("Tic-Tac-Toe", True, ColorScheme.TEXT)
        title_rect = title.get_rect(center=(self.width // 2, 50))
        self.screen.blit(title, title_rect)

        # Draw subtitle
        subtitle = self.font_small.render("Select Game Mode", True, ColorScheme.TEXT)
        subtitle_rect = subtitle.get_rect(center=(self.width // 2, 130))
        self.screen.blit(subtitle, subtitle_rect)

        # Check if mouse is over buttons
        mouse_pos = pygame.mouse.get_pos()
        sp_hover = self.single_player_button.collidepoint(mouse_pos)
        mp_hover = self.multiplayer_button.collidepoint(mouse_pos)

        # Draw buttons
        self._draw_button(self.single_player_button, "Single Player", sp_hover)
        self._draw_button(self.multiplayer_button, "Multiplayer", mp_hover)

    def draw_game_board(self, board, game_mode: GameMode, game_state: GameState, bot_thinking: bool = False):
        """Draw the game board with all elements."""
        self.screen.fill(ColorScheme.BACKGROUND)

        # Draw mode indicator
        mode_text = "Single Player vs Bot" if game_mode == GameMode.SINGLE_PLAYER else "Multiplayer"
        mode_surface = self.font_small.render(mode_text, True, ColorScheme.TEXT)
        self.screen.blit(mode_surface, (10, 10))

        # Draw grid
        self._draw_grid()

        # Draw marks
        self._draw_marks(board)

        # Draw result if game is over
        if game_state != GameState.PLAYING:
            self._draw_result(game_state)
            self._draw_play_again_button()
        elif bot_thinking:
            self._draw_bot_thinking()

    def _draw_grid(self):
        """Draw the 3x3 grid lines."""
        # Vertical lines
        for col in range(1, 3):
            x = col * self.cell_size
            pygame.draw.line(
                self.screen,
                ColorScheme.GRID,
                (x, 0),
                (x, self.height),
                self.line_width
            )

        # Horizontal lines
        for row in range(1, 3):
            y = row * self.cell_size
            pygame.draw.line(
                self.screen,
                ColorScheme.GRID,
                (0, y),
                (self.width, y),
                self.line_width
            )

    def _draw_marks(self, board):
        """Draw all X's and O's on the board."""
        for row in range(len(board)):
            for col in range(len(board[0])):
                mark = board[row][col]
                if mark:
                    x = col * self.cell_size + self.cell_size // 2
                    y = row * self.cell_size + self.cell_size // 2
                    color = ColorScheme.X if mark == "X" else ColorScheme.O

                    if mark == "X":
                        # Draw X as two diagonal lines
                        offset = self.mark_size
                        pygame.draw.line(
                            self.screen, color,
                            (x - offset, y - offset),
                            (x + offset, y + offset),
                            self.line_width
                        )
                        pygame.draw.line(
                            self.screen, color,
                            (x + offset, y - offset),
                            (x - offset, y + offset),
                            self.line_width
                        )
                    else:
                        # Draw O as a circle
                        pygame.draw.circle(
                            self.screen, color,
                            (x, y),
                            self.mark_size,
                            self.line_width
                        )

    def _draw_result(self, game_state: GameState):
        """Display the game result on screen."""
        if game_state == GameState.X_WINS:
            text = self.font_large.render("X Wins!", True, ColorScheme.X)
        elif game_state == GameState.O_WINS:
            text = self.font_large.render("O Wins!", True, ColorScheme.O)
        else:  # DRAW
            text = self.font_large.render("It's a Draw!", True, ColorScheme.TEXT)

        instruction = self.font_small.render("Click 'Play Again' to continue", True, ColorScheme.TEXT)

        # Create semi-transparent overlay
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 200), overlay.get_rect())
        self.screen.blit(overlay, (0, 0))

        # Draw text
        text_rect = text.get_rect(center=(self.width // 2, self.height // 2 - 100))
        self.screen.blit(text, text_rect)

        instruction_rect = instruction.get_rect(center=(self.width // 2, self.height // 2 - 20))
        self.screen.blit(instruction, instruction_rect)

    def _draw_button(self, button: pygame.Rect, text: str, is_hover: bool = False):
        """Draw a button with text."""
        color = ColorScheme.BUTTON_HOVER if is_hover else ColorScheme.BUTTON
        pygame.draw.rect(self.screen, color, button, border_radius=8)
        pygame.draw.rect(self.screen, ColorScheme.WHITE, button, 2, border_radius=8)

        text_surface = self.font_button.render(text, True, ColorScheme.WHITE)
        text_rect = text_surface.get_rect(center=button.center)
        self.screen.blit(text_surface, text_rect)

    def _draw_play_again_button(self):
        """Draw the play again button."""
        mouse_pos = pygame.mouse.get_pos()
        is_hover = self.play_again_button.collidepoint(mouse_pos)
        self._draw_button(self.play_again_button, "Play Again", is_hover)

    def _draw_bot_thinking(self):
        """Draw the bot thinking indicator."""
        thinking_text = self.font_small.render("Bot is thinking...", True, ColorScheme.TEXT)
        thinking_rect = thinking_text.get_rect(center=(self.width // 2, 580))
        self.screen.blit(thinking_text, thinking_rect)

    def update_display(self):
        """Update the display."""
        pygame.display.flip()

    def get_single_player_button_rect(self) -> pygame.Rect:
        """Get single player button rect."""
        return self.single_player_button

    def get_multiplayer_button_rect(self) -> pygame.Rect:
        """Get multiplayer button rect."""
        return self.multiplayer_button

    def get_play_again_button_rect(self) -> pygame.Rect:
        """Get play again button rect."""
        return self.play_again_button

    def cell_from_click(self, pos) -> tuple:
        """Convert mouse click position to cell coordinates."""
        col = pos[0] // self.cell_size
        row = pos[1] // self.cell_size
        return (row, col)
