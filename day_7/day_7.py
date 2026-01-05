def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        grid = [
            list(line.strip())
            for line in lines
        ]
    return grid


def count_splits(grid):
    total_splits = 0
    start_col = grid[0].index('S')
    active_beams = {start_col}
    max_col_index = len(grid[0]) - 1

    for row in range(1, len(grid)):
        next_beams = set()

        for col in active_beams:
            if 0 <= col <= max_col_index: # Ensure column index is within bounds
                cell = grid[row][col]
                if cell == "^":
                    total_splits += 1

                    left_pos = col - 1
                    right_pos = col + 1

                    if left_pos >= 0:
                        next_beams.add(left_pos)
                    if right_pos <= max_col_index:
                        next_beams.add(right_pos)
                elif cell == ".":
                    next_beams.add(col)
        active_beams = next_beams
        if not active_beams:
            break

    return total_splits

def count_timelines(grid):
    start_col = grid[0].index('S')
    timelines_at_pos = {start_col: 1}
    max_col_index = len(grid[0]) - 1
    
    for row in range(1, len(grid)):
        next_timeline = {}

        for col, count in timelines_at_pos.items():
            if 0 <= col <= max_col_index: # Ensure column index is within bounds
                cell = grid[row][col]

                if cell == "^":

                    left_pos = col - 1
                    right_pos = col + 1

                    if left_pos >= 0:
                        next_timeline[left_pos] = next_timeline.get(left_pos, 0) + count
                    if right_pos <= max_col_index:
                        next_timeline[right_pos] = next_timeline.get(right_pos, 0) + count
                
                elif cell == ".":
                    next_timeline[col] = next_timeline.get(col, 0) + count
        timelines_at_pos = next_timeline
        if not timelines_at_pos:
            break

    return sum(timelines_at_pos.values())


grid = read_lines("AoC_2025/day_7/test_data.txt")
split_count = count_splits(grid)
print("Total Splits:", split_count)
timelines_count = count_timelines(grid)
print("Timelines at positions:", timelines_count)
