"""Run the finite experiments from the root with python3 experiments.py."""

import argparse
from fractions import Fraction
from math import floor, log2
from random import Random

from growth.any_one import show_any_one
from growth.appointments import show_appointments
from growth.calendars import show_wager
from growth.callers import show_callers
from growth.clearance import show_clearance
from growth.discharge import show_discharge
from growth.exposures import show_exposures
from growth.guests import show_guests
from growth.house import show_house
from growth.invitations import show_invitations
from growth.laps import show_post
from growth.lens.faces import show_faces
from growth.lens.history import show_history
from growth.lens.message import show_message
from growth.lens.passages import show_lens
from growth.lens.relay import show_relay
from growth.one_flow import show_flow
from growth.peg import show_peg
from growth.reunion import show_reunion
from growth.returns import show_returns
from growth.room import show_room
from growth.tapes import show_tapes
from growth.turn import show_turn
from growth.vacancies import show_vacancies
from growth.watch import show_watch
from growth.winding import show_winding
from notes.reflection.replay import show_reflection
from notes.room.replay import show_vacant_place
from notes.room.side import show_written_side
from notes.together.detour import show_detour
from notes.together.one_check import show_one_check
from notes.together.replay import show_together
from notes.underway.replay import show_underway
from swirl.cards import changes, count_laws, fair_windows, first_total_collision, paired_windows
from swirl.carries import show_carries
from swirl.clocks import bent, dial_lap, disk_ratio, independent_counts, payment, rounded_span_law
from swirl.clocks import shared_counts, walk
from swirl.dido import estimate_stride, sliding_count_variance, squared_errors_from_total, squared_red_error
from swirl.echo_joins import show_echo_joins
from swirl.eighth_bird import show_birds
from swirl.laws import convolve, variance
from swirl.meetings import show_meetings
from swirl.nine import main as show_nine
from swirl.monty import show_monty
from swirl.prime_history import show_primes
from swirl.tabanrng import show_tabanrng
from swirl.tomorrow import show_tomorrow


def show_dial():
    first = (6, 4, 2)
    record = ((0, False), (1, False), (0, False))
    starts = [s for s in range(12) if dial_lap(s, first) == record]
    print("Covered dial   starts after leg 2 ticks away:", starts)
    for s in starts:
        reply = dial_lap(s, (8, 2, 2))
        leg, home = next((i, home) for i, (tick, home) in enumerate(reply, 1) if tick)
        print(f"  second lap: leg {leg}, {'home' if home else 'away'} -> start {s}")


def show_cards():
    print("\nA. Exact window variances (L cards and L comparisons)")
    print(" L   paired reds  paired flashes   iid reds   iid flashes")
    for length in range(1, 9):
        paired = count_laws(paired_windows(length))
        iid = count_laws(fair_windows(length))
        red, flash, iid_red, iid_flash = map(variance, (*paired, *iid))
        print(f"{length:2} {str(red):>12} {str(flash):>15} {str(iid_red):>10} {str(iid_flash):>13}")

    length, total, reveal = first_total_collision(8)
    print(f"First ambiguous total: L={length}, flashes={total}")
    possible = squared_errors_from_total(length, total)
    print("  Dido with total alone:", " or ".join(map(str, sorted(possible))))
    for offset, cards, _ in reveal:
        report = changes(cards)
        known, = squared_errors_from_total(length, total, offset)
        print(f"  {cards[0]} | {cards[1:]}  offset={offset}  bits={report}  "
              f"squared discrepancy from ordered bits={squared_red_error(report)}, "
              f"from total and offset={known}")


def show_rulers():
    print("\nB. Two payments on the multiplication clock")
    arrivals = list(walk(4))
    for (left, _), (right, turn) in zip(arrivals[1:], arrivals[2:]):
        t, u = log2(left), log2(right)
        print(f"  {left} -> {right}  halved={turn}  ordinary={payment(t, u, turn):.9f}"
              f"  bent={payment(bent(t), bent(u), turn):.9f}")


