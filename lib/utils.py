from collections import heapq
from os import path


def print_grid(grid, path=[]):
    for i, row in enumerate(grid):
        for j, char in enumerate(row):
            if (i, j) in path:
                print("O", end="")
            elif char == 1:
                print("#", end="")
            else:
                print(".", end="")
        print()


def dijkstra(grid, start, end):
    q = []
    heapq.heappush(q, (0, start, [start]))
    visited = set()

    while q:
        cost, current, path = heapq.heappop(q)

        if current == end:
            return path

        x, y = current
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if nx < 0 or nx >= len(grid) or ny < 0 or ny >= len(grid[0]):
                continue

            if grid[nx][ny] == 1 or (nx, ny) in visited:
                continue

            visited.add((nx, ny))
            heapq.heappush(q, (cost + 1, (nx, ny), path + [(nx, ny)]))

    return None
