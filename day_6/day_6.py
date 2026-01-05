import operator

def parse_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
        # The last line contains the operators
        operators = lines[-1].split()
        # All lines before the last one are numeric data
        data_lines = lines[:-1]

        # 4. Parse Numeric Data Rows (Rows -> Matrix of Integers)
        numeric_matrix = []
        for line in data_lines:
            try:
                row_of_ints = [int(val) for val in line.split()]
                numeric_matrix.append(row_of_ints)
            except ValueError:
                print("Error: Non-integer value found in data rows.")
                return []

    return data_lines, operators, numeric_matrix

def calculate_columns(operators, numeric_matrix):
    # zip(*) converts the matrix from row-major to column-major order.
    columns_of_numbers = [list(col) for col in zip(*numeric_matrix)]
    op_map = {
        '*': operator.mul,
        '+': operator.add}
    
    result = 0
    # zip() to pair the correct column with its operator
    for numbers, op_symbol in zip(columns_of_numbers, operators):
        
        # Get the operation function from the map
        op_func = op_map.get(op_symbol)

        # Start the sequential calculation with the first number
        current_result = numbers[0]
        
        # Apply the operator to the rest of the numbers in the column
        for number in numbers[1:]:
            current_result = op_func(current_result, number)
            
        result += current_result

    return result

data_lines, operators, numeric_matrix = parse_txt("AoC_2025/day_6/test_data.txt")
# print(data_lines)
final_result = calculate_columns(operators, numeric_matrix)
print("Final Result:", final_result)