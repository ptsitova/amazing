"""Front-end module for maze visualization and interaction.

This module provides the user interface components for displaying
and interacting with generated mazes.
"""

from front_end.menu import create_initial_state, run_menu
from front_end.state import MazeState
from front_end.renderer import MazeRenderer

# Export main API for convenient imports
__all__ = [
    "create_initial_state",
    "run_menu",
    "MazeState",
    "MazeRenderer",
]
