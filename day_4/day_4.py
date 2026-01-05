def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        grid = [
            list(line.strip())
            for line in lines
        ]
    return grid


def count_rolls(grid):
    total_rolls = 0
    ROWS, COLS = len(grid), len(grid[0])
    # Offsets for the 8-directional Moore neighborhood
    directions = [
        [-1, -1], [-1, 0], [-1, 1], 
        [0, -1],           [0, 1], 
        [1, -1],  [1, 0],  [1, 1]
    ]

    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == '@': 
                adj_rolls_count = 0

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if grid[nr][nc] == '@':
                            adj_rolls_count += 1
                if adj_rolls_count < 4:
                    total_rolls += 1
    return total_rolls    

def single_removal_iteration(grid):
    next_grid = [row[:] for row in grid]
    ROWS, COLS = len(grid), len(grid[0])
    rolls_removed_in_step = 0
    
    # Offsets for the 8-directional Moore neighborhood
    directions = [
        [-1, -1], [-1, 0], [-1, 1], 
        [0, -1],           [0, 1], 
        [1, -1],  [1, 0],  [1, 1]
    ] #

    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == '@': 
                adj_rolls_count = 0

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if grid[nr][nc] == '@':
                            adj_rolls_count += 1
                if adj_rolls_count < 4:
                    next_grid[r][c] = '.' 
                    rolls_removed_in_step += 1

    return next_grid, rolls_removed_in_step

def calculate_max_removals(initial_grid):
    """
    Calculates the total number of rolls removed across all iterations.
    """
    current_grid = initial_grid
    total_removed = 0
    
    # Loop until the stopping condition (0 rolls removed in one step) is met
    while True:
        # Perform one full iteration
        next_grid, removed_count = single_removal_iteration(current_grid)
        
        # Add the rolls removed in this step to the overall total
        total_removed += removed_count
        
        # Check the stopping condition
        if removed_count == 0:
            break
        
        # Update for the next loop
        current_grid = next_grid
        
    return total_removed


grid = read_lines("AoC_2025/day_4/test_data.txt")
total_accessible_rolls = count_rolls(grid)
print(total_accessible_rolls)
max_removals = calculate_max_removals(grid)
print(max_removals)

