def get_file_raw(file_name: str) -> list[str]:
    file = open(file_name)
    return file.readlines()

def get_ids(input: list[str]) -> list[int]:
    return [int(s) for s in input]

def create_occurance_dict(input: list[int]) -> dict[int, int]:
    seen: dict[int, int] = {}
    for num in input:
        if num not in seen:
            seen[num] = 0
        seen[num] += 1

    return seen

def get_top_three(input: dict[int, int]) -> list[int]:
    top3: list[int] = list(dict(sorted(input.items(), key=lambda item: item[1])).keys())[0:3]

    if len(top3) != 3:
        raise(Exception('ERROR'))

    return top3


def main():
    FILE_NAME = 'input.txt'
    ids = get_ids(get_file_raw(FILE_NAME))
    inv_count = create_occurance_dict(ids)
    top3 = get_top_three(inv_count)
    print(top3[0] * top3[1] * top3[2])

if __name__ == "__main__":
    main()
