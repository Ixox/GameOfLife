# MIT License
# © 2025 Xavier Hosxe
# Permission is granted to use, copy, modify, and distribute this software.
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND.

import pygame
import random
from typing import Tuple

# Constants
GRID_SIZE = 50  # number of cells per row/column
LINE_COLOR = (200, 200, 200)
BG_COLOR = (0, 0, 0)
MARGIN = 5  # pixels of blank space around the grid

random.seed()


class CellGrid:
    """Library that takes care of underlying cells and painting on the screen."""

    def __init__(self, grid_size: int = GRID_SIZE) -> None:
        self.grid_size = grid_size
        self.cells = [[0] * self.grid_size for _ in range(self.grid_size)]
        self.cellSizeX = 1
        self.cellSizeY = 1

    # ----------------------------------------------------------------------
    # drawing
    # ----------------------------------------------------------------------
    def drawCells(self, screen: pygame.Surface) -> None:
        """Draw the grid lines and filled cells onto the given screen."""
        # Retrieve the width and height from the surface
        width, height = screen.get_size()
        inner_width = width - 2 * MARGIN
        inner_height = height - 2 * MARGIN
        self.cellSizeX = inner_width / self.grid_size
        self.cellSizeY = inner_height / self.grid_size

        screen.fill(BG_COLOR)

        # Draw vertical lines
        for i in range(self.grid_size + 1):
            x = MARGIN + i * self.cellSizeX
            pygame.draw.line(screen, LINE_COLOR, (x, MARGIN), (x, height - MARGIN), 1)

        # Draw horizontal lines
        for j in range(self.grid_size + 1):
            y = MARGIN + j * self.cellSizeY
            pygame.draw.line(screen, LINE_COLOR, (MARGIN, y), (width - MARGIN, y), 1)

        # Fill cells
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.cells[i][j] == 1:
                    x = MARGIN + i * self.cellSizeX
                    y = MARGIN + j * self.cellSizeY
                    pygame.draw.rect(
                        screen,
                        LINE_COLOR,
                        (x + 1, y + 1, self.cellSizeX - 1, self.cellSizeY - 1),
                    )

    # ----------------------------------------------------------------------
    # mouse helpers
    # ----------------------------------------------------------------------
    def getMouseCellPos(self, screen: pygame.Surface) -> Tuple[int, int]:
        """Return the (column, row) grid indices under the mouse cursor."""
        x, y = pygame.mouse.get_pos()
        ix = int((x - MARGIN) / self.cellSizeX)
        iy = int((y - MARGIN) / self.cellSizeY)
        return ix, iy

    def fillCell(self, screen: pygame.Surface, value: int) -> None:
        """Set the cell under the mouse to the given value and repaint it."""
        ix, iy = self.getMouseCellPos(screen)
        if 0 <= ix < self.grid_size and 0 <= iy < self.grid_size:
            sx = MARGIN + ix * self.cellSizeX
            sy = MARGIN + iy * self.cellSizeY
            self.cells[ix][iy] = value
            color = BG_COLOR if value == 0 else LINE_COLOR
            pygame.draw.rect(
                screen,
                color,
                (sx + 1, sy + 1, self.cellSizeX - 1, self.cellSizeY - 1),
            )

    def getCellUnderMouse(self, screen: pygame.Surface) -> int:
        """Return the state (0 or 1) of the cell currently under the mouse."""
        ix, iy = self.getMouseCellPos(screen)
        c = self.cells[ix][iy]
        return c

    # ----------------------------------------------------------------------
    # neighbour counting
    # ----------------------------------------------------------------------
    def numberOfNeighbours(self, x: int, y: int) -> int:
        """Count alive neighbours of the cell at (x, y)."""
        count = 0
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size:
                    count += self.cells[nx][ny]
        return count

    # ----------------------------------------------------------------------
    # state manipulation
    # ----------------------------------------------------------------------
    def clearCells(self) -> None:
        """Reset all cells to dead (0)."""
        for i in range(self.grid_size):
            self.cells[i] = [0] * self.grid_size

    def randomCells(self) -> None:
        """Randomly assign 0 or 1 to each cell."""
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                self.cells[i][j] = random.choice([0, 1])

    # ----------------------------------------------------------------------
    # game logic
    # ----------------------------------------------------------------------
    def nextPattern(self) -> None:
        """Compute the next generation according to Conway's Game of Life rules."""
        cells2 = [[0] * self.grid_size for _ in range(self.grid_size)]
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                n = self.numberOfNeighbours(i, j)
                if n <= 1:
                    cells2[i][j] = 0
                elif n == 2:
                    cells2[i][j] = self.cells[i][j]
                elif n == 3:
                    cells2[i][j] = 1
                elif n > 3:
                    cells2[i][j] = 0

        for i in range(self.grid_size):
            for j in range(self.grid_size):
                self.cells[i][j] = cells2[i][j]
