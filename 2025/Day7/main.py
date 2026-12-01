from dataclasses import dataclass

@dataclass
class Position:
    row: int
    col: int

def get_input(file: str) -> list[list[str]]:
    with open(file) as f:
        return [[c for c in t.strip()] for t in f.readlines()]

class Map:
    def __init__(self, file_input: list[list[str]]) -> None:
        self.map = file_input
        self.splits: list[Position] = []
    
    def find_S(self) -> Position:
        for i, c in enumerate(self.map[0]):
            if c == "S":
                return Position(0, i)
        
        raise Exception("NO S FOUND")

    
    def get_splits(self, start: Position):
        below = self._below(start)
        if len(below) == 0:
            return
        elif self._no_splitters(below):
            return
        next = self._next_splitter(below)
        if next in self.splits:
            return
        self.splits.append(next)
        for n in self._next_splitters(next):
            self.get_splits(n)
        

    def _below(self, position: Position) -> list[Position]:
        below: list[Position] = []
        for row_i in range(position.row + 1, len(self.map)):
            below.append(Position(row_i, position.col))
        
        return below

    def _no_splitters(self, positions: list[Position]) -> bool:
        for p in positions:
            if self.get_position(p) == "^":
                return False
        return True
    
    def _next_splitter(self, b: list[Position]) -> Position:
        for p in b:
            if self.get_position(p) == '^':
                return p
        
        raise Exception(f"NO S IN {b}")

    def _next_splitters(self, p: Position) -> list[Position]:
        left = Position(p.row, p.col - 1)
        right = Position(p.row, p.col + 1)
        return [left, right]

    def get_position(self, position: Position) -> str:
        return self.map[position.row][position.col]

def main():
    FILE = 'input.txt'
    m = Map(get_input(FILE))
    m.get_splits(m.find_S())
    print(len(m.splits))

if __name__ == "__main__":
    main()