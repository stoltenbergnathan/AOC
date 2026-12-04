from dataclasses import dataclass


@dataclass
class Point:
    row: int
    col: int

class TreeMap:
    def __init__(self, input: list[str]) -> None:
        self.map = input
        self.grids: list[list[Point]] = []

    def in_bounds(self, p: Point) -> bool:
        if (p.row < 0 or p.row >= len(self.map)):
            return False
        
        if p.col < 0 or p.col >= len(self.map[0]):
            return False

        return True

    def in_bounds_l(self, ps: list[Point]) -> bool:
        for p in ps:
            if not self.in_bounds(p):
                return False

        return True

    def get_pos(self, p: Point) -> str:
        return self.map[p.row][p.col]


    def num_squares(self, tl_p: Point) -> int:
        spacing = 1
        count = 0

        while True:
            tr_p = Point(tl_p.row, tl_p.col + spacing)
            lr_p = Point(tr_p.row + spacing, tr_p.col)
            ll_p = Point(tl_p.row + spacing, tl_p.col)

            if not self.in_bounds_l([tr_p, lr_p, ll_p]):
                return count

            if self.get_pos(tl_p) == '#' and self.get_pos(tr_p) == '#' and self.get_pos(lr_p) == '#' and self.get_pos(ll_p) == '#':
                count += 1

            spacing += 1

    def get_grid_aligned_trees(self) -> int:
        count = 0
        for i, row in enumerate(self.map):
            for j, col, in enumerate(row):
                if col == '#':
                    count += self.num_squares(Point(i, j))

        return count

def read_file(file_name: str) -> list[str]:
    fs = open(file_name)
    return [f.strip() for f in fs.readlines()]

def main():
    FILE = 'input.txt'
    tm = TreeMap(read_file(FILE))
    print(tm.get_grid_aligned_trees())

if __name__ == "__main__":
    main()