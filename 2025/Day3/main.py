def get_input(file: str) -> list[str]:
    with open(file) as f:
        return [t.strip() for t in f.readlines()]

def main():
    FILE = "input.txt"
    banks = get_input(FILE)
    joltage = 0

    for bank in banks:
        num_bank = [int(num) for num in bank]
        num_bank.sort()
        largest = num_bank[-1]
        da_index = bank.find(str(largest))
        if da_index != len(bank) - 1:
            num_bank2 = [int(num) for num in bank[da_index + 1:]]
            num_bank2.sort()
            largest2 = num_bank2[-1]
            max_joltage = int(str(largest) + str(largest2))
            joltage += max_joltage
        else:
            largest = num_bank[-2]
            da_index = bank.find(str(largest))
            num_bank2 = [int(num) for num in bank[da_index + 1:]]
            num_bank2.sort()
            largest2 = num_bank2[-1]
            max_joltage = int(str(largest) + str(largest2))
            joltage += max_joltage
        print(joltage)

def main2():
    FILE = "input.txt"
    banks = get_input(FILE)
    joltage: list[int] = []

    for bank in banks:
        num_bank = [int(num) for num in bank]
        big_num = ""
        start_pos = 0
        for i in range(11, -1, -1):
            window = num_bank[start_pos:len(num_bank) - i]
            da_num = max(window)
            start_pos = start_pos + window.index(da_num) + 1
            big_num += str(da_num)
            if len(big_num) == 12:
                break
        joltage.append(int(big_num))
    
    # print(joltage)
    print(sum(joltage))


if __name__ == "__main__":
    main2()