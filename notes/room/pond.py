from collections import Counter
from itertools import combinations

# The 21 observations printed in “Off by one Night(s?) at the Pond”.
record = [
    {1}, set(), {3}, {4}, {5}, {6}, {7},
    {1}, set(), {3}, {4}, {5}, {6}, {7},
    {1}, set(), {3}, {4, 5}, {6}, {7}, {1},
]

# Move 5 from its joint-dark night into one formerly all-lit night.
# The old joint-dark night now has only 4.
alternative = [set(night) for night in record]
alternative[1] = {5}
alternative[17] = {4}

houses = range(1, 8)
pairs = list(combinations(houses, 2))


def singles(nights):
    return Counter(house for night in nights for house in night)


def dark_pair_counts(nights):
    return Counter(pair for night in nights for pair in combinations(sorted(night), 2))


def lit_together(nights, pair):
    left, right = pair
    return sum(left not in night and right not in night for night in nights)


def check():
    target_singles = singles(record)
    for joint_count in range(4):
        compatible = (
            [{1}] * 4
            + [{3}] * 3
            + [{6}] * 3
            + [{7}] * 3
            + [{4, 5}] * joint_count
            + [{4}] * (3 - joint_count)
            + [{5}] * (3 - joint_count)
            + [set()] * (2 + joint_count)
        )
        compatible_pairs = dark_pair_counts(compatible)
        assert len(compatible) == 21
        assert singles(compatible) == target_singles
        assert compatible_pairs[(4, 5)] == joint_count
        assert all(compatible_pairs[pair] == 0 for pair in pairs if pair != (4, 5))

    assert len(record) == len(alternative) == 21
    assert singles(record) == singles(alternative)
    original_pairs = dark_pair_counts(record)
    alternative_pairs = dark_pair_counts(alternative)
    assert all(
        original_pairs[pair] == alternative_pairs[pair]
        for pair in pairs
        if pair != (4, 5)
    )
    assert original_pairs[(4, 5)] == 1
    assert alternative_pairs[(4, 5)] == 0
    assert lit_together(record, (4, 5)) == 16
    assert lit_together(alternative, (4, 5)) == 15
    return original_pairs, alternative_pairs


def main():
    original_pairs, alternative_pairs = check()
    totals = {house: singles(record)[house] for house in houses}
    print("nights", len(record))
    print("single-house dark totals", totals)
    print("possible dark-together counts (4, 5)", list(range(4)))
    print("observed dark together (4, 5)", original_pairs[(4, 5)], "->", alternative_pairs[(4, 5)])
    print("lit together (4, 5)", lit_together(record, (4, 5)), "->", lit_together(alternative, (4, 5)))
    print(
        "other dark pair counts unchanged",
        sum(original_pairs[pair] == alternative_pairs[pair] for pair in pairs if pair != (4, 5)),
        "of 20",
    )


if __name__ == "__main__":
    main()
