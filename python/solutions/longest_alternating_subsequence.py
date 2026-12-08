from functools import lru_cache
from itertools import pairwise


def longest_alternating_subsequence(arr):
    """Find the best rising and falling lengths ending at each chosen last index."""
    # Time complexity: O(n²) because each endpoint scans all earlier indices.
    # Space complexity: O(n) for two lengths per endpoint.
    n = len(arr)

    @lru_cache(maxsize=None)
    def lengths_ending_at(last):
        best_rising = best_falling = 1
        for previous in range(last):
            previous_rising, previous_falling = lengths_ending_at(previous)
            if arr[previous] < arr[last]:
                best_rising = max(best_rising, previous_falling + 1)
            elif arr[previous] > arr[last]:
                best_falling = max(best_falling, previous_rising + 1)
        return best_rising, best_falling

    return max((max(lengths_ending_at(last)) for last in range(n)), default=0)


def longest_alternating_subsequence_bottom_up(arr):
    """Find the best rising and falling lengths ending at each chosen last index."""
    # Time complexity: O(n²) because each endpoint scans all earlier indices.
    # Space complexity: O(n) for two lengths per endpoint.
    n = len(arr)

    lengths_ending_at = [None] * n
    for last in range(n):
        best_rising = best_falling = 1
        for previous in range(last):
            previous_rising, previous_falling = lengths_ending_at[previous]
            if arr[previous] < arr[last]:
                best_rising = max(best_rising, previous_falling + 1)
            elif arr[previous] > arr[last]:
                best_falling = max(best_falling, previous_rising + 1)
        lengths_ending_at[last] = best_rising, best_falling

    return max((max(lengths_ending_at[last]) for last in range(n)), default=0)


def longest_alternating_subsequence_opt(arr):
    """Find the best rising and falling lengths anywhere in the prefix."""
    # Time complexity: O(n) for one comparison of adjacent values per step.
    # Space complexity: O(n) for one recursive call frame per prefix.
    n = len(arr)

    if n == 0:
        return 0

    def best_for_prefix(length):
        if length == 1:
            return 1, 1  # A singleton seeds either direction.

        best_rising, best_falling = best_for_prefix(length - 1)
        previous, current = arr[length - 2], arr[length - 1]
        if previous < current:
            best_rising = best_falling + 1
        elif previous > current:
            best_falling = best_rising + 1
        return best_rising, best_falling

    return max(best_for_prefix(n))


def longest_alternating_subsequence_opt_bottom_up(arr):
    """Find the best rising and falling lengths anywhere in the prefix."""
    # Time complexity: O(n) for one comparison of adjacent values per step.
    # Space complexity: O(1) for two running lengths.
    n = len(arr)

    if n == 0:
        return 0

    best_rising = best_falling = 1  # A singleton seeds either direction.
    for previous, current in pairwise(arr):
        if previous < current:
            best_rising = best_falling + 1
        elif previous > current:
            best_falling = best_rising + 1
    return max(best_rising, best_falling)


if __name__ == "__main__":
    for solve in (
        longest_alternating_subsequence, longest_alternating_subsequence_bottom_up,
        longest_alternating_subsequence_opt, longest_alternating_subsequence_opt_bottom_up,
    ):
        assert solve([1, 7, 4, 9, 2, 5]) == 6
        assert solve([2, 2, 2]) == 1
        assert solve([]) == 0
