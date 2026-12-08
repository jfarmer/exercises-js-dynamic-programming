from functools import lru_cache


def edit_distance(str1, str2):
    """Compute edits on the literal source and target prefixes."""
    # Time complexity: O(nm(n + m)) because each prefix pair can copy slices of lengths up to n and m.
    # Space complexity: O((n + m)²) for live prefix slices and memoized answers.
    # Each pair of prefix lengths identifies one subproblem in these inputs.
    memo = {}

    def edits(source, target):
        n = len(source)
        m = len(target)
        if (n, m) in memo:
            return memo[n, m]

        if n == 0:
            return m
        if m == 0:
            return n
        if source[-1] == target[-1]:
            memo[n, m] = edits(source[:-1], target[:-1])
            return memo[n, m]

        delete_last = 1 + edits(source[:-1], target)
        insert_last = 1 + edits(source, target[:-1])
        replace_last = 1 + edits(source[:-1], target[:-1])
        memo[n, m] = min(delete_last, insert_last, replace_last)
        return memo[n, m]

    return edits(str1, str2)


def edit_distance_ref(str1, str2):
    """Return the fewest single-character edits that turn str1 into str2."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(nm) for one answer per pair of prefix lengths.
    n = len(str1)
    m = len(str2)

    # edits(left, right) = fewest edits from str1[:left] to str2[:right].
    @lru_cache(maxsize=None)
    def edits(left, right):
        if left == 0:
            return right
        elif right == 0:
            return left
        elif str1[left - 1] == str2[right - 1]:
            return edits(left - 1, right - 1)
        else:
            delete_last = 1 + edits(left - 1, right)
            insert_last = 1 + edits(left, right - 1)
            replace_last = 1 + edits(left - 1, right - 1)
            return min(delete_last, insert_last, replace_last)

    return edits(n, m)


def edit_distance_bottom_up(str1, str2):
    """Return the fewest single-character edits that turn str1 into str2."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(nm) for one answer per pair of prefix lengths.
    n = len(str1)
    m = len(str2)

    # edits[left][right] = fewest edits from str1[:left] to str2[:right].
    edits = [[0] * (m + 1) for _ in range(n + 1)]

    for left in range(n + 1):
        for right in range(m + 1):
            if left == 0:
                edits[left][right] = right
            elif right == 0:
                edits[left][right] = left
            elif str1[left - 1] == str2[right - 1]:
                edits[left][right] = edits[left - 1][right - 1]
            else:
                delete_last = 1 + edits[left - 1][right]
                insert_last = 1 + edits[left][right - 1]
                replace_last = 1 + edits[left - 1][right - 1]
                edits[left][right] = min(delete_last, insert_last, replace_last)

    return edits[n][m]


def edit_distance_opt(str1, str2):
    """Carry one row of edit costs and save the old diagonal before writing."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(n + m) for one row and the recursive call stack.
    n = len(str1)
    m = len(str2)

    left, right = str1, str2
    if m > n:
        left, right = right, left
        n, m = m, n

    # row[j] = edits needed to turn left[:length] into right[:j].
    def edit_costs(length):
        if length == 0:
            return list(range(m + 1))

        row = edit_costs(length - 1)
        diagonal = row[0]
        row[0] = length
        for column, right_char in enumerate(right, 1):
            above = row[column]
            if left[length - 1] == right_char:
                row[column] = diagonal
            else:
                row[column] = 1 + min(above, row[column - 1], diagonal)
            diagonal = above
        return row

    row = edit_costs(n)
    return row[-1]


def edit_distance_opt_bottom_up(str1, str2):
    """Carry one row of edit costs and save the old diagonal before writing."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(min(n, m)) for one row along the shorter input.
    n = len(str1)
    m = len(str2)

    left, right = str1, str2
    if m > n:
        left, right = right, left
        n, m = m, n

    # row[j] = edits needed to turn left[:length] into right[:j].
    for length in range(n + 1):
        if length == 0:
            row = list(range(m + 1))
        else:
            diagonal = row[0]
            row[0] = length
            for column, right_char in enumerate(right, 1):
                above = row[column]
                if left[length - 1] == right_char:
                    row[column] = diagonal
                else:
                    row[column] = 1 + min(above, row[column - 1], diagonal)
                diagonal = above
    return row[-1]


if __name__ == "__main__":
    for solve in (
        edit_distance, edit_distance_ref, edit_distance_bottom_up,
        edit_distance_opt, edit_distance_opt_bottom_up,
    ):
        assert solve("kitten", "sitting") == 3
        assert solve("", "abc") == 3
