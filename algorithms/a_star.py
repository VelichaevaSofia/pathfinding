# algorithms/a_star.py

import heapq
from typing import List, Optional, Tuple
from model.node import Node
from model.grid import Grid
from config.constants import TERRAIN_COST

def heuristic(a: Tuple[int, int], b: Tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(grid: Grid, start: Tuple[int, int], goal: Tuple[int, int]) -> Optional[List[Tuple[int, int]]]:
    open_set = []
    start_node = Node(start[0], start[1], grid.cells[start[1]][start[0]])
    start_node.g = 0
    start_node.h = heuristic(start, goal)
    start_node.f = start_node.g + start_node.h

    heapq.heappush(open_set, start_node)
    came_from = {}
    g_score = { (start[0], start[1]): 0 }

    while open_set:
        current = heapq.heappop(open_set)

        if (current.x, current.y) == goal:
            # Восстановление пути
            path = []
            while (current.x, current.y) in came_from:
                path.append((current.x, current.y))
                current = came_from[(current.x, current.y)]
            path.append(start)
            return path[::-1]

        for nx, ny in grid.get_neighbors(current.x, current.y):
            tentative_g = g_score[(current.x, current.y)] + grid.get_cost(nx, ny)

            if (nx, ny) not in g_score or tentative_g < g_score[(nx, ny)]:
                came_from[(nx, ny)] = current
                g_score[(nx, ny)] = tentative_g
                h = heuristic((nx, ny), goal)
                neighbor_node = Node(nx, ny, grid.cells[ny][nx])
                neighbor_node.g = tentative_g
                neighbor_node.h = h
                neighbor_node.f = tentative_g + h
                heapq.heappush(open_set, neighbor_node)

    return None  # Путь не существует