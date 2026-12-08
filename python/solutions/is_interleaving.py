from functools import lru_cache


def is_interleaving(s1, s2, s3):
    """Can the two source prefixes supply the target's last character?"""
    # Time complexity: O(nm(n + m)) because each prefix pair can copy slices of lengths up to n and m.
    # Space complexity: O((n + m)²) for live prefix slices and memoized answers.
    n = len(s1)
    m = len(s2)
    target_length = len(s3)
    if n + m != target_length:
        return False

    # Each pair of prefix lengths identifies one subproblem in these inputs.
    memo = {}

    def can_form_prefix(left, right):
        i = len(left)
        j = len(right)
        if (i, j) in memo:
            return memo[i, j]

        if i == 0 and j == 0:
            return True

        last = s3[i + j - 1]
        take_from_left = i > 0 and left[-1] == last and can_form_prefix(left[:-1], right)
        take_from_right = j > 0 and right[-1] == last and can_form_prefix(left, right[:-1])
        memo[i, j] = take_from_left or take_from_right
        return memo[i, j]

    return can_form_prefix(s1, s2)


def is_interleaving_ref(s1, s2, s3):
    """Can s1 and s2 form s3 while preserving the order within each string?"""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(nm) for one answer per pair of prefix lengths.
    n = len(s1)
    m = len(s2)
    target_length = len(s3)

    if n + m != target_length:
        return False

    # can_form_prefix(left, right) = whether s1[:left] and s2[:right] can form s3[:left+right].
    @lru_cache(maxsize=None)
    def can_form_prefix(left, right):
        if left == 0 and right == 0:
            return True
        else:
            last = s3[left + right - 1]
            take_from_left = left > 0 and s1[left - 1] == last and can_form_prefix(left - 1, right)
            take_from_right = right > 0 and s2[right - 1] == last and can_form_prefix(left, right - 1)
            return take_from_left or take_from_right

    return can_form_prefix(n, m)


def is_interleaving_bottom_up(s1, s2, s3):
    """Can s1 and s2 form s3 while preserving the order within each string?"""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(nm) for one answer per pair of prefix lengths.
    n = len(s1)
    m = len(s2)
    target_length = len(s3)

    if n + m != target_length:
        return False
    # can_form_prefix[left][right] = whether s1[:left] and s2[:right] can form s3[:left+right].
    can_form_prefix = [[False] * (m + 1) for _ in range(n + 1)]

    for left in range(n + 1):
        for right in range(m + 1):
            if left == 0 and right == 0:
                can_form_prefix[left][right] = True
            else:
                last = s3[left + right - 1]
                take_from_left = left > 0 and s1[left - 1] == last and can_form_prefix[left - 1][right]
                take_from_right = right > 0 and s2[right - 1] == last and can_form_prefix[left][right - 1]
                can_form_prefix[left][right] = take_from_left or take_from_right

    return can_form_prefix[n][m]


def is_interleaving_opt(s1, s2, s3):
    """Track reachable prefixes in one row along the shorter string."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(n + m) for one row and the recursive call stack.
    n = len(s1)
    m = len(s2)
    target_length = len(s3)

    if n + m != target_length:
        return False
    left, right = s1, s2
    if m > n:
        left, right = right, left
        n, m = m, n

    # row[j] = whether left[:length] and right[:j] interleave to form s3[:length+j].
    def reachable_prefixes(length):
        if length == 0:
            row = [True]
            for column, char in enumerate(right, 1):
                row.append(row[-1] and char == s3[column - 1])
            return row

        row = reachable_prefixes(length - 1)
        row[0] = row[0] and left[length - 1] == s3[length - 1]
        for column, right_char in enumerate(right, 1):
            last = s3[length + column - 1]
            take_left = row[column] and left[length - 1] == last
            take_right = row[column - 1] and right_char == last
            row[column] = take_left or take_right
        return row

    row = reachable_prefixes(n)
    return row[-1]


def is_interleaving_opt_bottom_up(s1, s2, s3):
    """Track reachable prefixes in one row along the shorter string."""
    # Time complexity: O(nm) for constant work per pair of prefix lengths.
    # Space complexity: O(min(n, m)) for one row along the shorter input.
    n = len(s1)
    m = len(s2)
    target_length = len(s3)

    if n + m != target_length:
        return False
    left, right = s1, s2
    if m > n:
        left, right = right, left
        n, m = m, n

    # row[j] = whether left[:length] and right[:j] interleave to form s3[:length+j].
    for length in range(n + 1):
        if length == 0:
            row = [True]
            for column, char in enumerate(right, 1):
                row.append(row[-1] and char == s3[column - 1])
        else:
            row[0] = row[0] and left[length - 1] == s3[length - 1]
            for column, right_char in enumerate(right, 1):
                last = s3[length + column - 1]
                take_left = row[column] and left[length - 1] == last
                take_right = row[column - 1] and right_char == last
                row[column] = take_left or take_right
    return row[-1]


if __name__ == "__main__":
    for solve in (
        is_interleaving, is_interleaving_ref, is_interleaving_bottom_up,
        is_interleaving_opt, is_interleaving_opt_bottom_up,
    ):
        assert solve("ab", "ac", "acab") == True
        assert solve("ab", "cd", "adbc") == False
