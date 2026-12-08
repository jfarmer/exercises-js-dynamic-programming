"""
Given two sequences, return the length of the longest subsequence
they have in common. The longest common subsequence is often
abbreviated LCS.

Example:
longest_common_subsequence(
    ['A', 'B', 'C', 'B', 'E', 'C', 'A'],
    ['B', 'D', 'C', 'A', 'E', 'A']
) # => returns 4 because ['B', 'C', 'E', 'A'] is the LCS
"""

from functools import lru_cache


def longest_common_subsequence(left, right):
    # Time complexity: O(2^(n + m)) for uncached recursion on inputs of lengths n and m.
    # Space complexity: O((n + m)²) for prefix slices held along one recursive path.
    n = len(left)
    m = len(right)

    if n == 0 or m == 0:
        return 0


    # Of course we can write `left[-1]` to get the last element,
    # but we'll use `n` and `m` to parallel the other implementations.
    last_left = left[n - 1]
    last_right = right[m - 1]


    if last_left == last_right:
        return 1 + longest_common_subsequence(left[0:n - 1], right[0:m - 1])
    else:
        return max(
            longest_common_subsequence(left, right[0:m - 1]),
            longest_common_subsequence(left[0:n - 1], right)
        )

def longest_common_subsequence_ref(left, right, n=None, m=None):
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(nm) for one answer per pair of prefix lengths.
    if n is None:
        n = len(left)
    if m is None:
        m = len(right)

    @lru_cache(maxsize=None)
    def lcs(i, j):
        if i == 0 or j == 0:
            return 0
        if left[i - 1] == right[j - 1]:
            return 1 + lcs(i - 1, j - 1)
        return max(lcs(i, j - 1), lcs(i - 1, j))

    return lcs(n, m)


def longest_common_subsequence_bottom_up(left, right):
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(nm) for one answer per pair of prefix lengths.
    n = len(left)
    m = len(right)

    # lcs[i][j] = best common length for left[:i] and right[:j].
    lcs = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if i == 0 or j == 0:
                lcs[i][j] = 0
                continue
            if left[i - 1] == right[j - 1]:
                lcs[i][j] = 1 + lcs[i - 1][j - 1]
                continue
            lcs[i][j] = max(lcs[i][j - 1], lcs[i - 1][j])

    return lcs[n][m]


def longest_common_subsequence_opt(left, right):
    """Carry one row of subsequence lengths along the shorter input."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(n + m) for one row and the recursive call stack.
    n = len(left)
    m = len(right)

    if m > n:
        left, right = right, left
        n, m = m, n

    # row[j] = LCS length of left[:length] and right[:j].
    def common_lengths(length):
        if length == 0:
            return [0] * (m + 1)

        row = common_lengths(length - 1)
        diagonal = 0
        for column, right_value in enumerate(right, 1):
            above = row[column]
            if left[length - 1] == right_value:
                row[column] = diagonal + 1
            else:
                row[column] = max(above, row[column - 1])
            diagonal = above
        return row

    row = common_lengths(n)
    return row[-1]


def longest_common_subsequence_opt_bottom_up(left, right):
    """Carry one row of subsequence lengths along the shorter input."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(min(n, m)) for one row along the shorter input.
    n = len(left)
    m = len(right)

    if m > n:
        left, right = right, left
        n, m = m, n

    # row[j] = LCS length of left[:length] and right[:j].
    for length in range(n + 1):
        if length == 0:
            row = [0] * (m + 1)
        else:
            diagonal = 0
            for column, right_value in enumerate(right, 1):
                above = row[column]
                if left[length - 1] == right_value:
                    row[column] = diagonal + 1
                else:
                    row[column] = max(above, row[column - 1])
                diagonal = above
    return row[-1]


if __name__ == "__main__":
    print('Running sanity checks:')

    # Add some sanity checks here
    test_left = ['A', 'B', 'C', 'B', 'E', 'C', 'A']
    test_right = ['B', 'D', 'C', 'A', 'E', 'A']

    assert longest_common_subsequence(test_left, test_right) == 4
    assert longest_common_subsequence_ref(test_left, test_right) == 4
    assert longest_common_subsequence_bottom_up(test_left, test_right) == 4

    for solve in (longest_common_subsequence_opt, longest_common_subsequence_opt_bottom_up):
        assert solve(test_left, test_right) == 4
        assert solve([], test_right) == 0

    print("All sanity checks passed!")
