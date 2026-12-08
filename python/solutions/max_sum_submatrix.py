from functools import lru_cache


def max_sum_submatrix(matrix, k):
    """Return the largest nonempty rectangle sum at most k, or negative infinity if none exists."""
    # Time complexity: O(rows² × columns²) for one prefix-sum calculation per candidate rectangle.
    # Space complexity: O(rows × columns) for the prefix sums.
    rows = len(matrix)
    columns = len(matrix[0]) if rows else 0

    @lru_cache(maxsize=None)
    def prefix_sum(height, width):
        if height == 0 or width == 0:
            return 0
        else:
            above = prefix_sum(height - 1, width)
            left = prefix_sum(height, width - 1)
            counted_twice = prefix_sum(height - 1, width - 1)
            return above + left - counted_twice + matrix[height - 1][width - 1]

    return _best_rectangle(rows, columns, k, prefix_sum)


def max_sum_submatrix_bottom_up(matrix, k):
    """Return the largest nonempty rectangle sum at most k, or negative infinity if none exists."""
    # Time complexity: O(rows² × columns²) for one prefix-sum calculation per candidate rectangle.
    # Space complexity: O(rows × columns) for the prefix sums.
    rows = len(matrix)
    columns = len(matrix[0]) if rows else 0
    prefix_sum = [[0] * (columns + 1) for _ in range(rows + 1)]

    for height in range(rows + 1):
        for width in range(columns + 1):
            if height == 0 or width == 0:
                prefix_sum[height][width] = 0
            else:
                above = prefix_sum[height - 1][width]
                left = prefix_sum[height][width - 1]
                counted_twice = prefix_sum[height - 1][width - 1]
                prefix_sum[height][width] = above + left - counted_twice + matrix[height - 1][width - 1]

    return _best_rectangle(rows, columns, k, lambda height, width: prefix_sum[height][width])


def _best_rectangle(rows, columns, k, prefix_sum):
    best_sum = float("-inf")
    for top in range(rows):
        for bottom in range(top + 1, rows + 1):
            for left in range(columns):
                for right in range(left + 1, columns + 1):
                    through_right = prefix_sum(bottom, right) - prefix_sum(top, right)
                    before_left = prefix_sum(bottom, left) - prefix_sum(top, left)
                    rectangle_sum = through_right - before_left
                    if rectangle_sum <= k:
                        best_sum = max(best_sum, rectangle_sum)
    return best_sum


if __name__ == "__main__":
    for solve in (max_sum_submatrix, max_sum_submatrix_bottom_up):
        assert solve([[1, 0, 1], [0, -2, 3]], 2) == 2
        assert solve([[-3, -2]], -4) == -5
        assert solve([[3]], 2) == float("-inf")
