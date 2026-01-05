def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [line.strip() for line in lines]

def parse_ranges(range_strings):
    ranges = []
    
    for r_str in range_strings:
        start_str, end_str = r_str.split('-')
        start = int(start_str)
        end = int(end_str)
        ranges.append((start, end))
    return ranges

def count_fresh_ids(id_list, ranges_str):
    ranges = parse_ranges(ranges_str)

    count = 0
    for id in id_list:
        for start, end in ranges:
            if start <= int(id) <= end:
                count += 1
                # Move to the next invalid ID once a match is found
                break
    return count

def count_fresh_ranges(ranges_str):
    ranges = parse_ranges(ranges_str)
    ranges.sort(key=lambda x: x[0])

    merged = []
    current_start, current_end = ranges[0]

    # Iterate and Merge overlapping ranges
    for next_start, next_end in ranges[1:]:
        if next_start <= current_end:
            # Overlap: Extend the current merged range
            current_end = max(current_end, next_end)
        else:
            # No Overlap: Finalize the current merged range and start a new one
            merged.append((current_start, current_end))
            current_start, current_end = next_start, next_end

    # Add the last merged range
    merged.append((current_start, current_end))

    total_count = 0
    for start, end in merged:
        total_count += (end - start + 1)
    return total_count

ranges = read_txt("AoC_2025/day_5/ranges.txt")
id_list = read_txt("AoC_2025/day_5/ids.txt")
fresh_count = count_fresh_ids(id_list, ranges)
print("Number of fresh IDs from the list:", fresh_count)
fresh_ranges =  count_fresh_ranges(ranges)
print("Total number of fresh IDs in the ranges:", fresh_ranges)