def get_input(file: str) -> list[list[str]]:
    with open(file) as f:
        return [[c for c in t.strip()] for t in f.readlines()]

class Map:
    def __init__(self, map: list[list[str]]) -> None:
        self._map = map
        self.y_max = len(map)
        self.x_max = len(map[0])
        self.moveable: list[tuple[int, int]] = []

    def adjacent_rolls(self, x: int, y: int) -> int:
        adjacent_rolls: list[str] = []
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue

                new_x = x + dx
                new_y = y + dy

                if 0 <= new_x < self.x_max and 0 <= new_y < self.y_max:
                    adjacent_rolls.append(self._map[new_y][new_x])
        
        return adjacent_rolls.count("@")


    def get_movable_rolls(self) -> int:
        moveable = 0
        for y in range(self.y_max):
            for x in range(self.x_max):
                if self._map[y][x] == "@" and self.adjacent_rolls(x, y) < 4:
                    moveable += 1
                    self.moveable.append((x, y))
        
        return moveable
    
    def remove_movable(self) -> int:
        removed = 0
        for y in range(self.y_max):
            for x in range(self.x_max):
                if self._map[y][x] == "@" and self.adjacent_rolls(x, y) < 4:
                    removed += 1
                    self.moveable.append((x, y))
        
        if removed == 0:
            return removed
        
        self.remove_movable_from_map()
        
        return self.remove_movable() + removed

    def remove_movable_from_map(self):
        for point in self.moveable:
            self._map[point[1]][point[0]] = "."
        self.moveable.clear()

    def map_moveable(self):
        for point in self.moveable:
            self._map[point[1]][point[0]] = "X"
    
    def print(self):
        for row in self._map:
            print(row)
    

def main():
    FILE = 'input.txt'
    map = get_input(FILE)
    m = Map(map)
    print(m.remove_movable())

if __name__ == "__main__":
    main()