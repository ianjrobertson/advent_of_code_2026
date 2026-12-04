def parse(file_path: str):
    grid = []
    with open(file_path) as f:
        for line in f:
            grid.append(list(line.strip()))
    return grid


grid = parse("day_3_input.txt")

def is_tree(cell):
    return cell == "#"

def get_num_squares(grid):
    num_rows = len(grid)
    num_cols = len(grid[0])
    num_squares = 0
    for i in range(num_rows - 1):
        for j in range(num_cols - 1):
            if not is_tree(grid[i][j]):
                continue
            largest_square = min(num_rows - i, num_cols - j)
            for step in range(1, largest_square):
                if is_tree(grid[i][j + step]) and is_tree(grid[i + step][j]) and is_tree(grid[i + step][j + step]):
                    num_squares += 1
    return num_squares

def get_num_rotated_squares(grid):
    ...

print("===== NUM SQUARES =====")
print(get_num_squares(grid))

print("======= NUM ROTATED SQUARES =======")



        

