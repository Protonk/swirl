"""Remove the fourth place from the approach to each quiet operand."""
from dataclasses import dataclass
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from notes.occasion import press
from swirl import dido, slips


@dataclass(frozen=True)
class Traveller:
    slip: tuple
    memory: bool = False
    waiting: bool = False

    def step(self):
        """Neither a silent move nor a waiting place issues a card."""
        if self.waiting:
            return None
        after = slips.move(self.slip)
        if after is None:
            return None
        word = sum(self.slip)
        memory, wait = dido.first_offer(self.memory, press.marks(word))
        return Traveller(after, memory, wait), word

    def accept(self, quiet):
        if self.waiting and quiet is not None:
            return slips.join(self.slip, quiet)
        return None


# The scores, calls, intervention and enumeration below belong to the examiner.
def walk(slip, declines=0):
    hand = Traveller(slip)
    words = []
    while True:
        step = hand.step()
        if step is None:
            raise ValueError('No move available.')
        hand, word = step
        words.append(word)
        if hand.waiting:
            if not declines:
                return hand, words
            # Deliberately break the obligation to stop. Retain the new memory.
            declines -= 1
            hand = Traveller(hand.slip, hand.memory)


def send(slip, left, declines=0):
    hand, words = walk(slip, declines)
    output = hand.accept(press.QUIET[0 if left else 1])
    return (slips.move(output) if left else output), words


def report():
    a, ar, b, br = press.OPENINGS
    for opening in (a, ar, b, br):
        hand, words = walk(opening)
        print(opening, words, 'waiting with', hand.slip)
    home = send(a, True)[0]
    for label, slip in [('right declines once', send(a, False, 1)[0]),
                        ('reader arrives late', send(press.advance(a, 5), False)[0]),
                        ('reader arrives at departure', send(br, False)[0])]:
        common = slips.join(home, slip)
        print(label, common, 'Dido', press.listen(common))


if __name__ == '__main__':
    report()
