from dataclasses import dataclass


def get_input(file: str) -> list[str]:
    with open(file) as f:
        return f.readlines()

@dataclass
class Problem:
    nums: list[int]
    operator: str

    def solve(self) -> int:
        if self.operator == "+":
            total = 0
        else:
            total = 1

        for num in self.nums:
            if self.operator == "+":
                total += num
            else:
                total *= num
        
        return total




class Problems:
    def __init__(self, file_input: list[str]) -> None:
        self.problems: list[Problem] = self._generate_problems2(file_input)

    def _generate_problems(self, file_input: list[str]) -> list[Problem]:
        problems: list[Problem] = []

        for index, line in enumerate(file_input):
            nums = line.split()
            for num_index, num in enumerate(nums):
                if index == 0:
                    problems.append(Problem([int(num)], ""))
                elif index == len(file_input) - 1:
                    problems[num_index].operator = num
                else:
                    problems[num_index].nums.append(int(num))
        
        return problems
    
    def _generate_problems2(self, file_input: list[str]) -> list[Problem]:
        problems: list[Problem] = []
        ranges: list[int] = []

        for i, c in enumerate(file_input[-1]):
            if c != ' ':
                ranges.append(i)
        ranges.append(len(file_input[-1]) + 1)
        
        for i, r in enumerate(ranges[:-1]):
            start = r
            stop = ranges[i + 1] - 1
            nums: list[str] = ["", "", "", ""]
            for z in range(start, stop):
                for line in file_input[:-1]:
                    nums[z - start] += line[z]
            
            p = Problem([int(n.strip()) for n in list(filter(lambda s: s.strip().isdigit(), nums))], file_input[-1][start])
            problems.append(p)
        
        return problems
    
    def solve_and_add(self) -> int:
        total = 0
        for prob in self.problems:
            total += prob.solve()
        
        return total




def main():
    FILE = 'input.txt'
    p = Problems(get_input(FILE))
    print(p.solve_and_add())


if __name__ == "__main__":
    main()