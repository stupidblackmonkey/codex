import tkinter as tk
from random import choice

WIDTH, HEIGHT, SIZE = 20, 12, 20


def path_to_food(snake, food, neighbors):
    size = len(neighbors)
    head = snake[0]
    goal = (food - head) % size
    # On a crowded board, stop opening gaps between body segments.
    if len(snake) >= size // 2:
        return [(head + step) % size for step in range(1, goal + 1)]

    previous = {0}
    layers = []

    # Search one move at a time. The original tail vacates one cell per
    # move until the food is reached, so each layer has its own limit.
    for step in range(1, goal + 1):
        limit = goal
        if step < len(snake):
            limit = min(goal, (snake[-step] - head) % size)
        parents = {}
        for position in previous:
            for cell in neighbors[(head + position) % size]:
                distance = (cell - head) % size
                if position < distance <= limit:
                    parents.setdefault(distance, position)
        layers.append(parents)
        if goal in parents:
            path = []
            position = goal
            for layer in reversed(layers):
                path.append((head + position) % size)
                position = layer[position]
            return path[::-1]
        previous = parents

    raise RuntimeError("No forward route to food")


def play():
    window = tk.Tk()
    window.title("Змейка")
    board = tk.Canvas(window, width=WIDTH * SIZE, height=HEIGHT * SIZE,
                      bg="#182024", highlightthickness=0)
    board.pack()

    # Go back and forth across the rows, then return up the first column.
    route = [(x, y) for y in range(HEIGHT)
             for x in (range(1, WIDTH) if y % 2 == 0 else range(WIDTH - 1, 0, -1))]
    route += [(0, y) for y in range(HEIGHT - 1, -1, -1)]
    indices = {cell: index for index, cell in enumerate(route)}
    neighbors = [
        [indices[cell] for cell in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
         if cell in indices]
        for x, y in route
    ]
    cells = set(range(len(route)))
    snake = [2, 1, 0]
    food = choice(tuple(cells.difference(snake)))
    path = iter(path_to_food(snake, food, neighbors))

    def draw_cell(cell, color):
        x, y = (coordinate * SIZE for coordinate in cell)
        board.create_rectangle(x, y, x + SIZE - 1, y + SIZE - 1, fill=color, width=0)

    def tick():
        nonlocal food, path
        board.delete("all")
        for cell in snake:
            draw_cell(route[cell], "#83e377")
        if food is None:
            board.create_text(WIDTH * SIZE // 2, HEIGHT * SIZE // 2,
                              text=f"Победа! Счёт: {len(snake) - 3}", fill="white",
                              font=("TkDefaultFont", 22))
            return
        draw_cell(route[food], "#ff6b6b")
        snake.insert(0, next(path))
        if snake[0] == food:
            free = cells.difference(snake)
            food = choice(tuple(free)) if free else None
            if food is not None:
                path = iter(path_to_food(snake, food, neighbors))
        else:
            snake.pop()
        window.after(10, tick)

    window.bind("<KeyPress-q>", lambda event: window.destroy())
    window.bind("<Escape>", lambda event: window.destroy())
    tick()
    window.mainloop()


if __name__ == "__main__":
    play()
