from dataclasses import dataclass
from itertools import product

@dataclass
class Matrix:
    matrix: list[list[int]]


def get_input(file: str) -> list[str]:
    with open(file) as f:
        return f.readlines()

def parse_line(line: str) -> Matrix:
    gaps = line.split(' ')
    light_diagram: list[int] = [0 if s == '.' else 1 for s in gaps[0].replace('[', '').replace(']', '')]
    buttons: list[list[int]] = []

    for b in gaps[1:len(gaps) - 1]:
        mask = [0 for _ in light_diagram]
        toggled = [int(s) for s in b.replace('(', '').replace(')', '').replace(',', '')]
        for t in toggled:
            mask[t] = 1
        buttons.append(mask)
    buttons.append(light_diagram)
    
    num_rows = len(light_diagram)
    num_cols = len(buttons)
        
    grid = [[0] * num_cols for _ in range(num_rows)]
    
    for r in range(num_rows):
        for c in range(num_cols):
            grid[r][c] = buttons[c][r]
            
    return Matrix(matrix=grid)

def gaussian_elimination(matrix: list[list[int]]):
    rows = len(matrix)
    cols = len(matrix[0])
    pivot_row = 0
    
    for col in range(cols - 1):
        if pivot_row >= rows: break
        
        candidate = -1
        for r in range(pivot_row, rows):
            if matrix[r][col] == 1:
                candidate = r
                break
        
        if candidate == -1:
            continue
            
        matrix[pivot_row], matrix[candidate] = matrix[candidate], matrix[pivot_row]
        
        for r in range(pivot_row + 1, rows):
            if matrix[r][col] == 1:
                matrix[r] = [x ^ y for x, y in zip(matrix[r], matrix[pivot_row])]
        
        pivot_row += 1

    return matrix

def solve_for_min_presses(matrix: list[list[int]]) -> int:
    rows = len(matrix)
    cols = len(matrix[0])
    
    # 1. Identify Pivot and Free Variables
    
    # pivot_map maps the row index to the column index of its leading '1'
    # {0: 0, 1: 1, 2: 2, ...} if no free variables
    pivot_map: dict[int, int] = {}
    pivot_cols: list[int] = []
    
    current_row = 0
    # Iterate through columns (excluding the target column)
    for c in range(cols - 1):
        # Check if the current row has a '1' in this column
        if current_row < rows and matrix[current_row][c] == 1:
            pivot_map[current_row] = c
            pivot_cols.append(c)
            current_row += 1
    
    # All non-pivot columns are Free Variables
    free_cols: list[int] = [c for c in range(cols - 1) if c not in pivot_cols]
    num_free = len(free_cols)
    
    min_presses = float('inf')
    
    # 2. Iterate through all combinations of Free Variables
    # product([0, 1], repeat=2) gives (0, 0), (0, 1), (1, 0), (1, 1)
    for free_setting in product([0, 1], repeat=num_free):
        
        # Initialize the solution vector (x) for this combination
        # x will hold the final press count for all buttons
        x = [0] * (cols - 1)
        
        # Set the Free Variables based on the current combination
        current_presses = 0
        for i in range(num_free):
            col_index = free_cols[i]
            x[col_index] = free_setting[i]
            current_presses += free_setting[i]
            
        # 3. Back Substitution to solve for Pivot Variables
        
        # Iterate backwards through the pivot rows
        # The lowest pivot row (last step of the staircase) solves first
        
        # The number of pivot rows is the rank of the matrix
        num_pivot_rows = len(pivot_cols)
        
        for r in range(num_pivot_rows - 1, -1, -1):
            
            pivot_c = pivot_map[r] # The column we are solving for
            target = matrix[r][-1] # The last column (b)
            
            # The equation for this row 'r' is:
            # 1*x[pivot_c] + (sum of all other coefficients * their variables) = target
            
            # Calculate the current sum (contribution from solved variables/free variables)
            sum_other_vars = 0
            for c in range(pivot_c + 1, cols - 1): # Only look at columns to the right of the pivot
                # We need to compute (coefficient * variable value) modulo 2
                sum_other_vars = (sum_other_vars + (matrix[r][c] * x[c])) % 2
            
            # Now solve for the pivot variable x[pivot_c]:
            # x[pivot_c] = target - sum_other_vars (all modulo 2)
            # Since -1 == 1 mod 2:
            x_pivot = (target - sum_other_vars + 2) % 2
            
            x[pivot_c] = x_pivot
            current_presses += x_pivot
            
        # 4. Check for Minimum
        min_presses = min(min_presses, current_presses)
        
    return int(min_presses)

def main():
    FILE = 'input.txt'
    matrixs = [parse_line(line) for line in get_input(FILE)]
    ans: list[int] = []
    for m in matrixs:
        ans.append(solve_for_min_presses(gaussian_elimination(m.matrix)))
    print(sum(ans))



if __name__ == "__main__":
    main()
