from functools import lru_cache


def longest_common_subarray(arr1, arr2):
    """Return the length of the longest contiguous run shared by both arrays."""
    # Time complexity: O(nm) because each pair of positions takes constant work.
    # Space complexity: O(nm) for one matching length per pair of positions.
    n = len(arr1)
    m = len(arr2)

    # matching_suffix(left, right) = length of the matching run ending at both prefix boundaries.
    @lru_cache(maxsize=None)
    def matching_suffix(left, right):
        if left == 0 or right == 0:
            return 0
        elif arr1[left - 1] == arr2[right - 1]:
            return 1 + matching_suffix(left - 1, right - 1)
        else:
            return 0

    return max(matching_suffix(left, right)
               for left in range(n + 1)
               for right in range(m + 1))


def longest_common_subarray_bottom_up(arr1, arr2):
    """Return the length of the longest contiguous run shared by both arrays."""
    # Time complexity: O(nm) because each pair of positions takes constant work.
    # Space complexity: O(nm) for one matching length per pair of positions.
    n = len(arr1)
    m = len(arr2)

    # matching_suffix[left][right] = length of the matching run ending at both prefix boundaries.
    matching_suffix = [[0] * (m + 1) for _ in range(n + 1)]

    for left in range(n + 1):
        for right in range(m + 1):
            if left == 0 or right == 0:
                matching_suffix[left][right] = 0
            elif arr1[left - 1] == arr2[right - 1]:
                matching_suffix[left][right] = 1 + matching_suffix[left - 1][right - 1]
            else:
                matching_suffix[left][right] = 0

    return max(matching_suffix[left][right]
               for left in range(n + 1)
               for right in range(m + 1))


def _diagonal_starts(rows, columns):
    # Fix the alignment of the arrays, then advance both indices together.
    for row in range(rows):
        yield row, 0
    for column in range(1, columns):
        yield 0, column


def longest_common_subarray_opt(arr1, arr2):
    """Find the longest uninterrupted run of equal values along any diagonal."""
    # Time complexity: O(nm) because each pair of positions takes constant work.
    # Space complexity: O(min(n, m)) for recursive calls along one diagonal.
    n = len(arr1)
    m = len(arr2)

    def scan(row, column, run):
        if row == n or column == m:
            return run
        if arr1[row] == arr2[column]:
            return scan(row + 1, column + 1, run + 1)
        return max(run, scan(row + 1, column + 1, 0))

    return max((scan(row, column, 0)
                for row, column in _diagonal_starts(n, m)), default=0)


def longest_common_subarray_opt_bottom_up(arr1, arr2):
    """Find the longest uninterrupted run of equal values along any diagonal."""
    # Time complexity: O(nm) because each pair of positions takes constant work.
    # Space complexity: O(1) for the current run and the longest run.
    n = len(arr1)
    m = len(arr2)

    longest = 0
    for row, column in _diagonal_starts(n, m):
        run = 0
        while row < n and column < m:
            if arr1[row] == arr2[column]:
                run += 1
                longest = max(longest, run)
            else:
                run = 0
            row += 1
            column += 1
    return longest


if __name__ == "__main__":
    for solve in (
        longest_common_subarray, longest_common_subarray_bottom_up,
        longest_common_subarray_opt, longest_common_subarray_opt_bottom_up,
    ):
        assert solve([1, 2, 3], [0, 1, 2, 9]) == 2
        assert solve([], [3]) == 0
