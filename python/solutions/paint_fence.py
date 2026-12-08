from functools import lru_cache


def paint_fence(n, k):
    """Count colorings in which at most two consecutive posts share a color."""
    # Time complexity: O(n) arithmetic operations for n posts.
    # Space complexity: O(n) counts for the prefix lengths.

    # colorings(posts) = valid ways to paint this many posts.
    @lru_cache(maxsize=None)
    def colorings(posts):
        if posts == 0:
            return 1
        elif posts == 1:
            return k
        elif posts == 2:
            return k * k
        else:
            end_with_single_post = (k - 1) * colorings(posts - 1)
            end_with_matching_pair = (k - 1) * colorings(posts - 2)
            return end_with_single_post + end_with_matching_pair

    return colorings(n)


def paint_fence_bottom_up(n, k):
    """Count colorings in which at most two consecutive posts share a color."""
    # Time complexity: O(n) arithmetic operations for n posts.
    # Space complexity: O(n) counts for the prefix lengths.
    # colorings[posts] = valid ways to paint this many posts.
    colorings = [0] * (n + 1)

    for posts in range(n + 1):
        if posts == 0:
            colorings[posts] = 1
        elif posts == 1:
            colorings[posts] = k
        elif posts == 2:
            colorings[posts] = k * k
        else:
            end_with_single_post = (k - 1) * colorings[posts - 1]
            end_with_matching_pair = (k - 1) * colorings[posts - 2]
            colorings[posts] = end_with_single_post + end_with_matching_pair

    return colorings[n]


def paint_fence_opt(n, k):
    """Group colorings by whether the last color occurs once or twice at the end."""
    # Time complexity: O(n) arithmetic operations for n posts.
    # Space complexity: O(n) call frames for n posts.
    if n == 0:
        return 1

    def endings(posts):
        if posts == 1:
            return k, 0
        single, pair = endings(posts - 1)
        end_with_new_color = (single + pair) * (k - 1)
        end_with_same_color = single
        return end_with_new_color, end_with_same_color

    return sum(endings(n))


def paint_fence_opt_bottom_up(n, k):
    """Group colorings by whether the last color occurs once or twice at the end."""
    # Time complexity: O(n) arithmetic operations for n posts.
    # Space complexity: O(1) counts for the two possible endings.
    if n == 0:
        return 1
    for posts in range(1, n + 1):
        if posts == 1:
            single, pair = k, 0
        else:
            end_with_new_color = (single + pair) * (k - 1)
            end_with_same_color = single
            single, pair = end_with_new_color, end_with_same_color
    return single + pair


if __name__ == "__main__":
    for solve in (
        paint_fence, paint_fence_bottom_up,
        paint_fence_opt, paint_fence_opt_bottom_up,
    ):
        assert solve(3, 2) == 6
        assert solve(4, 1) == 0
        assert solve(0, 2) == 1
