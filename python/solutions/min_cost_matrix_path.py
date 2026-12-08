from functools import lru_cache


def min_cost_matrix_path(matrix):
    """Return the cheapest right-and-down path from the first cell to the last."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(rows × columns) for one answer per cell.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])

    # cost_to(row, column) = cheapest path from the top-left corner to this cell.
    @lru_cache(maxsize=None)
    def cost_to(row, column):
        cell_cost = matrix[row][column]
        if row == 0 and column == 0:
            return cell_cost
        elif row == 0:
            return cell_cost + cost_to(row, column - 1)
        elif column == 0:
            return cell_cost + cost_to(row - 1, column)
        else:
            from_above = cost_to(row - 1, column)
            from_left = cost_to(row, column - 1)
            return cell_cost + min(from_above, from_left)

    return cost_to(rows - 1, columns - 1)


def min_cost_matrix_path_bottom_up(matrix):
    """Return the cheapest right-and-down path from the first cell to the last."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(rows × columns) for one answer per cell.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])
    # cost_to[row][column] = cheapest path from the top-left corner to this cell.
    cost_to = [[0] * columns for _ in range(rows)]

    for row in range(rows):
        for column in range(columns):
            cell_cost = matrix[row][column]
            if row == 0 and column == 0:
                cost_to[row][column] = cell_cost
            elif row == 0:
                cost_to[row][column] = cell_cost + cost_to[row][column - 1]
            elif column == 0:
                cost_to[row][column] = cell_cost + cost_to[row - 1][column]
            else:
                from_above = cost_to[row - 1][column]
                from_left = cost_to[row][column - 1]
                cost_to[row][column] = cell_cost + min(from_above, from_left)

    return cost_to[rows - 1][columns - 1]


def min_cost_matrix_path_opt(matrix):
    """Keep one row of path costs along the shorter dimension."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(rows + columns) for the call stack and one row of costs.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])

    # costs[column] = cheapest path ending in this row at column.
    def costs_after_rows(height):
        if height == 0:
            costs = [float("inf")] * columns
            costs[0] = 0
            return costs

        costs = costs_after_rows(height - 1)
        for column in range(columns):
            from_above = costs[column]
            from_left = costs[column - 1] if column else float("inf")
            costs[column] = matrix[height - 1][column] + min(from_above, from_left)
        return costs

    costs = costs_after_rows(rows)
    return costs[-1]


def min_cost_matrix_path_opt_bottom_up(matrix):
    """Keep one row of path costs along the shorter dimension."""
    # Time complexity: O(rows × columns) for constant work per cell.
    # Space complexity: O(columns) for one row of costs.
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    columns = len(matrix[0])

    # costs[column] = cheapest path ending in this row at column.
    for height in range(rows + 1):
        if height == 0:
            costs = [float("inf")] * columns
            costs[0] = 0
        else:
            for column in range(columns):
                from_above = costs[column]
                from_left = costs[column - 1] if column else float("inf")
                costs[column] = matrix[height - 1][column] + min(from_above, from_left)
    return costs[-1]


if __name__ == "__main__":
    for solve in (
        min_cost_matrix_path, min_cost_matrix_path_bottom_up,
        min_cost_matrix_path_opt, min_cost_matrix_path_opt_bottom_up,
    ):
        assert solve([[1, 8, 1], [2, 3, 1]]) == 7
        assert solve([[4], [-2]]) == 2
