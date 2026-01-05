def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            yield line.strip()
            # yield [int(ch) for ch in line.strip()]

def find_max(digit_string):
    max_num = -1
    for TENS_DIGIT in range(9, -1, -1):
        try:
            tens_digit = digit_string.index(str(TENS_DIGIT))
        except ValueError:
            continue

        remainder_string = digit_string[tens_digit + 1:]

        if not remainder_string:
            continue
        max_units_digit = max(int(ch) for ch in remainder_string)
        max_num = TENS_DIGIT * 10 + max_units_digit
        return max_num

def find_max_k(digit_string, k):
    n = len(digit_string)
    drop = n - k  # how many digits we are allowed to throw away
    stack = []

    for digit in digit_string:
        while drop and stack and stack[-1] < digit:
            stack.pop()
            drop -= 1
        stack.append(digit)

    return int("".join(stack[:k]))

def count_joltage():
    total_two_digit = 0
    total_twelve_digit = 0

    for line in read_lines("AoC_2025/day_3/test_data.txt"):
        max_two_digit_num = find_max(line)
        total_two_digit += max_two_digit_num
        max_twelve_digit_num = find_max_k(line, 12)
        total_twelve_digit += max_twelve_digit_num
    return total_two_digit, total_twelve_digit

res = count_joltage()
print(res)