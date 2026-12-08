def subset_sum(arr, target_sum):
    """Can a subset of these integers add up to target_sum?"""
    # Time complexity: O(2^n) expected time because each item can double the set of sums.
    # Space complexity: O(2^n) sums when every subset has a distinct sum.
    n = len(arr)

    # possible_sums(count) = all totals we can make using the first count numbers.
    def possible_sums(count):
        if count == 0:
            return {0}
        else:
            sums_if_we_skip = possible_sums(count - 1)
            sums_if_we_take = {total + arr[count - 1] for total in sums_if_we_skip}
            return sums_if_we_skip | sums_if_we_take

    return target_sum in possible_sums(n)


def subset_sum_bottom_up(arr, target_sum):
    """Can a subset of these integers add up to target_sum?"""
    # Time complexity: O(2^n) expected time because each item can double the set of sums.
    # Space complexity: O(2^n) sums when every subset has a distinct sum.
    n = len(arr)

    # possible_sums[count] = all totals we can make using the first count numbers.
    possible_sums = [None] * (n + 1)

    for count in range(n + 1):
        if count == 0:
            possible_sums[count] = {0}
        else:
            sums_if_we_skip = possible_sums[count - 1]
            sums_if_we_take = {total + arr[count - 1] for total in sums_if_we_skip}
            possible_sums[count] = sums_if_we_skip | sums_if_we_take

    return target_sum in possible_sums[n]


def subset_sum_opt(arr, target_sum):
    """Meet in the middle by matching complementary sums from the two halves."""
    # Time complexity: O(2^⌈n/2⌉) expected time to enumerate and match subset sums of each half.
    # Space complexity: O(2^⌈n/2⌉) sums when all subset sums within each half are distinct.
    n = len(arr)

    def half_sums(start, end):
        if start == end:
            return {0}
        last = arr[end - 1]
        sums_if_we_skip = half_sums(start, end - 1)
        sums_if_we_take = {total + last for total in sums_if_we_skip}
        return sums_if_we_skip | sums_if_we_take

    middle = n // 2
    left_sums = half_sums(0, middle)
    right_sums = half_sums(middle, n)
    return any(target_sum - left in right_sums for left in left_sums)


def subset_sum_opt_bottom_up(arr, target_sum):
    """Meet in the middle by matching complementary sums from the two halves."""
    # Time complexity: O(2^⌈n/2⌉) expected time to enumerate and match subset sums of each half.
    # Space complexity: O(2^⌈n/2⌉) sums when all subset sums within each half are distinct.
    n = len(arr)

    def half_sums(start, end):
        for count in range(end - start + 1):
            if count == 0:
                sums = {0}
            else:
                sums_if_we_skip = sums
                last = arr[start + count - 1]
                sums_if_we_take = {total + last for total in sums_if_we_skip}
                sums = sums_if_we_skip | sums_if_we_take
        return sums

    middle = n // 2
    left_sums = half_sums(0, middle)
    right_sums = half_sums(middle, n)
    return any(target_sum - left in right_sums for left in left_sums)


if __name__ == "__main__":
    for solve in (
        subset_sum, subset_sum_bottom_up,
        subset_sum_opt, subset_sum_opt_bottom_up,
    ):
        assert solve([4, -7, 2], -3) == True
        assert solve([3], 6) == False
        assert solve([], 0) == True
