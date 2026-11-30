import tkinter as tk
from random import choice


def play():
    window = tk.Tk()
    window.title("Змейка")
    board = tk.Canvas(window, width=400, height=240, bg="#182024", highlightthickness=0)
    board.pack()
    cells = {(x, y) for x in range(20) for y in range(12)}
    snake = [(5, 5), (4, 5), (3, 5)]
    arrows = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0)}
    direction = turn = arrows["Right"]
    food = choice(tuple(cells.difference(snake)))

    def steer(event):
        nonlocal turn
        dx, dy = arrows.get(event.keysym, turn)
        if (-dx, -dy) != direction:
            turn = dx, dy

    def tick():
        board.delete("all")
        for x, y in [*snake, food]:
            board.create_rectangle(x * 20, y * 20, x * 20 + 19, y * 20 + 19,
                                   fill="#ff6b6b" if (x, y) == food else "#83e377", width=0)
        window.after(130, move)

    def move():
        nonlocal direction, food
        direction = turn
        x, y = snake[0]
        head = x + direction[0], y + direction[1]
        grows = head == food
        if head in cells and head not in (snake if grows else snake[:-1]):
            if not grows:
                snake.pop()
            snake.insert(0, head)
            if free := cells.difference(snake):
                if grows:
                    food = choice(tuple(free))
                tick()
                return
        board.create_text(200, 120, text=f"Счёт: {len(snake) - 3}", fill="white", font=("TkDefaultFont", 22))

    window.bind("<KeyPress>", steer)
    window.bind("<KeyPress-q>", lambda event: window.destroy())
    window.bind("<Escape>", lambda event: window.destroy())
    tick()
    window.mainloop()


if __name__ == "__main__":
    play()
