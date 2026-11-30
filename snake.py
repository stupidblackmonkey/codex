import tkinter as tk
from random import choice

WIDTH, HEIGHT, SIZE = 20, 12, 20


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
    cells = set(route)
    head = 2
    snake = route[:3][::-1]
    food = choice(tuple(cells.difference(snake)))

    def draw_cell(cell, color):
        x, y = (coordinate * SIZE for coordinate in cell)
        board.create_rectangle(x, y, x + SIZE - 1, y + SIZE - 1, fill=color, width=0)

    def tick():
        nonlocal head, food
        board.delete("all")
        for cell in snake:
            draw_cell(cell, "#83e377")
        if food is None:
            board.create_text(WIDTH * SIZE // 2, HEIGHT * SIZE // 2,
                              text=f"Победа! Счёт: {len(snake) - 3}", fill="white",
                              font=("TkDefaultFont", 22))
            return
        draw_cell(food, "#ff6b6b")
        head = (head + 1) % len(route)
        snake.insert(0, route[head])
        if snake[0] == food:
            free = cells.difference(snake)
            food = choice(tuple(free)) if free else None
        else:
            snake.pop()
        window.after(10, tick)

    window.bind("<KeyPress-q>", lambda event: window.destroy())
    window.bind("<Escape>", lambda event: window.destroy())
    tick()
    window.mainloop()


if __name__ == "__main__":
    play()
