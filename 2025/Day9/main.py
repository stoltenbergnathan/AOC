from dataclasses import dataclass
from itertools import combinations

@dataclass
class Position:
    col: int
    row: int
    
def get_input(file: str) -> list[str]:
    with open(file) as f:
        return f.readlines()

def get_positions(file_input: list[str]) -> list[Position]:
    positions: list[Position] = []
    for line in file_input:
        pos_split = line.split(',')
        positions.append(Position(int(pos_split[0]), int(pos_split[1])))

    return positions

def get_size(pos1:  Position, pos2: Position) -> int:
    return (pos1.col - pos2.col + 1) * (pos1.row - pos2.row + 1)

def main():
    FILE = 'input.txt'
    positions = get_positions(get_input(FILE))
    max_size = 0
    for corners in combinations(positions, 2):
        size = get_size(corners[0], corners[1])
        print(f"pos1: {corners[0]}, pos2: {corners[1]}, size: {size}")
        if size > max_size:
            max_size = size
    print(max_size)



if __name__ == "__main__":
    main()
