# config/constants.py

from enum import IntEnum

class TerrainType(IntEnum):
    OBSTACLE = 0        # Непроходимо
    ROAD = 1            # Легко проходимо
    GROUND = 2          # Средняя сложность
    SAND = 3            # Трудно проходимо

TERRAIN_COST = {
    TerrainType.ROAD: 1,
    TerrainType.GROUND: 2,
    TerrainType.SAND: 3,
    TerrainType.OBSTACLE: float('inf')
}