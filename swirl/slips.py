# Generated from Lean by formal/Emit.lean. Run python3 formal/check.py --write.


def move(s):
    return (((s[0] + s[1]), s[1]) if (s[0] < s[1]) else ((s[0], (s[0] + s[1])) if (s[1] < s[0]) else None))


def join(s, t):
    return ((s[0] + t[0]), (s[1] + t[1]))


def admissible(e, y):
    return ((y < e) and (e < (y + y)))


def thirteenGate(e, y):
    return ((0 < max(0, ((y + y) - e))) and (max(0, ((y + y) - e)) < max(0, (e - y))))


def thirteenPieces(e, y):
    return [(max(0, (e - y)), max(0, ((y + y) - e))), (y, max(0, (e - y))), (y, e)]


def gliderPieces(e, y):
    return [(y, max(0, (e - y))), (max(0, (e - y)), y)]


def admits(word, tick, lower, upper, index):
    return ((lower < word) and ((word < upper) and (((word + word) == (lower + upper)) and ((index % 6) == (tick % 6)))))


def image(first, centre):
    return ((centre + centre) - first)


def touches(address, word):
    return (address == word)


def beside(centre, word, paper):
    return (((paper[0] == centre) and (paper[1] == word)) or ((paper[1] == centre) and (paper[0] == word)))


def accepts(resident, visitor):
    return ((resident[0] if (resident[0] < resident[1]) else resident[1]) < (visitor[0] if (visitor[0] < visitor[1]) else visitor[1]))


def matchesPair(x, y, reflected, kept):
    return (((x == reflected) and (y == kept)) or ((y == reflected) and (x == kept)))


def writtenLeft(s):
    return (s[1] < s[0])


def seats(same, resident, visitor):
    return (same and (resident != visitor))
