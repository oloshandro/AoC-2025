def parse_input(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        grid = []
        
        for line in lines:
            c, r = map(int, line.split(','))
            grid.append((c, r))
    return grid

# part 1
def find_largest_area(grid):
    max_area = 0
    num_points = len(grid)

    for i in range(num_points):
        for j in range(i + 1, num_points):
            p1 = grid[i]
            p2 = grid[j]

            # Calculate area of rectangle defined by p1 and p2
            # Area = (|x2 - x1| + 1) * (|y2 - y1| + 1)
            width = abs(p2[0] - p1[0]) + 1
            height = abs(p2[1] - p1[1]) + 1
            area = width * height
            max_area = max(max_area, area)
    return max_area
# BF -> TC: O(n^2)




grid = parse_input("AoC_2025/day_9/test_data.txt")
largest_area = find_largest_area(grid)
print("Largest Area:", largest_area)

