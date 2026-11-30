import curses
from random import choice


def play(screen):
    if screen.getmaxyx()[0] < 12 or screen.getmaxyx()[1] < 20:
        return "Нужен терминал размером хотя бы 20×12."
    board = screen.derwin(12, 20, 0, 0)
    cells = {(x, y) for x in range(1, 19) for y in range(1, 11)}
    snake, direction = [(5, 5), (4, 5), (3, 5)], (1, 0)
    arrows = {curses.KEY_UP: (0, -1), curses.KEY_DOWN: (0, 1),
              curses.KEY_LEFT: (-1, 0), curses.KEY_RIGHT: (1, 0)}
    screen.timeout(130)
    while free := cells.difference(snake):
        food = choice(tuple(free))
        while snake[0] != food:
            board.erase()
            board.box()
            board.addch(food[1], food[0], '*')
            for x, y in snake:
                board.addch(y, x, 'O')
            board.refresh()
            key = screen.getch()
            dx, dy = arrows.get(key, direction)
            if (-dx, -dy) != direction:
                direction = dx, dy
            x, y = snake[0]
            head = x + direction[0], y + direction[1]
            body = snake if head == food else snake[:-1]
            if key in (ord('q'), 27) or head not in cells or head in body:
                return f"Счёт: {len(snake) - 3}"
            snake = [head, *body]
    return "Победа!"


if __name__ == '__main__':
    print(curses.wrapper(play))
