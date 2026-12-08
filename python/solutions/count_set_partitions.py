from functools import lru_cache


def count_set_partitions(n):
    """Count the ways to divide n distinct elements into nonempty, unordered groups."""
    # Time complexity: O(n²) arithmetic operations for n element counts and up to n group counts.
    # Space complexity: O(n²) entries for the element-count and group-count pairs.

    # partitions(elements, groups) = ways to put this many elements into exactly this many groups.
    @lru_cache(maxsize=None)
    def partitions(elements, groups):
        if elements == 0 and groups == 0:
            return 1
        elif groups == 0 or groups > elements:
            return 0
        else:
            start_new_group = partitions(elements - 1, groups - 1)
            join_existing_group = groups * partitions(elements - 1, groups)
            return start_new_group + join_existing_group

    return sum(partitions(n, groups) for groups in range(n + 1))


def count_set_partitions_bottom_up(n):
    """Count the ways to divide n distinct elements into nonempty, unordered groups."""
    # Time complexity: O(n²) arithmetic operations for n element counts and up to n group counts.
    # Space complexity: O(n²) entries for the element-count and group-count pairs.
    # partitions[elements][groups] = ways to put this many elements into exactly this many groups.
    partitions = [[0] * (n + 1) for _ in range(n + 1)]

    for elements in range(n + 1):
        for groups in range(n + 1):
            if elements == 0 and groups == 0:
                partitions[elements][groups] = 1
            elif groups == 0 or groups > elements:
                partitions[elements][groups] = 0
            else:
                start_new_group = partitions[elements - 1][groups - 1]
                join_existing_group = groups * partitions[elements - 1][groups]
                partitions[elements][groups] = start_new_group + join_existing_group

    return sum(partitions[n][groups] for groups in range(n + 1))


def count_set_partitions_opt(n):
    """counts[g] is the number of partitions into exactly g groups."""
    # Time complexity: O(n²) arithmetic operations for n element counts and up to n group counts.
    # Space complexity: O(n) entries for the current row and recursive calls.
    def counts_for(elements):
        if elements == 0:
            return [1] + [0] * n
        counts = counts_for(elements - 1)
        # Work backwards so both counts still describe the previous set.
        for groups in range(elements, 0, -1):
            start_new_group = counts[groups - 1]
            join_existing_group = groups * counts[groups]
            counts[groups] = start_new_group + join_existing_group
        counts[0] = 0
        return counts

    return sum(counts_for(n))


def count_set_partitions_opt_bottom_up(n):
    """counts[g] is the number of partitions into exactly g groups."""
    # Time complexity: O(n²) arithmetic operations for n element counts and up to n group counts.
    # Space complexity: O(n) entries for the current row.
    for elements in range(n + 1):
        if elements == 0:
            counts = [1] + [0] * n
        else:
            # Work backwards so both counts still describe the previous set.
            for groups in range(elements, 0, -1):
                start_new_group = counts[groups - 1]
                join_existing_group = groups * counts[groups]
                counts[groups] = start_new_group + join_existing_group
            counts[0] = 0
    return sum(counts)


if __name__ == "__main__":
    for solve in (
        count_set_partitions, count_set_partitions_bottom_up,
        count_set_partitions_opt, count_set_partitions_opt_bottom_up,
    ):
        assert solve(0) == 1
        assert solve(3) == 5
        assert solve(5) == 52
