from functools import lru_cache


def rod_cutting(prices, n):
    """Return the best price for the whole rod. prices[i] is the price for length i + 1."""
    # Time complexity: O(n × min(n, price_count)) because each length tries every priced piece that fits.
    # Space complexity: O(n) for one best price per rod length.
    price_count = len(prices)

    # best_price(length) = most we can earn by selling the whole rod in pieces.
    @lru_cache(maxsize=None)
    def best_price(length):
        if length == 0:
            return 0
        else:
            best_sale = float("-inf")
            for first_piece in range(1, min(length, price_count) + 1):
                sell_first = prices[first_piece - 1]
                sell_remainder = best_price(length - first_piece)
                best_sale = max(best_sale, sell_first + sell_remainder)
            return best_sale

    return best_price(n)


def rod_cutting_bottom_up(prices, n):
    """Return the best price for the whole rod. prices[i] is the price for length i + 1."""
    # Time complexity: O(n × min(n, price_count)) because each length tries every priced piece that fits.
    # Space complexity: O(n) for one best price per rod length.
    price_count = len(prices)

    # best_price[length] = most we can earn by selling the whole rod in pieces.
    best_price = [0] * (n + 1)

    for length in range(n + 1):
        if length == 0:
            best_price[length] = 0
        else:
            best_sale = float("-inf")
            for first_piece in range(1, min(length, price_count) + 1):
                sell_first = prices[first_piece - 1]
                sell_remainder = best_price[length - first_piece]
                best_sale = max(best_sale, sell_first + sell_remainder)
            best_price[length] = best_sale

    return best_price[n]


if __name__ == "__main__":
    for solve in (rod_cutting, rod_cutting_bottom_up):
        assert solve([1, 5, 8, 9], 4) == 10
        assert solve([2], 3) == 6
