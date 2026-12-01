def get_input(file: str) -> str:
    with open(file) as f:
        return f.readline()

def get_ids(input: str) -> list[str]:
    ids: list[str] = []
    ranges = input.split(',')

    for x_range in ranges:
        bounds = x_range.split('-')
        start = int(bounds[0])
        end = int(bounds[1])
        t_ids: list[str] = list(map(str, list(range(start, end + 1))))
        ids.extend(t_ids)
    
    return ids

def invalids_pt1(ids: list[str]) -> int:
    rolling_invalid = 0
    for id in ids:
        midpoint = len(id) // 2
        first = id[:midpoint]
        last = id[midpoint:]
        if first == last:
            rolling_invalid += int(id)
    return rolling_invalid

def invalids_pt2(ids: list[str]) -> int:
    rolling_invalid: set[int] = set()
    for id in ids:
        max = len(id) // 2
        for i in range(1, max + 1):
            if len(id) % i == 0:
                pattern = id[:i]
                pattern *= len(id) // i
                if pattern == id:
                    rolling_invalid.add(int(id))

    return sum(list(rolling_invalid))

def main():
    FILE = "input.txt"
    ids = get_ids(get_input(FILE))

    # print(invalids_pt1(ids))
    print(invalids_pt2(ids))

if __name__ == "__main__":
    main()