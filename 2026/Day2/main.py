def read_file(file_name: str) -> str:
    fs = open(file_name)
    return fs.readline()

def color_to_pos(color: str) -> int:
    if color == 'r': return 0
    if color == 'o': return 1
    if color == 'y': return 2
    if color == 'g': return 3
    if color == 'b': return 4
    if color == 'v': return 5
    raise(Exception('Invalid Color'))

def get_distance(current: int, next: int) -> int:
    dist = next - current

    if dist == 0:
        return 6
    elif dist < 0:
        return dist + 6
    else:
        return dist

def get_max_dist(program: str) -> int:
    travelled = 0
    last_on = 'r'
    new_program = ''
    while program != '':
        if 'r' in program:
            last_on = 'r'
            travelled += get_distance(color_to_pos(last_on), color_to_pos('r'))

            program = program.replace('r', '', 1)
            new_program += 'r'
        
        elif 'v' in program:
            travelled += get_distance(color_to_pos(last_on), color_to_pos('v'))

            last_on = 'v'
            program = program.replace('v', '', 1)
            new_program += 'v'

        elif 'b' in program:
            travelled += get_distance(color_to_pos(last_on), color_to_pos('b'))

            last_on = 'b'
            program = program.replace('b', '', 1)
            new_program += 'b'

        elif 'g' in program:
            travelled += get_distance(color_to_pos(last_on), color_to_pos('g'))

            last_on = 'g'
            program = program.replace('g', '', 1)
            new_program += 'g'

        elif 'y' in program:
            travelled += get_distance(color_to_pos(last_on), color_to_pos('y'))

            last_on = 'y'
            program = program.replace('y', '', 1)
            new_program += 'y'

        elif 'o' in program:
            travelled += get_distance(color_to_pos(last_on), color_to_pos('o'))

            last_on = 'o'
            program = program.replace('o', '', 1)
            new_program += 'o'

        else:
            raise(Exception('Ran Out'))

    print(new_program)
    return travelled
        

def run(program: str) -> int:
    current = 0
    steps_taken: list[int] = []
    for step in program:
        next_step = color_to_pos(step)
        steps_taken.append(get_distance(current, next_step))
        current = next_step
    return sum(steps_taken)


def main():
    FILE = 'input.txt'
    program = read_file(FILE)
    print(get_max_dist(program))

if __name__ == "__main__":
    main()