"""Input Handler - processes user input events."""
import pygame


class InputHandler:
    """Handles user input events (mouse clicks, keyboard, window close)."""

    def __init__(self, renderer):
        """Initialize input handler with renderer reference."""
        self.renderer = renderer
        self.events = []

    def process_events(self) -> bool:
        """
        Process all pygame events.
        Returns True if game should continue, False if quit requested.
        """
        self.events = []
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left mouse button
                    self.events.append({
                        'type': 'click',
                        'pos': event.pos
                    })

        return True

    def get_click_position(self) -> tuple:
        """Get mouse click position if click event occurred."""
        for event in self.events:
            if event['type'] == 'click':
                return event['pos']
        return None

    def was_clicked(self) -> bool:
        """Check if any click occurred."""
        return any(event['type'] == 'click' for event in self.events)
