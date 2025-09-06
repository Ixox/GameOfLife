# MIT License
# © 2025 Xavier Hosxe
# Permission is granted to use, copy, modify, and distribute this software.
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND.

import pygame
import json
import random

from typing import Tuple

# Constants
GRID_SIZE = 100  # number of cells per row/column
LINE_COLOR = (60, 60, 60)
BG_COLOR = (0, 0, 0)
TOP_MARGIN = 35  # pixels of blank space at the top of the grid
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
        inner_height = height - MARGIN - TOP_MARGIN
        self.cellSizeX = inner_width / self.grid_size
        self.cellSizeY = inner_height / self.grid_size

        screen.fill(BG_COLOR)

        # Draw vertical lines
        for i in range(self.grid_size + 1):
            x = MARGIN + i * self.cellSizeX
            pygame.draw.line(screen, LINE_COLOR, (x, TOP_MARGIN), (x, height - MARGIN), 1)

        # Draw horizontal lines
        for j in range(self.grid_size + 1):
            y = TOP_MARGIN + j * self.cellSizeY
            pygame.draw.line(screen, LINE_COLOR, (MARGIN, y), (width - MARGIN, y), 1)

        # Fill cells
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.cells[i][j] == 1:
                    x = MARGIN + i * self.cellSizeX
                    y = TOP_MARGIN + j * self.cellSizeY
                    cellColor = (50 + (i/self.grid_size) * 150, 100, 200 - (j/self.grid_size) * 150)
                    pygame.draw.rect(
                        screen,
                        cellColor,
                        (x + 1, y + 1, self.cellSizeX - 1, self.cellSizeY - 1),
                    )

    # ----------------------------------------------------------------------
    # mouse helpers
    # ----------------------------------------------------------------------
    def getMouseCellPos(self, screen: pygame.Surface) -> Tuple[int, int]:
        """Return the (column, row) grid indices under the mouse cursor."""
        x, y = pygame.mouse.get_pos()
        ix = int((x - MARGIN) / self.cellSizeX)
        iy = int((y - TOP_MARGIN) / self.cellSizeY)
        return ix, iy

    def fillCell(self, screen: pygame.Surface, value: int) -> None:
        """Set the cell under the mouse to the given value and repaint it."""
        ix, iy = self.getMouseCellPos(screen)
        if 0 <= ix < self.grid_size and 0 <= iy < self.grid_size:
            sx = MARGIN + ix * self.cellSizeX
            sy = TOP_MARGIN + iy * self.cellSizeY
            self.cells[ix][iy] = value
            cellColor = (50 + (ix/self.grid_size) * 150, 100, 200 - (iy/self.grid_size) * 150)
            color = BG_COLOR if value == 0 else cellColor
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
        """Randomly assign 0 or 1 to each cell, with a 70% chance of 0 and 30% chance of 1."""
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                self.cells[i][j] = 0 if random.random() < 0.7 else 1

    def exportCells(self) -> str:
        """Return a JSON string representation of the cell grid."""
        return json.dumps(self.cells)

    def importCells(self, json_str: str) -> None:
        """Load a JSON string and replace the current grid with the provided data.

        The JSON must represent a 2D list of integers (0 or 1). The method will
        adjust ``grid_size`` to match the dimensions of the imported grid.
        """
        try:
            data = json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError("Invalid JSON string provided to importCells") from e

        if not isinstance(data, list) or not all(isinstance(row, list) for row in data):
            raise ValueError("Imported data must be a 2D list")

        new_size = len(data)
        if new_size == 0 or any(len(row) != new_size for row in data):
            raise ValueError("Imported grid must be square and non-empty")

        # Ensure all values are 0 or 1
        for row in data:
            for v in row:
                if v not in (0, 1):
                    raise ValueError("Grid cells must be 0 or 1")

        self.grid_size = new_size
        self.cells = data

    # ----------------------------------------------------------------------
    # game logic - compute next step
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
