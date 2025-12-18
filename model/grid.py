# model/grid.py

from typing import List, Tuple
from config.constants import TerrainType, TERRAIN_COST

class Grid:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.cells = [[TerrainType.GROUND for _ in range(width)] for _ in range(height)]

    def set_cell(self, x: int, y: int, terrain_type: TerrainType):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.cells[y][x] = terrain_type

    def get_cost(self, x: int, y: int) -> float:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return float('inf')
        return TERRAIN_COST[self.cells[y][x]]

    def is_passable(self, x: int, y: int) -> bool:
        return self.get_cost(x, y) != float('inf')

    def get_neighbors(self, x: int, y: int) -> List[Tuple[int, int]]:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        neighbors = []
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self.is_passable(nx, ny):
                neighbors.append((nx, ny))
        return neighbors