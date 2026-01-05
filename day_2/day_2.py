def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.read()
    return lines

# part 1
def generate_invalid_ids(max_id):
    invalid_ids = set()
    max_digits = len(str(max_id)) 
    max_base_length = max_digits // 2

    for N in range(1, max_base_length + 1):
        start_d = 10**(N - 1)
        end_d = 10**N - 1

        for d in range(start_d, end_d + 1):
            base_str = str(d)
            invalid_id_str = base_str + base_str
            invalid_id = int(invalid_id_str)

            if invalid_id > max_id:
                break

            invalid_ids.add(invalid_id)
    return invalid_ids

# part 2
def generate_invalid_ids_modified(max_id):
    invalid_ids = set()
    max_digits = len(str(max_id)) 

    # Iterate through all possible base lengths (N)
    for N in range(1, max_digits): 
        # Calculate the maximum number of repeats (R) for this length N
        # R must be at least 2
        max_R = max_digits // N
        if max_R < 2:
            break  # Base is too long to repeat at least twice

        # We can stop checking repeats after R=max_R because the next repeat
        # R + 1 will result in a number longer than max_id.
        for R in range(2, max_R + 1):
            
            # --- Determine the smallest and largest valid base (d) for this (N, R) pair ---
            
            # 1. The smallest possible base is 10^(N-1) (e.g., 10 for N=2)
            start_d = 10**(N - 1)
            
            # 2. The largest possible invalid ID length is N * R.
            # We can calculate the maximum base number (d) that, when repeated R times, 
            # does not exceed max_id.
            
            # Max base number d must satisfy: int(str(d) * R) <= max_id
            
            # Find the largest integer 'd' such that d * (10**(N*(R-1)) + ... + 1) <= max_id
            
            # A simpler, more efficient check:
            # If the generated ID length is exactly max_digits, we need to find the max base.
            if N * R == max_digits:
                # We can determine the upper limit for d by taking the first N digits of max_id
                # and comparing it to the first N digits of the generated ID.
                # max_id must be compared directly against the generated ID
                
                # To calculate the max base 'd_limit' efficiently:
                # Example: max_id=121212. N=2, R=3. max_digits=6.
                # We are looking for ddd <= 121212.
                
                # Pre-calculate the repeating sequence factor (e.g., 10101 for R=3, N=2)
                # This factor is (10^N*R - 1) / (10^N - 1)
                rep_factor = int('1' * R) if N == 1 else sum(10**(i * N) for i in range(R))

                d_limit = max_id // rep_factor # integer division gives us the safe upper bound
                
                end_d = min(10**N - 1, d_limit) 
            
            # If the generated ID length is LESS than max_digits, all bases are valid up to 10^N - 1
            else: 
                end_d = 10**N - 1
                
            # --- Now iterate only over the valid base numbers ---
            # We only need to iterate if the calculated start_d is not already > end_d
            for d in range(start_d, end_d + 1):
                base_str = str(d)
                invalid_id_str = base_str * R
                invalid_id = int(invalid_id_str)
                
                # We already determined the bounds, but an explicit check is safest against float errors
                if invalid_id <= max_id:
                    invalid_ids.add(invalid_id)
                # No need for an 'else break' here because we calculated end_d to prevent overflow.

    return invalid_ids


def count_invalid_ids(input_string):
    ranges = []
    max_id = 0
    range_strings = input_string.split(',')
    
    for r_str in range_strings:
        start_str, end_str = r_str.split('-')
        start = int(start_str)
        end = int(end_str)
        
        ranges.append((start, end))
        if end > max_id:
            max_id = end

    invalid_ids = generate_invalid_ids_modified(max_id)

    count = 0
    
    # Check each generated invalid ID against all ranges
    for invalid_id in invalid_ids:
        for start, end in ranges:
            if start <= invalid_id <= end:
                count += invalid_id
                # Move to the next invalid ID once a match is found
                break
                
    return count
    
    
puzzle_input = read_txt("AoC_2025/day_2/test_data.txt")
print(puzzle_input)
result = count_invalid_ids(puzzle_input)
print(f"Total count of invalid IDs: {result}")