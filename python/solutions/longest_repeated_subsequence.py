from functools import lru_cache


def longest_repeated_subsequence(s):
    """Return the longest common subsequence of s with itself using distinct matching positions."""
    # Time complexity: O(n²) for constant work per pair of positions in the string.
    # Space complexity: O(n²) for one answer per pair of positions.
    n = len(s)

    # longest(left, right) = LCS length of s[:left] and s[:right] with distinct indices in each match.
    @lru_cache(maxsize=None)
    def longest(left, right):
        if left == 0 or right == 0:
            return 0
        elif left != right and s[left - 1] == s[right - 1]:
            return 1 + longest(left - 1, right - 1)
        else:
            skip_left = longest(left - 1, right)
            skip_right = longest(left, right - 1)
            return max(skip_left, skip_right)

    return longest(n, n)


def longest_repeated_subsequence_bottom_up(s):
    """Return the longest common subsequence of s with itself using distinct matching positions."""
    # Time complexity: O(n²) for constant work per pair of positions in the string.
    # Space complexity: O(n²) for one answer per pair of positions.
    n = len(s)

    # longest[left][right] = LCS length of s[:left] and s[:right] with distinct indices in each match.
    longest = [[0] * (n + 1) for _ in range(n + 1)]

    for left in range(n + 1):
        for right in range(n + 1):
            if left == 0 or right == 0:
                longest[left][right] = 0
            elif left != right and s[left - 1] == s[right - 1]:
                longest[left][right] = 1 + longest[left - 1][right - 1]
            else:
                skip_left = longest[left - 1][right]
                skip_right = longest[left][right - 1]
                longest[left][right] = max(skip_left, skip_right)

    return longest[n][n]


def longest_repeated_subsequence_opt(s):
    """Carry one row of matching lengths, excluding matches at identical positions."""
    # Time complexity: O(n²) for constant work per pair of positions in the string.
    # Space complexity: O(n) for one row and the recursive call stack.
    n = len(s)

    left = right = s

    # row[j] = common length of s[:length] and s[:j] using distinct matching indices.
    def repeated_lengths(length):
        if length == 0:
            return [0] * (n + 1)

        row = repeated_lengths(length - 1)
        diagonal = 0
        for column, right_value in enumerate(right, 1):
            above = row[column]
            if length != column and left[length - 1] == right_value:
                row[column] = diagonal + 1
            else:
                row[column] = max(above, row[column - 1])
            diagonal = above
        return row

    row = repeated_lengths(n)
    return row[-1]


def longest_repeated_subsequence_opt_bottom_up(s):
    """Carry one row of matching lengths, excluding matches at identical positions."""
    # Time complexity: O(n²) for constant work per pair of positions in the string.
    # Space complexity: O(n) for one row.
    n = len(s)

    left = right = s

    # row[j] = common length of s[:length] and s[:j] using distinct matching indices.
    for length in range(n + 1):
        if length == 0:
            row = [0] * (n + 1)
        else:
            diagonal = 0
            for column, right_value in enumerate(right, 1):
                above = row[column]
                if length != column and left[length - 1] == right_value:
                    row[column] = diagonal + 1
                else:
                    row[column] = max(above, row[column - 1])
                diagonal = above
    return row[-1]


if __name__ == "__main__":
    for solve in (
        longest_repeated_subsequence, longest_repeated_subsequence_bottom_up,
        longest_repeated_subsequence_opt, longest_repeated_subsequence_opt_bottom_up,
    ):
        assert solve("aabebcdd") == 3
        assert solve("abc") == 0
