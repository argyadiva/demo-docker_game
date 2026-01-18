import random
import sys
import time
import readchar
from rich.console import Console
from rich.table import Table
import pygame # imported so that it will not run on base conda env

console = Console()

WIDTH = 10
HEIGHT = 10

PLAYER = "😎"
TREASURE = "💰"
TRAP = "💀"
EXIT = "🚪"
EMPTY = "⬜"

def create_map():
    grid = [[EMPTY for _ in range(WIDTH)] for _ in range(HEIGHT)]

    px, py = 0, 0
    tx, ty = random.randint(1, 9), random.randint(1, 9)
    ex, ey = random.randint(1, 9), random.randint(1, 9)

    traps = [(random.randint(1,9), random.randint(1,9)) for _ in range(8)]

    grid[py][px] = PLAYER
    grid[ty][tx] = TREASURE
    grid[ey][ex] = EXIT

    for x, y in traps:
        if grid[y][x] == EMPTY:
            grid[y][x] = TRAP

    return grid, px, py

def render(grid, score):
    console.clear()
    table = Table(show_header=False, box=None)
    for _ in range(WIDTH):
        table.add_column(justify="center")

    for row in grid:
        table.add_row(*row)

    console.print(f"🏰 Dungeon Escape    Score: {score}")
    console.print(table)
    console.print("\nMove: W A S D | Quit: Q")

def move_player(grid, px, py, dx, dy):
    nx, ny = px + dx, py + dy
    if nx < 0 or nx >= WIDTH or ny < 0 or ny >= HEIGHT:
        return px, py, "wall"

    cell = grid[ny][nx]

    if cell == TRAP:
        return nx, ny, "trap"
    if cell == TREASURE:
        return nx, ny, "treasure"
    if cell == EXIT:
        return nx, ny, "exit"

    return nx, ny, "move"

def update_grid(grid, px, py, nx, ny):
    grid[py][px] = EMPTY
    grid[ny][nx] = PLAYER

def main():
    grid, px, py = create_map()
    score = 0

    while True:
        render(grid, score)
        key = readchar.readkey().lower()

        if key == "q":
            console.print("👋 Bye!")
            sys.exit()

        moves = {
            "w": (0, -1),
            "s": (0, 1),
            "a": (-1, 0),
            "d": (1, 0),
        }

        if key not in moves:
            continue

        dx, dy = moves[key]
        nx, ny, result = move_player(grid, px, py, dx, dy)

        if result == "wall":
            continue

        if result == "trap":
            render(grid, score)
            console.print("\n💀 You stepped on a trap. Game Over!")
            sys.exit()

        if result == "treasure":
            score += 10
            console.print("\n💰 Treasure collected!")
            time.sleep(0.5)

        if result == "exit":
            render(grid, score)
            console.print("\n🚪 You escaped the dungeon. You win!")
            sys.exit()

        update_grid(grid, px, py, nx, ny)
        px, py = nx, ny

if __name__ == "__main__":
    main()
