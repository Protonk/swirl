"""Listen to the six tickets, then open the cover."""

import argparse
import sys
from itertools import islice, product

from ..dido import road_from_receipts, roads_from_total
from .post import World, run
from .rings import NoReturn


def tickets(film):
    return "".join(meeting.ticket for meeting in film)


def compare():
    print("Five tickets at the waiting door. Which road is free to move?")
    for name, direct, live in (("locked 3", 3, False), ("locked 4", 4, False), ("live", 3, True)):
        film = tuple(islice(run(World.start("++-", direct), live=live), 6))
        tape = tickets(film)
        print(f"  {name:9}  {tape[:5]} | {tape[5]}   Dido reads {road_from_receipts(tape)}")
    print("\nGive AB, BC, CA their turns in advance. Start +-+.")
    for direct in (3, 4):
        film = islice(run(World.start("+-+", direct), live=False, cycle=True), 6)
        print(f"  locked {direct}   copies", *(m.work for m in film))
    print()


def boxes():
    """Refill separate boxes from launch. The listener gets no intermediate totals."""
    films = {"3": set(), "4": set(), "live": set()}
    for signs, d, live in product(product("+-", repeat=3), (3, 4), (False, True)):
        post = run(World.start("".join(signs), d), live=live)
        films["live" if live else str(d)].add(tickets(islice(post, 17)))
    print("Tickets   fixed 3       fixed 4       moving        always settled?")
    for n in range(1, 18):
        totals = [{w[:n].count("1") for w in words} for words in films.values()]
        clear = all(len(roads_from_total(n, x)) == 1 for x in set.union(*totals))
        print(f"{n:4}      " + "".join(f"{str(sorted(s)):14}" for s in totals)
              + ("yes" if clear else "no"))
    print("Two boxes with nine punches at sixteen")
    for name in ("3", "live"):
        word = min(w[:16] for w in films[name] if w[:16].count("1") == 9)
        print(f"  {name:5}  {word[:15]} | {word[-1]}")


def show(film, trace):
    tape = tickets(film)
    print("Waiting door   " + tape)
    if len(tape) >= 6:
        print("Dido's six-ticket verdict  " + road_from_receipts(tape[:6]))
    print("\nUnder the cover. The three signs are always in ABC order.")
    print("pair   ABC  road    arrivals    payer  copies   ABC   next   sampled speed")
    for m in film:
        a, b = m.before, m.after
        arrivals = " ".join(str(letter.time) for letter in m.letters)
        low, high = m.sample.speed()
        print(f" {a.desk[:2]}    {a.signs()}    {a.direct}    {arrivals:>9}      {m.payer or '·'}"
              f"      {m.work}      {b.signs()}    {b.desk[:2]}    [{float(low):.9f}, {float(high):.9f}]")
        if trace:
            print("  doors", *(letter.door for letter in m.letters))
            for name, changes in ((m.payer, m.repair), (a.desk[:2], m.joined)):
                for i, state in changes:
                    switch = name[i//3] + str(i % 3)
                    reply = "  return " + switch[0] if i % 3 == 0 else ""
                    print(f"  {switch}  {state.bits}{reply}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--opening", default="+-+", help="ABC faces, e.g. --opening=-++")
    parser.add_argument("--direct", choices=(3, 4), type=int, default=3, help="initial straight road")
    parser.add_argument("--locked", action="store_true", help="disconnect the road switch")
    parser.add_argument("--cycle", action="store_true", help="always invite AB, BC, CA in order")
    parser.add_argument("--turns", type=int, default=6)
    parser.add_argument("--trace", action="store_true", help="print each actual switch change")
    parser.add_argument("--tally", action="store_true", help="compare sealed boxes of 1 to 17 tickets")
    parser.add_argument("--pace", type=int, default=1, help="travel units per length, calibrated at 1")
    args = parser.parse_args()
    if args.tally:
        return boxes()
    if args.turns < 1 or args.pace < 1 or len(args.opening) != 3 or set(args.opening) - set("+-"):
        parser.error("use three signs, a positive turn count and a positive pace")
    if len(sys.argv) == 1:
        compare()
    post = run(World.start(args.opening, args.direct), live=not args.locked,
               cycle=args.cycle, pace=args.pace)
    film = []
    try:
        for meeting in islice(post, args.turns):
            film.append(meeting)
    except NoReturn as stopped:
        if film:
            show(film, args.trace)
        print(f"Referee sees {stopped}. No switch can move. No further ticket reaches Dido.")
    else:
        show(film, args.trace)


if __name__ == "__main__":
    main()
