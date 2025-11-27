def convert_to_notation(column, row):
    return chr(ord('a') + column) + str(row + 1)

def is_position_valid(column, row):
    return 0 <= column < 8 and 0 <= row < 8

def is_position_under_attack(column, row, pawn_column, pawn_row):
    return row == pawn_row - 1 and abs(column - pawn_column) == 1

def convert_to_coordinates(position):
    column = ord(position[0]) - ord('a')
    row = int(position[1]) - 1
    return (column, row)

knight_moves = [
    (1, 2),
    (-1, 2),
    (-2, 1),
    (-2, -1),
    (-1, -2),
    (1, -2),
    (2, -1),
    (2, 1)
]

def DFS(current_column, current_row, target_column, target_row,
                    pawn_column, pawn_row, visited_positions, current_path):
    if (current_column, current_row) == (target_column, target_row):
        return current_path

    for move_column, move_row in knight_moves:
        new_column = current_column + move_column
        new_row = current_row + move_row
        new_position = (new_column, new_row)

        if (is_position_valid(new_column, new_row) and
                new_position not in visited_positions and
                not is_position_under_attack(new_column, new_row, pawn_column, pawn_row)):

            visited_positions.add(new_position)
            current_path.append(convert_to_notation(new_column, new_row))
            found_path = DFS(new_column, new_row, target_column, target_row,
                                        pawn_column, pawn_row, visited_positions, current_path)

            if found_path:
                return found_path

            current_path.pop()
            visited_positions.remove(new_position)

    return None


with open('in_SecondLab.txt', 'r') as input_file:
    knight_position = input_file.readline().strip()
    pawn_position = input_file.readline().strip()

knight_col, knight_row = convert_to_coordinates(knight_position)
pawn_col, pawn_row = convert_to_coordinates(pawn_position)
destination_col, destination_row = pawn_col, pawn_row

visited = {(knight_col, knight_row)}
path = [knight_position]
result_path = DFS(knight_col, knight_row, destination_col, destination_row,
                              pawn_col, pawn_row, visited, path)

with open('out_SecondLab.txt', 'w') as output_file:
    for position in result_path:
        output_file.write(position + '\n')