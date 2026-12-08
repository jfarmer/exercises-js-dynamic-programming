from functools import lru_cache


def chain_matrix(dimensions):
    """Return the fewest scalar multiplications needed for the matrix chain."""
    # Time complexity: O(n³) for up to n split points per interval of an n-matrix chain.
    # Space complexity: O(n²) for one cost per interval.
    matrix_count = len(dimensions) - 1
    if matrix_count <= 0:
        return 0

    # cost(first, last) = fewest multiplications for the chain from first through last.
    @lru_cache(maxsize=None)
    def cost(first, last):
        if first == last:
            return 0
        else:
            cheapest_split = float("inf")
            for split in range(first, last):
                left_cost = cost(first, split)
                right_cost = cost(split + 1, last)
                multiply_results = dimensions[first] * dimensions[split + 1] * dimensions[last + 1]
                cheapest_split = min(cheapest_split, left_cost + right_cost + multiply_results)
            return cheapest_split

    return cost(0, matrix_count - 1)


def chain_matrix_bottom_up(dimensions):
    """Return the fewest scalar multiplications needed for the matrix chain."""
    # Time complexity: O(n³) for up to n split points per interval of an n-matrix chain.
    # Space complexity: O(n²) for one cost per interval.
    matrix_count = len(dimensions) - 1
    if matrix_count <= 0:
        return 0
    # cost[first][last] = fewest multiplications for the chain from first through last.
    cost = [[0] * matrix_count for _ in range(matrix_count)]

    for first in reversed(range(matrix_count)):
        for last in range(first, matrix_count):
            if first == last:
                cost[first][last] = 0
            else:
                cheapest_split = float("inf")
                for split in range(first, last):
                    left_cost = cost[first][split]
                    right_cost = cost[split + 1][last]
                    multiply_results = dimensions[first] * dimensions[split + 1] * dimensions[last + 1]
                    cheapest_split = min(cheapest_split, left_cost + right_cost + multiply_results)
                cost[first][last] = cheapest_split

    return cost[0][matrix_count - 1]


if __name__ == "__main__":
    for solve in (chain_matrix, chain_matrix_bottom_up):
        assert solve([10, 20, 2, 40]) == 1200
        assert solve([3, 4]) == 0
        assert solve([2, 2, 2, 2, 2]) == 24