def show_echoes():
    rho = log2(5 / 2)
    print("\nC. One clock, boundaries at returns of train 2")
    print("Ideal cumulative tape at x=1/4:", [floor(0.25 + j*rho) for j in range(4)])

    # Integrate at the binary approximation to rho, using rational arithmetic
    # throughout the distribution calculations. The notebook treats real rho.
    span = Fraction(rho)
    one = rounded_span_law(span)
    independent = {0: 1}
    shared_tape = list(shared_counts(20000, rho, Random(23)))
    control_tape = list(independent_counts(20000, rho, Random(24)))
    print("First 8 noisy interval reports:", shared_tape[:8],
          "  Dido's rate:", estimate_stride(shared_tape[:8]))
    print(" m    shared Var   independent Var    one tape each (shared, independent)")
    for m in range(1, 9):
        independent = convolve(independent, one)
        if m in (1, 2, 4, 8):
            shared = rounded_span_law(m * span)
            print(f"{m:2} {str(variance(shared)):>13} {str(variance(independent)):>17}"
                  f" {sliding_count_variance(shared_tape, m):>16.4f}"
                  f" {sliding_count_variance(control_tape, m):>12.4f}")


def show_disks():
    print("\nDisks at curvature -1   V(R - k log 2) / V(R)")
    print(" R          k=1         k=2         k=3")
    for radius in (3, 6, 12, 30):
        values = [disk_ratio(radius, k) for k in (1, 2, 3)]
        print(f"{radius:2} " + " ".join(f"{ratio:11.8f}" for ratio in values))


# Keep the original order of the complete replay.
REPLAYS = {
    "meetings": show_meetings,
    "nine": show_nine,
    "reflection": show_reflection,
    "vacant-place": show_vacant_place,
    "written-side": show_written_side,
    "underway": show_underway,
    "together": show_together,
    "one-check": show_one_check,
    "detour": show_detour,
    "tomorrow": show_tomorrow,
    "dial": show_dial,
    "cards": show_cards,
    "rulers": show_rulers,
    "tabanrng": lambda: show_tabanrng(4096),
    "echoes": show_echoes,
    "disks": show_disks,
    "birds": show_birds,
    "primes": show_primes,
    "echo-joins": show_echo_joins,
    "carries": show_carries,
    "monty": show_monty,
    "post": show_post,
    "guests": show_guests,
    "invitations": show_invitations,
    "any-one": show_any_one,
    "discharge": show_discharge,
    "winding": show_winding,
    "room": show_room,
    "tapes": show_tapes,
    "exposures": show_exposures,
    "reunion": show_reunion,
    "turn": show_turn,
    "house": show_house,
    "appointments": show_appointments,
    "wager": show_wager,
    "returns": show_returns,
    "flow": show_flow,
    "peg": show_peg,
    "watch": show_watch,
    "lens": show_lens,
    "message": lambda: show_message("101", "010"),
    "faces": show_faces,
    "relay": show_relay,
    "history": show_history,
    "callers": show_callers,
    "clearance": show_clearance,
    "vacancies": show_vacancies,
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="list replay names and exit")
    parser.add_argument("names", nargs="*", metavar="NAME", help="replays to run in order, default all")
    args = parser.parse_args(argv)
    if args.list:
        print("\n".join(REPLAYS))
        return
    names = args.names or list(REPLAYS)
    for name in names:
        if name not in REPLAYS:
            parser.error(f"unknown replay {name!r}. Use --list to see the names.")
    for name in names:
        if name == "nine":
            print("\nDid we pass nine?")
        REPLAYS[name]()
    unit = "replay" if len(names) == 1 else "replays"
    print(f"\nCompleted {len(names)} {unit}. Run python3 -m unittest for assertions.")


if __name__ == "__main__":
    main()
