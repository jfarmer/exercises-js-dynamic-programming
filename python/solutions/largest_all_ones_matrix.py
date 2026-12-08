from functools import lru_cache


def largest_all_ones_matrix(matrix):
    """Return the side length of the largest square made entirely of ones."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(rows × columns) for one answer per cell.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])

    # side_ending_at(row, column) = largest square side with its bottom-right corner here.
    @lru_cache(maxsize=None)
    def side_ending_at(row, column):
        if matrix[row][column] == 0:
            return 0
        elif row == 0 or column == 0:
            return 1
        else:
            above = side_ending_at(row - 1, column)
            left = side_ending_at(row, column - 1)
            upper_left = side_ending_at(row - 1, column - 1)
            return 1 + min(above, left, upper_left)

    return max(side_ending_at(row, column) for row in range(rows) for column in range(columns))


def largest_all_ones_matrix_bottom_up(matrix):
    """Return the side length of the largest square made entirely of ones."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(rows × columns) for one answer per cell.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])
    # side_ending_at[row][column] = largest square side with its bottom-right corner here.
    side_ending_at = [[0] * columns for _ in range(rows)]

    for row in range(rows):
        for column in range(columns):
            if matrix[row][column] == 0:
                side_ending_at[row][column] = 0
            elif row == 0 or column == 0:
                side_ending_at[row][column] = 1
            else:
                above = side_ending_at[row - 1][column]
                left = side_ending_at[row][column - 1]
                upper_left = side_ending_at[row - 1][column - 1]
                side_ending_at[row][column] = 1 + min(above, left, upper_left)

    return max(side_ending_at[row][column] for row in range(rows) for column in range(columns))


if __name__ == "__main__":
    for solve in (largest_all_ones_matrix, largest_all_ones_matrix_bottom_up):
        assert solve([[1, 1, 0], [1, 1, 1]]) == 2
        assert solve([[0, 1], [1, 1]]) == 1
