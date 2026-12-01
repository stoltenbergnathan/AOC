def get_input(file: str) -> list[str]:
    with open(file) as f:
        return f.readlines()

class Database:
    def __init__(self, file_lines: list[str]) -> None:
        self.ranges, self.ingredients = self._init_db(file_lines)
        
    def _init_db(self, file_lines: list[str]) -> tuple[list[list[int]], list[int]]:
        ranges: list[list[int]] = []
        ingredients: list[int] = []

        half1 = True
        
        for line in file_lines:
            if line == '\n':
                half1 = False
                continue

            if half1:
                start_stop = line.split('-')
                start = int(start_stop[0])
                stop = int(start_stop[1])

                overlapping: list[list[int]] = []
                for range in ranges:
                    if ((start >= range[0] and start <= range[1]) or (stop >= range[0] and stop <= range[1])) or (range[0] >= start and range[1] <= stop):
                        overlapping.append(range)
                
                for overlap in overlapping:
                    ranges.remove(overlap)
                    if overlap[0] < start:
                        start = overlap[0]
                    if overlap[1] > stop:
                        stop = overlap[1]
                
                ranges.append([start, stop])
            else:
                ingredients.append(int(line))
        
        return ranges, ingredients
    
    def num_fresh(self) -> int:
        count = 0
        for ingredient in self.ingredients:
            for range in self.ranges:
                if ingredient >= range[0] and ingredient <= range[1]:
                    count += 1
                    break
        
        return count
    
    def num_can_be_fresh(self) -> int:
        count = 0
        for range in self.ranges:
            count += range[1] - range[0] + 1
        
        return count



def main():
    FILE = 'input.txt'
    db = Database(get_input(FILE))
    print(db.num_can_be_fresh())

if __name__ == "__main__":
    main()