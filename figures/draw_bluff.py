"""Refresh the finite exhibits in bluff.html. Only the chess census needs chess 1.11.2."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from swirl import monty

PAGE = ROOT / "figures/bluff.html"
MARK = '<script type="application/json" id="evidence">'
OPENING = "e4 e5 Nf3 Nc6 Bc4 d6 Nc3 Bg4 Nxe5"
LINES = ("Bxd1 Bxf7+ Ke7 Nd5#", "Nxe5 Qf3 Nc6 Qxf7#", "Nxe5 Qf3 Nxf3+")
BOARD = "As Ks Qs Qh 3d".split()
HANDS = ("Js 9s 8d 4h".split(), "Jh Td 3c Qc".split())


def chess_census():
    import chess

    board = chess.Board()
    for san in OPENING.split():
        board.push_san(san)

    def frame(move):
        return [board.board_fen(), move.uci()]

    def replay(line):
        film = [frame(board.peek())]
        for san in line.split():
            film.append(frame(board.push_san(san)))
        for _ in film[1:]:
            board.pop()
        return film

    def search():
        # The tree has three levels after Black captures. Keep transpositions separate.
        tree = {}
        for move in sorted(board.legal_moves, key=board.san):
            name = board.san(move)
            board.push(move)
            assert not board.is_game_over()
            replies = {}
            for reply in sorted(board.legal_moves, key=board.san):
                label = board.san(reply)
                board.push(reply)
                last = sorted(board.legal_moves, key=chess.Move.uci)
                assert last
                mates = {}
                for index, end in enumerate(last):
                    board.push(end)
                    mate = board.is_checkmate()
                    board.pop()
                    if mate:
                        mates[index] = board.san(end)
                # The index gives each mate a real position among its siblings.
                replies[label] = [len(last), mates] if mates else len(last)
                board.pop()
            tree[name] = replies
            board.pop()
        return tree

    cases = []
    for line in LINES[:2]:
        frames = replay(line)
        moves = line.split()
        board.push_san(moves[0])
        tree = search()
        board.pop()
        cases.append(dict(tree=tree, moves=moves, frames=frames))
    return dict(cases=cases, escape=replay(LINES[2])[-1])


def rank(hand):
    """Comparable poker ranks, with kickers. Used only for five-card hands."""
    ranks = sorted(("23456789TJQKA".index(c[0]) + 2 for c in hand), reverse=True)
    counts = sorted(((n, r) for r, n in Counter(ranks).items()), reverse=True)
    shape, order = zip(*counts)
    flush = len({c[1] for c in hand}) == 1
    if ranks == [14, 5, 4, 3, 2]:
        ranks = [5, 4, 3, 2, 1]
    if len(counts) == 5 and ranks[0] == ranks[-1] + 4:
        return (8 if flush else 4, ranks[0])
    if flush:
        return (5,) + order
    return ({(4, 1): 7, (3, 2): 6, (3, 1, 1): 3, (2, 2, 1): 2,
             (2, 1, 1, 1): 1}.get(shape, 0),) + order


def omaha():
    def player(hand):
        result = []
        for pair in combinations(hand, 2):
            tests = [rank(pair + flop) for flop in combinations(BOARD, 3)]
            result.append(dict(pair=pair, ranks=tests))
        return dict(hand=hand, rows=result)
    return dict(board=BOARD, players=[player(hand) for hand in HANDS])


def clocks():
    tables = []
    for name in ("03", "05"):
        file = ROOT / f"reports/monty-01/again/replies/{name}.md"
        line = file.read_text().split("## Missing\n\n")[1].splitlines()[0]
        tables.append(json.loads(line))
    machines = [monty.deterministic_clock(table) for table in tables]
    crossed = [monty.deterministic_clock(dict(tables[1-i], send=tables[i]["send"]))
               for i in (0, 1)]
    target = monty.joint(monty.original)
    a, b = map(monty.joint, machines)
    assert a != target != b and a + b == target + target

    def slips(clock):
        # Encode late as one. In this slice Three is always early.
        return ["".join(str(t - 1) for t in clock(draw)[:2]) for draw in monty.DRAWS
                if draw[0] == "C" and monty.intended(*draw[:2]) == "B"]

    return [slips(clock) for clock in (monty.original, *machines, *crossed)]


def read():
    return json.loads(PAGE.read_text().split(MARK)[1].split("</script>")[0])


def refresh():
    data = dict(chess=chess_census(), poker=omaha(), penny=clocks())
    before, rest = PAGE.read_text().split(MARK)
    after = rest.split("</script>", 1)[1]
    encoded = json.dumps(data, separators=(",", ":")).replace('},"', '},\n"')
    PAGE.write_text(before + MARK + "\n" + encoded + "\n</script>" + after)


if __name__ == "__main__":
    refresh()
