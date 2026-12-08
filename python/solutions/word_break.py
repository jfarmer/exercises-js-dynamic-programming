from functools import lru_cache


def word_break(s, word_dict):
    """Can the entire string be split into dictionary words?"""
    # Time complexity: O(D + n³) for dictionary setup and slicing and hashing at O(n²) splits (D = dictionary characters plus entries).
    # Space complexity: O(n + d) for prefix answers and d dictionary entries.
    n = len(s)

    words = set(word_dict)

    # can_split(end) = whether dictionary words can cover s[:end] exactly.
    @lru_cache(maxsize=None)
    def can_split(end):
        if end == 0:
            return True
        else:
            last_word_starts = (start for start in range(end) if s[start:end] in words)
            return any(can_split(start) for start in last_word_starts)

    return can_split(n)


def word_break_bottom_up(s, word_dict):
    """Can the entire string be split into dictionary words?"""
    # Time complexity: O(D + n³) for dictionary setup and slicing and hashing at O(n²) splits (D = dictionary characters plus entries).
    # Space complexity: O(n + d) for prefix answers and d dictionary entries.
    n = len(s)

    words = set(word_dict)
    # can_split[end] = whether dictionary words can cover s[:end] exactly.
    can_split = [False] * (n + 1)

    for end in range(n + 1):
        if end == 0:
            can_split[end] = True
        else:
            last_word_starts = (start for start in range(end) if s[start:end] in words)
            can_split[end] = any(can_split[start] for start in last_word_starts)

    return can_split[n]


def word_break_opt(s, word_dict):
    """Try only splits that leave a dictionary word at the end of the prefix."""
    # Time complexity: O(nD) for dictionary suffix checks at n endpoints (D = dictionary characters plus entries).
    # Space complexity: O(n + d) for prefix answers and d dictionary entries.
    n = len(s)

    word_lengths = [(word, len(word)) for word in word_dict if word]

    @lru_cache(maxsize=None)
    def can_split(end):
        if end == 0:
            return True
        for word, word_length in word_lengths:
            if s.endswith(word, 0, end) and can_split(end - word_length):
                return True
        return False

    return can_split(n)


def word_break_opt_bottom_up(s, word_dict):
    """Try only splits that leave a dictionary word at the end of the prefix."""
    # Time complexity: O(nD) for dictionary suffix checks at n endpoints (D = dictionary characters plus entries).
    # Space complexity: O(n + d) for prefix answers and d dictionary entries.
    n = len(s)

    word_lengths = [(word, len(word)) for word in word_dict if word]
    can_split = [False] * (n + 1)
    for end in range(n + 1):
        if end == 0:
            can_split[end] = True
        else:
            for word, word_length in word_lengths:
                if s.endswith(word, 0, end) and can_split[end - word_length]:
                    can_split[end] = True
                    break
    return can_split[-1]


if __name__ == "__main__":
    for solve in (
        word_break, word_break_bottom_up,
        word_break_opt, word_break_opt_bottom_up,
    ):
        assert solve("applepenapple", ["apple", "pen"]) == True
        assert solve("applepens", ["apple", "pen"]) == False
