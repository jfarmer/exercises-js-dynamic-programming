from functools import lru_cache


def max_snake_path_matrix(matrix):
    """Maximize a nonempty path sum, moving right or down between values at most one apart."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(rows × columns) for one answer per cell.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])

    # best_ending_at(row, column) = largest sum of a snake path ending here.
    @lru_cache(maxsize=None)
    def best_ending_at(row, column):
        cell = matrix[row][column]
        path_sums = [cell]  # Start a new path here.
        if row > 0 and abs(cell - matrix[row - 1][column]) <= 1:
            extend_from_above = cell + best_ending_at(row - 1, column)
            path_sums.append(extend_from_above)
        if column > 0 and abs(cell - matrix[row][column - 1]) <= 1:
            extend_from_left = cell + best_ending_at(row, column - 1)
            path_sums.append(extend_from_left)
        return max(path_sums)

    return max(best_ending_at(row, column) for row in range(rows) for column in range(columns))


def max_snake_path_matrix_bottom_up(matrix):
    """Maximize a nonempty path sum, moving right or down between values at most one apart."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(rows × columns) for one answer per cell.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])
    # best_ending_at[row][column] = largest sum of a snake path ending here.
    best_ending_at = [[0] * columns for _ in range(rows)]

    for row in range(rows):
        for column in range(columns):
            cell = matrix[row][column]
            path_sums = [cell]  # Start a new path here.
            if row > 0 and abs(cell - matrix[row - 1][column]) <= 1:
                extend_from_above = cell + best_ending_at[row - 1][column]
                path_sums.append(extend_from_above)
            if column > 0 and abs(cell - matrix[row][column - 1]) <= 1:
                extend_from_left = cell + best_ending_at[row][column - 1]
                path_sums.append(extend_from_left)
            best_ending_at[row][column] = max(path_sums)

    return max(max(row) for row in best_ending_at)


if __name__ == "__main__":
    for solve in (max_snake_path_matrix, max_snake_path_matrix_bottom_up):
        assert solve([[2, 3, 9], [8, 3, 4]]) == 12
        assert solve([[-3, -2]]) == -2
