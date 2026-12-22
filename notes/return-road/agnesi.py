"""Finite public-word replay for the Agnesi covered-hand game."""

from swirl import dido, slips


def replay(a, b):
    """Return the five audible sums for two positive unequal slips.

    Each input moves once. The slip with the larger first call moves once
    more (ties choose the first), the two states join, and the joined slip
    moves twice. Each word is the sum immediately before its successful move.
    """
    for slip in (a, b):
        if (not isinstance(slip, tuple) or len(slip) != 2 or
                any(type(value) is not int or value <= 0 for value in slip) or
                slip[0] == slip[1]):
            raise ValueError("each input must be a positive unequal pair")

    first_a, first_b = sum(a), sum(b)
    moved_a, moved_b = slips.move(a), slips.move(b)
    if moved_a is None or moved_b is None:
        raise ValueError("each input must permit its first move")

    extra_index = dido.agnesi_extra(first_a, first_b)
    if extra_index == 0:
        extra_word = sum(moved_a)
        extra_state = slips.move(moved_a)
        a_state, b_state = extra_state, moved_b
    else:
        extra_word = sum(moved_b)
        extra_state = slips.move(moved_b)
        a_state, b_state = moved_a, extra_state
    if extra_state is None:
        raise ValueError("selected slip did not permit its extra move")

    joined = slips.join(a_state, b_state)
    first_after_join = slips.move(joined)
    if first_after_join is None:
        raise ValueError("joined slip did not permit its first move")
    second_after_join = slips.move(first_after_join)
    if second_after_join is None:
        raise ValueError("joined slip did not permit its second move")

    return (first_a, first_b, extra_word, sum(joined), sum(first_after_join))
