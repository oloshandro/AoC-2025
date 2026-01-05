def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [line.strip() for line in lines]

# part 1
def get_password_zeros(input_data):
    res = 0
    cur_pos = 50

    for input in input_data:
        # 1. Parse the instruction (e.g., 'L25' -> turn='L', distance=25)
        direction = input[0]
        steps = input[1:]

        # 2. Update the current direction based on the turn (L or R)
        if direction == 'L':
            # Turn left
            cur_pos = (cur_pos - int(steps)) % 100
        else:
            cur_pos = (cur_pos + int(steps)) % 100
        
        # 3. Update the position (x, y) based on the new direction and distance    
        if cur_pos == 0:
            res += 1

    return res

# part 2
def get_all_password_zeros(input_data, size=100, start=50):
    """
    Count how many times the position is exactly 0
    while moving on a circular dial [0..size-1],
    starting from `start`, following moves like 'L150', 'R50'.
    """
    cur_pos = start
    res = 0

    for instr in input_data:
        direction = instr[0]
        steps = int(instr[1:])

        if direction == 'L':
            # We move: pos_k = (cur_pos - k) % size, k = 1..steps
            # We want pos_k == 0 -> k ≡ cur_pos (mod size)
            k0 = cur_pos % size
            if k0 == 0:
                k0 = size  # first time we hit 0 is at step = size

            if k0 <= steps:
                # k = k0, k0 + size, k0 + 2*size, ...
                res += 1 + (steps - k0) // size

            cur_pos = (cur_pos - steps) % size

        else:  # 'R'
            # We move: pos_k = (cur_pos + k) % size, k = 1..steps
            # We want pos_k == 0 -> k ≡ -cur_pos (mod size)
            r = (-cur_pos) % size  # same as (size - cur_pos) % size
            if r == 0:
                r = size  # first time we hit 0 is at step = size

            if r <= steps:
                res += 1 + (steps - r) // size

            cur_pos = (cur_pos + steps) % size

    return res



input = read_txt("AoC_2025/day_1/test_data.txt")
zeros_count = get_password_zeros(input)
print(f"Number of times position is 0 (part 1): {zeros_count}") 
all_zeros_count = get_all_password_zeros(input)
print(f"Number of times position is 0 (part 2): {all_zeros_count}")