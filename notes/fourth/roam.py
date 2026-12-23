"""Can a traveller pass up a meeting without knowing when the next one is?"""
from dataclasses import dataclass
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from notes.occasion import press
from swirl import dido, slips

RULES = json.loads(Path(__file__).with_name('receipts.json').read_text(encoding='utf8'))


@dataclass(frozen=True)
class Traveller:
    slip: tuple
    memory: str = 'fresh'
    offered: bool = False

    def step(self):
        """Moving again passes up any offer on the old slip."""
        moved = slips.move(self.slip)
        if moved is None:
            return None
        card = press.marks(sum(self.slip))
        state, offered = dido.renewed_offer(self.memory, card, RULES)
        return Traveller(moved, state, offered), card

    def accept(self, quiet):
        if not self.offered or quiet is None:
            return None
        return slips.join(self.slip, quiet)


# The examiner can tabulate all the calls. The reader gets just one card.
def opportunities(slip):
    hand = Traveller(slip)
    age = 0
    while True:
        step = hand.step()
        if step is None:
            return
        age += 1
        hand, _ = step
        if hand.offered:
            yield age, hand


def send(slip, left, declines):
    stream = opportunities(slip)
    for _ in range(declines):
        next(stream)
    age, hand = next(stream)
    result = hand.accept(press.QUIET[0 if left else 1])
    return age, slips.move(result) if left else result


def survey():
    deals = 0
    for a, b in product(press.OPENINGS, repeat=2):
        data = [sum(press.advance(o, 2)) for o in (a, b)]
        for i, j in product(range(4), repeat=2):
            x, y = send(a, True, i)[1], send(b, False, j)[1]
            for m, q, k in product([0, 1, 17], repeat=3):
                road = slips.join(press.advance(x, m), press.advance(y, q))
                answer = press.listen(press.advance(road, k))[1]
                assert answer is (data[0] == data[1])
                deals += 1
    return deals


if __name__ == '__main__':
    for opening in press.OPENINGS:
        offers = opportunities(opening)
        print(opening, [next(offers)[0] for _ in range(5)])
    print('Mixed lengths checked', survey())
