from bisect import bisect_left
from functools import lru_cache


def longest_increasing_subsequence(array):
    # Time complexity: O(n³) because O(n²) predecessor checks can each copy a prefix.
    # Space complexity: O(n) because earlier prefix lengths are cached before the next endpoint is visited.
    n = len(array)
    # Every prefix comes from the same array, so its length identifies it.
    lengths_by_prefix = {}

    def ending_at(prefix):
        i = len(prefix)
        if i == 0:
            return 0
        if i in lengths_by_prefix:
            return lengths_by_prefix[i]

        predecessor_lengths = (
            ending_at(prefix[:j])
            for j in range(1, i)
            if prefix[j - 1] < prefix[i - 1]
        )
        lengths_by_prefix[i] = 1 + max(predecessor_lengths, default=0)
        return lengths_by_prefix[i]

    return max(ending_at(array[:i]) for i in range(n + 1))


def longest_increasing_subsequence_ref(array, i=None):
    """Return the LIS length in the first i items of the original array."""
    # Time complexity: O(n²) because each endpoint scans earlier indices.
    # Space complexity: O(n) for one length per endpoint.
    n = len(array) if i is None else i

    @lru_cache(maxsize=None)
    def ending_at(i):
        if i == 0:
            return 0

        predecessor_lengths = (
            ending_at(j)
            for j in range(1, i)
            if array[j - 1] < array[i - 1]
        )
        return 1 + max(predecessor_lengths, default=0)

    return max(ending_at(i) for i in range(n + 1))


def longest_increasing_subsequence_bottom_up(arr):
    # Time complexity: O(n²) because each endpoint scans earlier indices.
    # Space complexity: O(n) for one length per endpoint.
    n = len(arr)
    ending_at = [0] * (n + 1)

    for i in range(n + 1):
        if i == 0:
            ending_at[i] = 0
            continue

        predecessor_lengths = (
            ending_at[j]
            for j in range(1, i)
            if arr[j - 1] < arr[i - 1]
        )
        ending_at[i] = 1 + max(predecessor_lengths, default=0)

    return max(ending_at)


def lis(arr):
    """Alternative take-or-skip recurrence on the last value."""
    # Time complexity: O(2^n) for the take-or-skip recursion.
    # Space complexity: O(n²) for prefix copies held along one recursive path.
    n = len(arr)
    if n == 0:
        return 0

    # Either the last element is part of the longest increasing
    # subsequence or it's not.

    # Last element
    last = arr[-1]

    # All-but-last element
    prefix = arr[0:-1]

    # Every value that could come before `last` in an increasing subsequence
    prevLast = [val for val in prefix if val < last]

    return max(
        lis(prefix),      # last is not part of optimal solution
        1 + lis(prevLast) # last is part of optimal solution
    )


def longest_increasing_subsequence_opt(arr):
    """tails[k - 1] is the smallest last value seen for an increasing subsequence of length k."""
    # Time complexity: O(n log n) for one binary search per element.
    # Space complexity: O(n) for the smallest tails and recursive calls.
    n = len(arr)

    def tails_for_prefix(length):
        if length == 0:
            return []

        tails = tails_for_prefix(length - 1)
        value = arr[length - 1]
        slot = bisect_left(tails, value)
        if slot == len(tails):
            tails.append(value)  # Extend the longest length.
        else:
            tails[slot] = value  # Keep the smallest tail for this length.
        return tails

    return len(tails_for_prefix(n))


def longest_increasing_subsequence_opt_bottom_up(arr):
    """tails[k - 1] is the smallest last value seen for an increasing subsequence of length k."""
    # Time complexity: O(n log n) for one binary search per element.
    # Space complexity: O(n) for the smallest tails.
    n = len(arr)

    for length in range(n + 1):
        if length == 0:
            tails = []
            continue

        value = arr[length - 1]
        slot = bisect_left(tails, value)
        if slot == len(tails):
            tails.append(value)  # Extend the longest length.
        else:
            tails[slot] = value  # Keep the smallest tail for this length.
    return len(tails)


if __name__ == "__main__":
    print("Running sanity checks...")

    print("longest_increasing_subsequence:")
    print(longest_increasing_subsequence([1, 4, 2, 3]) == 3)
    print(longest_increasing_subsequence([1, 2, 3, 4]) == 4)
    print(longest_increasing_subsequence([4, 3, 2, 1]) == 1)
    print(longest_increasing_subsequence([1, 4, 2, 3, 7, 5]) == 4)
    print(longest_increasing_subsequence([]) == 0)
    print("")


    print("longest_increasing_subsequence_bottom_up:")
    print(longest_increasing_subsequence_bottom_up([1, 4, 2, 3]) == 3)
    print(longest_increasing_subsequence_bottom_up([1, 2, 3, 4]) == 4)
    print(longest_increasing_subsequence_bottom_up([4, 3, 2, 1]) == 1)
    print(longest_increasing_subsequence_bottom_up([1, 4, 2, 3, 7, 5]) == 4)
    print(longest_increasing_subsequence_bottom_up([]) == 0)
    print("")

    print("longest_increasing_subsequence_ref:")
    print(longest_increasing_subsequence_ref([1, 4, 2, 3]) == 3)
    print(longest_increasing_subsequence_ref([1, 2, 3, 4]) == 4)
    print(longest_increasing_subsequence_ref([4, 3, 2, 1]) == 1)
    print(longest_increasing_subsequence_ref([1, 4, 2, 3, 7, 5]) == 4)
    print(longest_increasing_subsequence_ref([]) == 0)

    for solve in (longest_increasing_subsequence_opt, longest_increasing_subsequence_opt_bottom_up):
        assert solve([1, 2, 3, 0]) == 3
        assert solve([2, 2, 2]) == 1
        assert solve([]) == 0

    assert longest_increasing_subsequence_ref([1, 2, 3, 0]) == 3
    assert longest_increasing_subsequence_ref([1, 2, 3, 0], i=2) == 2
