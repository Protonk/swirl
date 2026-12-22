"""Compare frozen forecasts with a refreshed coarse count before fitting."""
from collections import Counter, deque
from pathlib import Path
from typing import NamedTuple
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figures.pointing.lap import SIZE, road
from figures.pointing.letters import detectors, responses, lit
from swirl.dido import (
    pointing_count_forecast, pointing_forecast, pointing_index, pointing_word,
)


class Trial(NamedTuple):
    start: int
    mark: int
    neighbours: bool
    blade: int
    question: tuple
    letter: tuple
    current: int
    actual: tuple
    at_fit: int


def appointments(wait=0):
    """Every initially lit mark on each fresh opening, in both letter forms."""
    if type(wait) is not int or wait < 0:
        raise ValueError("give a nonnegative number of extra footfalls")
    places = road()
    readings = deque(maxlen=4 + wait)
    for k in range(SIZE + 3 + wait):
        readings.append(detectors(places, k % SIZE))
        if len(readings) < 4 + wait:
            continue
        opening, _ = readings[0][0]
        current, _ = readings[2][0]
        hers, there = readings[2][1]
        at_fit, _ = readings[2 + wait][0]
        _, here = readings[3 + wait][0]
        for neighbours in (False, True):
            index = pointing_index(hers, neighbours=neighbours)
            for mark, count in enumerate(opening):
                if not count:
                    continue
                question = pointing_word(opening, mark, neighbours=neighbours)
                matches = index.get(question, ())
                trials = ()
                if len(matches) == 1:
                    letters = responses(there[matches[0]])
                    tests = responses(here[mark])
                    trials = tuple(Trial(k-3-wait, mark, neighbours, blade, question,
                                         letter, current[mark], actual, at_fit[mark])
                                   for blade, (letter, actual) in enumerate(zip(letters, tests), 1))
                yield neighbours, len(matches), trials


def check(wait=0):
    results = {False: Counter(), True: Counter()}
    witnesses = {}
    for neighbours, matches, trials in appointments(wait):
        row = results[neighbours]
        row["questions"] += 1
        if matches != 1:
            row["which" if matches else "lost"] += 1
            continue
        row["loans"] += 1
        for trial in trials:
            actual = lit(trial.actual)
            letter = pointing_forecast(trial.letter)
            count = pointing_count_forecast(trial.current)
            refreshed = pointing_count_forecast(trial.at_fit)
            row["trials"] += 1
            row["actual "+str(actual)] += 1
            row["letter correct"] += letter == actual
            row["count correct"] += count == actual
            row["refreshed correct"] += refreshed == actual
            row["refresh changes"] += refreshed != count
            row["refresh fixes"] += refreshed == actual != count
            row["refresh spoils"] += count == actual != refreshed
            row["always both correct"] += actual == 2
            row["disagree"] += letter != count
            row["letter versus refreshed disagree"] += letter != refreshed
            row["letter only versus refreshed"] += letter == actual != refreshed
            row["refreshed only versus letter"] += refreshed == actual != letter
            if letter == actual != count:
                row["letter only"] += 1
                witnesses.setdefault("letter only", trial)
            elif count == actual != letter:
                row["count only"] += 1
                witnesses.setdefault("count only", trial)
            if letter == count == actual:
                row["letter and count correct"] += 1
            if letter != actual and count != actual:
                row["neither rule correct"] += 1
    return results, witnesses


if __name__ == "__main__":
    for wait in (0, 1):
        print("Immediate fit" if wait == 0 else "One extra footfall")
        results, witnesses = check(wait)
        for neighbours, row in results.items():
            print("With neighbours" if neighbours else "Count alone")
            for key, count in row.items():
                print(f"  {key}: {count}")
        for label, trial in witnesses.items():
            print(label, trial)
