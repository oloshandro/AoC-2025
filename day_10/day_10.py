import re
import itertools
from typing import List, Tuple

def parse_machine(line: str) -> Tuple[List[int], List[List[int]]]:
    """
    Parses a single line of input to extract the number of lights,
    the target configuration, and the button definitions.
    """
    
    # 1. Extract Light Pattern [...]
    match_lights = re.search(r'\[([.#]+)\]', line)
    if not match_lights:
        return None
    light_str = match_lights.group(1)
    
    # Convert pattern to binary vector ('.' -> 0, '#' -> 1)
    target_vector = [1 if c == '#' else 0 for c in light_str]
    num_lights = len(target_vector)

    # 2. Extract Button Definitions (...)
    button_matches = re.findall(r'\(([\d,]+)\)', line)
    button_vectors: List[List[int]] = []

    
    for b_str in button_matches:
        # Create a column vector (list) for this button
        b_vec = [0] * num_lights
        indices = [int(x) for x in b_str.split(',')]
        for idx in indices:
            if idx < num_lights:
                b_vec[idx] = 1
        button_vectors.append(b_vec)

    return target_vector, button_vectors


def build_augmented_matrix(num_lights, target_vector, button_vectors):
    """
    Constructs the augmented matrix [Buttons | Target].
    Rows represent lights, columns represent buttons.
    """
    matrix: List[List[int]] = []
    for r in range(num_lights):
        # The row consists of the r-th bit of every button, followed by the r-th bit of the target
        row = [b[r] for b in button_vectors] + [target_vector[r]]
        matrix.append(row)
    return matrix


# ---------- 3. Gaussian elimination over GF(2) ----------

def gaussian_elimination_gf2(matrix: List[List[int]],
                             num_lights: int,
                             num_buttons: int) -> List[int]:
    """
    Perform Gaussian elimination over GF(2) on the augmented matrix.
    Modifies matrix in-place to row-reduced-ish form.

    Returns:
        pivots: list of length num_buttons;
                pivots[col] = row index of pivot, or -1 if column is free.
    """
    pivot_row = 0
    pivots = [-1] * num_buttons  # column -> row index

    for col in range(num_buttons):
        if pivot_row >= num_lights:
            break

        # Find a row with a 1 in this column at or below pivot_row
        candidates = [r for r in range(pivot_row, num_lights) if matrix[r][col] == 1]
        if not candidates:
            continue  # no pivot in this column -> free variable

        # Bring that row up to the pivot_row
        r_idx = candidates[0]
        matrix[pivot_row], matrix[r_idx] = matrix[r_idx], matrix[pivot_row]

        # Eliminate this column from all other rows
        for r in range(num_lights):
            if r != pivot_row and matrix[r][col] == 1:
                # row_r = row_r XOR row_pivot
                for c in range(col, num_buttons + 1):
                    matrix[r][c] ^= matrix[pivot_row][c]

        pivots[col] = pivot_row
        pivot_row += 1

    return pivots


# ---------- 4. Consistency check ----------

def is_inconsistent(matrix: List[List[int]],
                    num_lights: int,
                    num_buttons: int) -> bool:
    """
    Check if the system A x = b is inconsistent after elimination.
    That happens if some row is [0 0 ... 0 | 1].
    """
    for r in range(num_lights):
        all_zero = all(matrix[r][c] == 0 for c in range(num_buttons))
        if all_zero and matrix[r][num_buttons] == 1:
            return True
    return False


# ---------- 5. Enumerate free vars & minimize presses ----------

def min_presses_from_reduced_matrix(matrix: List[List[int]],
                                    pivots: List[int],
                                    num_buttons: int,
                                    num_lights: int) -> int:
    """
    Given a row-reduced augmented matrix and pivot info,
    try all combinations of free variables (0/1) and find the
    solution vector with minimal number of 1s (button presses).

    Returns:
        minimum number of presses, or float('inf') if none.
    """
    free_cols = [c for c, p in enumerate(pivots) if p == -1]
    pivot_map = {c: p for c, p in enumerate(pivots) if p != -1}

    min_presses = float('inf')

    # Try all assignments of 0/1 to free variables
    for free_vals in itertools.product([0, 1], repeat=len(free_cols)):
        solution = [0] * num_buttons

        # Set free variables
        for fc, val in zip(free_cols, free_vals):
            solution[fc] = val

        # Back-substitute for pivot variables (go right-to-left)
        for col in range(num_buttons - 1, -1, -1):
            if col in pivot_map:
                row = pivot_map[col]
                val = matrix[row][num_buttons]  # RHS
                # subtract (XOR) contributions of already known vars
                for c2 in range(col + 1, num_buttons):
                    if matrix[row][c2] == 1:
                        val ^= solution[c2]
                solution[col] = val

        total_presses = sum(solution)
        if total_presses < min_presses:
            min_presses = total_presses

    return min_presses


# ---------- 6. High-level solver for a single machine ----------

def solve_machine(line: str) -> int:
    """
    Solve one machine description line.
    Returns the minimum number of button presses,
    or float('inf') if impossible.
    """
    target, buttons = parse_machine(line)
    if not target:  # no lights found
        return 0

    num_lights = len(target)
    num_buttons = len(buttons)

    # 1) Build augmented matrix [A | b]
    matrix = build_augmented_matrix(num_lights, target, buttons)

    # 2) Gaussian elimination over GF(2)
    pivots = gaussian_elimination_gf2(matrix, num_lights, num_buttons)

    # 3) Check consistency
    if is_inconsistent(matrix, num_lights, num_buttons):
        return float('inf')

    # 4) Enumerate free vars & find min presses
    return min_presses_from_reduced_matrix(
        matrix, pivots, num_buttons, num_lights
    )


# ---------- 7. Main: read from .txt and run ----------

def main(input_path: str) -> None:
    with open(input_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]

    total_presses = 0

    print(f"{'Machine':<10} | {'Presses'}")
    print("-" * 20)

    for i, line in enumerate(lines, start=1):
        result = solve_machine(line)
        if result == float('inf'):
            print(f"Machine {i:<2} | Impossible")
        else:
            print(f"Machine {i:<2} | {result}")
            total_presses += result

    print("-" * 20)
    print(f"Total      | {total_presses}")


if __name__ == "__main__":
    # Change this to your actual file path
    main("AoC_2025/day_10/test_data.txt")

