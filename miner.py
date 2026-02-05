from random import randint


class Cell:
    def __init__(self, around_mines=0, mine=False):
        self.around_mines = around_mines
        self.mine = mine
        self.fl_open = False


class GamePole:
    def init(self, n, m):
        self.pole = [[None for _ in range(n)] for __ in range(n)]
        mines = set()
        while len(mines) < m:
            x = randint(1, n)
            y = randint(1, n)
            mines.add((x, y))
        for x in range(1, n+1):
            for y in range(1, n+1):
                mines_ar_n = 0
                for i in range(-1, 2):
                    for j in range(-1, 2):
                        if (x+i, y+j) in mines:
                            mines_ar_n += 1
                if (x, y) in mines:
                    mine = True
                else:
                    mine = False
                self.pole[x-1][y-1] = Cell(mines_ar_n, mine)

    def show(self):
        for line in self.pole:
            ln = []
            for cell in line:
                if not cell.fl_open:
                    ln.append('#')
                elif cell.mine:
                    ln.append('*')
                else:
                    ln.append(f'{cell.around_mines}')
            print(' '.join(ln))

    def peak(self):
        print('Введите координаты выбираемой ячейки:')
        x, y = [int(i) for i in input().split()]
        self.pole[x-1][y-1].fl_open = True
        self.show()

    def __init__(self, n, m):
        self.init(n, m)


pole_game = GamePole(3, 3)
pole_game.peak()
