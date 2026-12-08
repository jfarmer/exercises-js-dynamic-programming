from functools import lru_cache


def fewest_coins(coins, total):
    """Fewest coins summing to total, or infinity if exact change is impossible."""
    # Time complexity: O(cT) for up to c denominations per remaining total from 0 to T.
    # Space complexity: O(T + c) for the remaining totals and the tuple of denominations.
    coins = tuple(coins)
    if any(coin <= 0 for coin in coins):
        raise ValueError("coin denominations must be positive")

    @lru_cache(maxsize=None)
    def fewest(remaining):
        if remaining < 0:
            return float("inf")
        if remaining == 0:
            return 0
        last_coin_counts = (1 + fewest(remaining - coin) for coin in coins if coin <= remaining)
        return min(last_coin_counts, default=float("inf"))

    return fewest(total)


def fewest_coins_bottom_up(coins, total):
    """Fewest coins summing to total, or infinity if exact change is impossible."""
    # Time complexity: O(cT) for up to c denominations per remaining total from 0 to T.
    # Space complexity: O(T + c) for the remaining totals and the tuple of denominations.
    coins = tuple(coins)
    if any(coin <= 0 for coin in coins):
        raise ValueError("coin denominations must be positive")
    if total < 0:
        return float("inf")

    fewest = [float("inf")] * (total + 1)
    for remaining in range(total + 1):
        if remaining == 0:
            fewest[remaining] = 0
            continue
        last_coin_counts = (1 + fewest[remaining - coin] for coin in coins if coin <= remaining)
        fewest[remaining] = min(last_coin_counts, default=float("inf"))
    return fewest[total]


if __name__ == "__main__":
    for solve in (fewest_coins, fewest_coins_bottom_up):
        assert solve([4, 7], 5) == float("inf")
        assert solve([1, 3, 4], 6) == 2
        assert solve([], 0) == 0
        assert solve([], 3) == float("inf")
