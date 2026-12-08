from functools import lru_cache
from typing import List

def knapsack_01(n: int, capacity: int, weights: List[int], values: List[int]) -> int:
    """Best value using the first n items with capacity space in the bag."""
    # Time complexity: O(nW) for n items and W units of capacity.
    # Space complexity: O(nW) for one value per item count and capacity.

    @lru_cache(maxsize=None)
    def best_value(i, room):
        if i <= 0:
            return 0
        elif room <= 0:
            return 0
        elif weights[i - 1] > room:
            return best_value(i - 1, room)
        else:
            value_if_we_take = values[i - 1] + best_value(i - 1, room - weights[i - 1])
            value_if_we_skip = best_value(i - 1, room)
            return max(value_if_we_take, value_if_we_skip)

    return best_value(n, capacity)


def knapsack_01_bottom_up(n: int, capacity: int, weights: List[int], values: List[int]) -> int:
    # Time complexity: O(nW) for n items and W units of capacity.
    # Space complexity: O(nW) for one value per item count and capacity.
    # best_value[i][room] = most value we can carry using the first i items with room space.
    best_value = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        for room in range(capacity + 1):
            if i <= 0:
                best_value[i][room] = 0
            elif room <= 0:
                best_value[i][room] = 0
            elif weights[i - 1] > room:
                best_value[i][room] = best_value[i - 1][room]
            else:
                value_if_we_take = values[i - 1] + best_value[i - 1][room - weights[i - 1]]
                value_if_we_skip = best_value[i - 1][room]
                best_value[i][room] = max(value_if_we_take, value_if_we_skip)
    
    return best_value[n][capacity]


def knapsack_01_opt(n, capacity, weights, values):
    """Update capacities from largest to smallest so each item is taken at most once."""
    # Time complexity: O(nW) for n items and W units of capacity.
    # Space complexity: O(n + W) for n call frames and one row of capacities.
    if n <= 0 or capacity <= 0:
        return 0

    # best_value[room] = most value we can carry with this much room after considering these items.
    def values_with_items(items):
        if items == 0:
            return [0] * (capacity + 1)

        best_value = values_with_items(items - 1)
        weight = weights[items - 1]
        for room in range(capacity, max(1, weight) - 1, -1):
            value_if_we_take = values[items - 1] + best_value[room - weight]
            value_if_we_skip = best_value[room]
            best_value[room] = max(value_if_we_take, value_if_we_skip)
        return best_value

    best_value = values_with_items(n)
    return best_value[capacity]


def knapsack_01_opt_bottom_up(n, capacity, weights, values):
    """Update capacities from largest to smallest so each item is taken at most once."""
    # Time complexity: O(nW) for n items and W units of capacity.
    # Space complexity: O(W) for one row of capacities.
    if n <= 0 or capacity <= 0:
        return 0

    # best_value[room] = most value we can carry with this much room after considering these items.
    for items in range(n + 1):
        if items == 0:
            best_value = [0] * (capacity + 1)
        else:
            weight = weights[items - 1]
            for room in range(capacity, max(1, weight) - 1, -1):
                value_if_we_take = values[items - 1] + best_value[room - weight]
                value_if_we_skip = best_value[room]
                best_value[room] = max(value_if_we_take, value_if_we_skip)
    return best_value[capacity]


if __name__ == "__main__":
    # Run some sanity checks
    weights = [2, 4, 5]
    values = [200, 100, 50]
    n = 3
    capacity = 10
    
    print("Running sanity checks:")
    print(f"Recursive solution: {knapsack_01(n, capacity, weights, values)}")
    print(f"Bottom-up solution: {knapsack_01_bottom_up(n, capacity, weights, values)}")

    for solve in (knapsack_01_opt, knapsack_01_opt_bottom_up):
        assert solve(n, capacity, weights, values) == 300
        assert solve(1, 4, [2], [7]) == 7
