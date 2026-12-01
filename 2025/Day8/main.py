from dataclasses import dataclass
from math import sqrt
from itertools import combinations


@dataclass
class Box:
    x: int
    y: int
    z: int

    def __hash__(self) -> int:
        return hash(self.x + self.y + self.z)

@dataclass
class Circuit:
    boxes: set[Box]

    def has_box(self, b: Box) -> bool:
        return b in self.boxes
    
    def combine(self, c2: 'Circuit') -> 'Circuit':
        self.boxes = self.boxes.union(c2.boxes)
        return self
    
    def size(self) -> int:
        return len(self.boxes)


def get_boxes(file_input: list[str]) -> list[Box]:
    boxes: list[Box] = []
    for line in file_input:
        nums = line.split(',')
        boxes.append(Box(int(nums[0]),int(nums[1]),int(nums[2])))
    return boxes

def get_distance(b1: Box, b2: Box) -> float:
    diff = (b1.x - b2.x) ** 2 + (b1.y - b2.y) ** 2 + (b1.z - b2.z) ** 2
    return sqrt(diff)

def generate_distance_map(boxes: list[Box]) -> dict[tuple[Box, Box], float]:
    distances: dict[tuple[Box, Box], float] = {}
    for combo in combinations(boxes, 2):
        distances[combo] = get_distance(combo[0], combo[1])

    return distances

def get_input(file: str) -> list[str]:
    with open(file) as f:
        return f.readlines()

def main1():
    FILE = 'test.txt'
    boxes = get_boxes(get_input(FILE))
    distance_map = generate_distance_map(boxes)
    distance_map = sorted(distance_map.items(), key=lambda kv: (kv[1], kv[0]))

    circuits: list[Circuit] = [Circuit({box}) for box in boxes]

    for pos_connection in distance_map[:1000]:
        box1, box2 = pos_connection[0]
        
        cs: list[Circuit] = []
        for c in circuits:
            if c.has_box(box1) and c.has_box(box2):
                continue
            elif c.has_box(box1):
                cs.append(c)
            elif c.has_box(box2):
                cs.append(c)
        
        for c in cs:
            circuits.remove(c)
        
        if len(cs) != 0:
            circuits.append(cs[0].combine(cs[1]))

    
    ordered_circuits = sorted(circuits, key=lambda c: c.size(), reverse=True)
    t = 1
    for c in ordered_circuits[:3]:
        print(c.size())
        t *= c.size()
    
    print(t)
    
def main2():
    FILE = 'input.txt'
    boxes = get_boxes(get_input(FILE))
    distance_map = generate_distance_map(boxes)
    distance_map = sorted(distance_map.items(), key=lambda kv: (kv[1], kv[0]))

    circuits: list[Circuit] = [Circuit({box}) for box in boxes]

    for pos_connection in distance_map:
        box1, box2 = pos_connection[0]
        
        cs: list[Circuit] = []
        for c in circuits:
            if c.has_box(box1) and c.has_box(box2):
                continue
            elif c.has_box(box1):
                cs.append(c)
            elif c.has_box(box2):
                cs.append(c)
        
        for c in cs:
            circuits.remove(c)
        
        if len(cs) != 0:
            circuits.append(cs[0].combine(cs[1]))
        
        if len(circuits) == 1:
            print(box1.x * box2.x)
            break

if __name__ == "__main__":
    main2()