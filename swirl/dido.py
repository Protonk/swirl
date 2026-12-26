"""What Dido can compute from a public record.

Read the return type with the question. another_vacancy returns None when
a sight cannot decide. extreme_joins returns a map of certified joins, so
an empty map certifies none. excludes_seven returns a boolean about the
test itself. False leaves the possibility open.
"""

from collections import Counter
from fractions import Fraction
from itertools import accumulate, groupby
from math import cos, gcd, inf, isqrt, radians, sin
from statistics import pvariance
from typing import NamedTuple, Optional, Tuple

from . import slips


def _receipt(card):
    if len(card) != 2 or any(type(bit) is not bool for bit in card):
        raise ValueError("A completed move must supply both tests.")
    return card[0] + 2 * card[1]


def first_offer(previous_mark, card):
    """Use only the two tests returned by a completed move."""
    marked = _receipt(card) != 0
    return marked, previous_mark and not marked


def renewed_offer(memory, card, rules):
    """The fixed reader comes from Swirl.Renew.read in Lean."""
    state, offer = rules[memory][_receipt(card)]
    return state, offer


def appointment(held, marked):
    """A completed move returns a slip, stamped if the sum groups in threes.

    Keep the stamp on the returned slip. A pair of stamps warrants a
    report on this deal. With no pair there is no report.
    """
    if type(held) is not bool or type(marked) is not bool:
        raise ValueError("Use the last slip and one completed move.")
    return marked, held and marked


def already_joined(odd_in, odd_back):
    """Two delivered parity readings in the higher-entry experiment.

    The hand spends P alone on odd and both reserves on even. The
    second reading comes from the ordinary move on that delivery.
    """
    if type(odd_in) is not bool or type(odd_back) is not bool:
        raise ValueError("Both readings must have arrived.")
    if not (odd_in or odd_back):
        raise ValueError("Two even readings are outside this deal.")
    return odd_in and odd_back


def four_marks(memory, mark, *, ordered=True):
    """Read one fresh contact from two paid hands.

    The installation supplies two actual moves per hand, with E giving
    no ones and J giving one or two ones respectively. For ordered
    delivery the first hand's J sends 1 before 0. The listener retains
    her own count of receipts, count of ones and the first mark. The returned
    candidates are pairs of Boolean J verdicts. The rule assumes the
    paid opening and fresh contacts. It cannot certify those conditions
    from its own memory (e.g. 0001 and 0010 finish in the same state).
    """
    count, ones, first = memory
    if (type(mark) is not bool or type(count) is not int or type(ones) is not int
            or not 0 <= ones <= count < 4
            or (count == 0 and first is not None)
            or (count > 0 and (type(first) is not bool or not 0 <= ones - first < count))):
        raise ValueError("One fresh mark in a four-mark deal is required.")
    first = mark if count == 0 else first
    count, ones = count + 1, ones + mark
    possible = tuple((left, right) for left in (False, True)
                     for right in (False, True)
                     if ones <= left + 2 * right <= ones + 4 - count
                     and not (ordered and first is False and left and right)
                     and not (ordered and count >= 3 and ones == 0
                              and (left or right)))
    return (count, ones, first), possible


def quiet_agreement(readings):
    """Each actual move brings (even, multiple of three), even when both fail."""
    if len(readings) > 2:
        raise ValueError("Start a fresh pair.")
    if any(len(card) != 2 or any(type(bit) is not bool for bit in card)
           for card in readings):
        raise ValueError("A completed move must supply both tests.")
    if not readings:
        return None
    if len(readings) == 1:
        return None if any(readings[0]) else False
    (even, triple), (also_even, also_triple) = readings
    return (even and also_even) or (triple and also_triple)


def late_agreement(bits):
    """Compare the two private calls from the parity of two moves in hand.

    The listener takes custody of the common delivery from the two
    (1,5) fittings. No intervening move or join between her readings.
    """
    if len(bits) > 2 or any(bit not in (0, 1) for bit in bits):
        raise ValueError("Supply at most two parity readings.")
    if 1 in bits:
        return False
    return True if len(bits) == 2 else None


def _positive_paper(paper):
    if len(paper) != 2 or any(type(n) is not int or n <= 0 for n in paper):
        raise ValueError("A slip needs two positive integers.")


class Grip:
    """One fitting at the exit of a move. No history or caller labels.

    The two settings are first occupied in arrival order. On the second
    move, replace the first mark by its reflection. Keep or discard the
    centre as agreed before receiving either mark.
    """

    def __init__(self, *, keep):
        self.keep = keep
        self.phase = "empty"
        self.mark = self.pin = None

    def move(self, paper):
        """A real addition presents its word and successor together.

        The worker supplies the addition. The fitting uses only image,
        touches and (if fitted) beside. Return one owner and one slip.
        """
        _positive_paper(paper)
        after = slips.move(paper)
        if after is None:
            return None
        word = sum(paper)
        if self.phase == "empty":
            self.phase, self.mark = "one", word
        elif self.phase == "one":
            self.mark = slips.image(self.mark, word)
            self.pin = word if self.keep else None
            self.phase = "set"
        elif self.phase == "set" and slips.touches(self.mark, word):
            if self.pin is None or slips.beside(self.pin, word, after):
                self.phase = "spent"
                self.mark = self.pin = None
                return "receiver", after
        return "worker", after


def room_offer(places, visitor):
    """Return (places, remaining visitor), or None if no move took place.

    With two residents, use their high entries as the two marks.
    The vacancy itself determines which operation is possible next.
    """
    left, right = places
    if left is None:
        return None
    _positive_paper(visitor)
    after = slips.move(visitor)
    if after is None:
        return None
    if right is None:
        if slips.accepts(left, visitor):
            return (left, after), None
    else:
        centre, word = max(right), sum(visitor)
        if (slips.touches(slips.image(max(left), centre), word)
                and slips.beside(centre, word, after)):
            return (None, slips.join(left, right)), after
    return places, after


def room_across(places):
    """Only a sole right resident may move across to the left."""
    left, right = places
    if left is not None or right is None:
        return None
    after = slips.move(right)
    if after is not None:
        return sum(right), (after, None)
    return None


def side_offer(places, visitor):
    """One addition. At a vacancy only the written columns and words meet.

    On a full desk the visitor reflects its own word about the entry
    it kept. The marks can be in either order. Crossing is room_across.
    """
    left, right = places
    if left is None:
        return None
    _positive_paper(visitor)
    after = slips.move(visitor)
    if after is None:
        return None
    word = sum(visitor)
    if right is None:
        same = slips.writtenLeft(left) == slips.writtenLeft(after)
        if slips.seats(same, max(left), word):
            return (left, after), None
    else:
        kept = max(visitor)
        if slips.matchesPair(max(left), max(right), slips.image(word, kept), kept):
            return (None, slips.join(left, right)), after
    return places, after


def same_reflection(joint, worker):
    """Test the two actual papers at a meeting, before either moves on."""
    return slips.touches(slips.image(max(joint), min(joint)),
                         slips.image(max(worker), min(worker)))


def returned_reversed(words, *, matched):
    """Read the sendoff and two calls after the return join.

    The dealer guarantees two occurrences with the same ordered start,
    one move before departure and no work on either slip until the join.
    Without the initial alignment or all three words, withhold judgment.
    """
    if not matched or len(words) != 3:
        return None
    x, y, z = words
    if any(type(w) is not int for w in words) or not 0 < x < y < z:
        raise ValueError("Three increasing positive calls are required.")
    return x + z == y + y


def agnesi_extra(s, t):
    """After one move apiece, move the louder slip again. Ties go to A."""
    if any(type(w) is not int or w < 3 for w in (s, t)):
        raise ValueError("Expected two calls from positive unequal slips.")
    return 0 if s >= t else 1


def agnesi_aligned(words):
    """Did the larger entries meet? Use only a completed five-call trial.

    The first two calls are from separate slips. Move the chosen slip
    once more, join, then take two calls from the result. Compare using
    sums alone. No order for either covered slip is given to the reader.
    """
    if len(words) < 5:
        return None
    if len(words) != 5 or any(type(w) is not int or w < 3 for w in words):
        raise ValueError("Expected five positive move calls.")
    s, t, extra, joined, last = words
    other = (t, s)[agnesi_extra(s, t)]
    return last == joined + extra + other


def hoop_listener(*, delayed=False):
    """Hear odd (1) or even (0), starting with the promised first odd.

    A fresh (1,2) in a directed hoop of ten or eleven visits identical
    stacks. With delayed=True, one more quiet unit precedes the twos.
    No address, call index or word enters the decision.
    """
    zeros, answer = 2, None

    def hear(bit):
        nonlocal zeros, answer
        if bit not in (0, 1):
            raise ValueError("One parity bit is required.")
        if answer is None:
            if bit:
                if zeros == 1:
                    answer = 11 if delayed else 10
                zeros = 0
            elif zeros == 2:
                answer = 10 if delayed else 11
            else:
                zeros += 1
        return answer

    return hear


def _relative_window(flashes):
    """Count the cards and sum their signs with a red reference at site 0."""
    relative_sign = 1  # choose a label for the unseen predecessor
    length = sign_sum = 0
    for changed in flashes:
        if changed not in (0, 1):
            raise ValueError("a flash report must be a bit")
        if changed:
            relative_sign = -relative_sign
        length += 1
        sign_sum += relative_sign
    return length, sign_sum


def squared_red_error(flashes):
    """Read one change bit per card, including the comparison entering card 1."""
    _, sign_sum = _relative_window(flashes)
    return Fraction(sign_sum**2, 4)


def read_grid(low, high, cost):
    """Certify one dyadic print from an enclosure and the supplied grid.
    A tie, even at an endpoint, earns no print.
    """
    if low > high or type(cost) is not int or cost < 0:
        raise ValueError("give an ordered enclosure and a nonnegative cost")
    scale = 1 << cost
    nearest = round(low * scale)
    if 2*nearest - 1 < 2*low*scale and 2*high*scale < 2*nearest + 1:
        return Fraction(nearest, scale)
    return None


def another_vacancy(previous, present):
    """At successive copies the switch itself alternates. A repeated mark
    rules out a single circulating vacancy. Otherwise give no verdict.
    """
    if previous is not None and previous == present:
        return True
    return None


def offer_room(left, here, right):
    """Reply to the preceding switch using just the two places incident here.

    Both vacant certifies agreement in the three-piece game. No offer
    gives no verdict. The sender need not know which game is being played.
    """
    return left == here == right


def third_switch(initial, left, here, right):
    """At switch 2 retain its opening digit and inspect switches 1, 2, 3.

    In the three-piece game, zero must stay shut iff its incoming place
    was vacant at the join. Ask at opening and at every local change.
    """
    if left == here == right:
        return True
    if left == right != here == initial:
        return False
    return None


def agreement_after_silence(door, ticks):
    """Three pieces cut at B. Have the three exposed settings agreed?

    Door 0, 1 or 2 is a switch on the first piece. Count actual changes
    since the join, none here. This version supplies a tick for every
    change anywhere. Return True for certainty and None if
    either answer is possible. See welcome/one-bit/Bell.lean.
    """
    if type(door) is not int or door not in (0, 1, 2):
        raise ValueError("choose a switch of the first piece")
    if type(ticks) is not int or not 0 <= ticks <= 12 - 3 * door:
        raise ValueError("impossible quiet record at this switch")
    return True if ticks > 8 - door else None


def hear_answers(knock, first):
    """Yield (answer date, answer, date learned) from one yes/no listen per answer.

    The first bit is supplied. Knock(t) tells whether an informative question
    comes at t, or returns None when the recording has ended. The shared clock
    starts at the root and no knock is lost.
    """
    if first not in (0, 1):
        raise ValueError("give the answer at tick two")
    yield 2, first, 2
    now, gap, answer = 3, 1, first
    while True:
        early = now + gap
        heard = knock(early)
        if heard is None:
            return
        if heard not in (False, True):
            raise ValueError("a listen returns a knock, a silence or end of tape")
        if not heard:
            answer ^= 1
            gap = now - gap
        yield now, answer, early
        now += gap


def history_from_waits(earlier, later):
    """Three consecutive knocks, in exact common units, with no date of origin.

    Return answers from launch through the middle knock, labelled relative
    to the first answer. Equal waits identify a repeat but give no length.
    """
    if not 0 < earlier <= later:
        raise ValueError("expected two positive, nondecreasing waits")
    if earlier == later:
        return None
    ratio = Fraction(earlier, later)
    p, q = ratio.numerator, ratio.denominator
    changes = bytearray([1])  # the longer wait proves a change at the middle knock
    while 2*p != q:
        changes.append(int(2*p > q))
        p, q = min(p, q-p), max(p, q-p)
    answers = bytearray([0])
    for changed in reversed(changes):
        answers.append(answers[-1] ^ changed)
    return bytes(answers)


def redeal(flashes):
    """Make cards from timed lamp reports. The second report issues the reference."""
    face = 0
    first = True
    for changed in flashes:
        if changed not in (0, 1):
            raise ValueError("a flash report must be a bit")
        if changed:
            face ^= 1
        if first:
            first = False
        else:
            yield "RB"[face]


def sticky_deal(flashes, *, pairs=None):
    """Start a sticky deck using only the lamp. A one has probability 1/3.

    Try at most this many disjoint pairs before switching to the private
    start. Use zero for a private appointment, None for a public one.
    """
    if pairs is not None and (not isinstance(pairs, int) or pairs < 0):
        raise ValueError("expected a nonnegative pair count or None")
    face = None
    for knock, flash in enumerate(flashes, 1):
        if flash not in (0, 1):
            raise ValueError("a flash report must be a bit")
        if face is not None:
            face ^= flash
        elif pairs is None or knock <= 2 * pairs:
            if knock % 2:
                left = flash
                continue
            if left == flash == 1:
                continue
            face = left ^ flash
        else:
            # Stop on a first light, otherwise on the next dark knock.
            first = knock == 2 * pairs + 1
            if (first and not flash) or (not first and flash):
                continue
            face = knock % 2
        yield "RB"[face]


def replacement_knock(studio, die, holds_prize=None):
    """One independent die. Only Alice can supply the bit about door A."""
    if studio not in (1, 2, 3) or die not in range(1, 7):
        raise ValueError("a studio from 1 to 3 and a die face from 1 to 6 are required")
    if holds_prize is None or studio == 2:
        return 2 if die <= 2 else 1
    if studio == 1:
        return 2 if not holds_prize and die <= 3 else 1
    return 2 if holds_prize else 1


def replay_knock(studio, message):
    """Alice sends one of six symbols before learning the studio."""
    if studio not in (1, 2, 3) or message not in range(6):
        raise ValueError("expected a studio and a label from 0 to 5")
    row, ticket_zero = divmod(message, 2)
    wait = (row == 2, ticket_zero, row == 0)
    return 1 + wait[studio - 1]


def table_knock(decoder, door, message, studio, die):
    """Use the decoder side of a checked builder submission."""
    cutoff = int(decoder[door][studio - 1][message])
    return 2 if die <= cutoff else 1


def penny_clock(message, heads):
    """Return all three knocks from Alice's two flags and one private fair toss."""
    holds_prize, ticket_zero = message
    return (1 + (not holds_prize and heads), 1 + ticket_zero, 1 + holds_prize)


def decimal_sum(columns):
    """Print units first. A tail of nines is legal."""
    yield 0
    changed = False
    for a, b in columns:
        if not (isinstance(a, int) and isinstance(b, int) and 0 <= a <= 9 and 0 <= b <= 9):
            raise ValueError("expected two decimal digits")
        if (a, b) == (0, 8) and not changed:
            changed = True
        elif a + b != 9:
            raise ValueError("expected complements with at most one short payment")
        yield a + b


def canonical_units(columns, last_possible=None):
    """Only an agreed final column can certify silence."""
    if last_possible is not None and last_possible < 1:
        raise ValueError("the last possible column must be positive")
    digits = decimal_sum(columns)
    next(digits)
    for position, digit in enumerate(digits, 1):
        if digit == 8:
            return 0
        if position == last_possible:
            return 1
    return None  # the supplied finite record ran out


class Inscription(NamedTuple):
    digit: int
    replace_earlier: Optional[Tuple[int, ...]] = None


def corrected_sum(columns, last_possible=None):
    """Write at time zero and each knock. Replace earlier digits at most once.

    last_possible is the column of a promised final check. Only figures
    actually changed cost a unit. New figures and unchanged figures are free.
    """
    if last_possible is not None and last_possible < 1:
        raise ValueError("the last possible column must be positive")
    # With a deadline, give the first half of the disputed places to a
    # late halt and the rest to silence. Without one, prepare for silence.
    split = 0 if last_possible is None else last_possible // 2
    yield Inscription(0 if split else 1)
    digits = decimal_sum(columns)
    next(digits)
    settled = False
    for k, total in enumerate(digits, 1):
        if total == 8:
            if settled:
                raise ValueError("signal after the promised last check")
            settled = True
            yield Inscription(9, (0,) + (9,) * (k - 1))
        elif k == last_possible and not settled:
            settled = True
            yield Inscription(0, (1,) + (0,) * (k - 1))
        else:
            yield Inscription(9 if not settled and k < split else 0)


def squared_errors_from_total(length, total, offset=None):
    """All possible answers in the paired model. Card 0 is the predecessor.

    Pairs start at indices congruent to offset mod 2. An impossible record
    has an empty answer set.
    """
    if length < 0 or offset not in (None, 0, 1):
        raise ValueError("expected a nonnegative length and a binary offset")
    answers = set()
    for phase in ((0, 1) if offset is None else (offset,)):
        forced_flashes = (length + 1 - phase) // 2
        if forced_flashes <= total <= length:
            if length % 2:
                answers.add(Fraction(1, 4))
            else:
                answers.add(Fraction(total % 2 if phase == 0 else 0))
    return answers


def estimate_stride(interval_counts):
    """Return the number of reported events per interval on the return clock."""
    if not interval_counts:
        raise ValueError("at least one return interval is needed")
    return Fraction(sum(interval_counts), len(interval_counts))


def sliding_count_variance(interval_counts, width):
    """Empirical variance over all width-interval windows on this tape."""
    if not 1 <= width <= len(interval_counts):
        raise ValueError("window must fit the record")
    prefix = list(accumulate(interval_counts, initial=0))
    return pvariance(prefix[j + width] - prefix[j] for j in range(len(prefix) - width))


def shared_stride_range(counts):
    """Open interval of positive strides admitting this tape with no rereads.

    The launch phase is covered. None means an empty interval.
    """
    sums = list(accumulate(counts, initial=0))
    if len(sums) < 2:
        raise ValueError("give at least one interval")
    lower, upper = Fraction(0), inf
    for b in range(1, len(sums)):
        for a in range(b):
            total = sums[b] - sums[a]
            lower = max(lower, Fraction(total - 2, b - a))
            upper = min(upper, Fraction(total + 2, b - a))
            if lower >= upper:
                return None
    return lower, upper


def extreme_joins(counts):
    """On a legal tape, decode incoming minus outgoing between adjacent extremes.

    Key j names the join after j intervals. A missing key makes no claim.
    """
    if not counts:
        return {}
    low, high = min(counts), max(counts)
    if high - low < 3:
        return {}
    if high - low > 3:
        raise ValueError("incompatible with a single stride")
    # Each extreme pins both rounding bits of its interval.
    bits = {low: (1, 0), high: (0, 1)}
    return {j: bits[left][1] - bits[right][0]
            for j, (left, right) in enumerate(zip(counts, counts[1:]), 1)
            if left in bits and right in bits}


class EchoGap(NamedTuple):
    """Two blocks (a, a + width] and (b, b + width] and their counts."""
    a: int
    b: int
    width: int
    first: int
    second: int


def first_echo_gap(counts, threshold=4):
    """Stop on the first prefix containing equal widths separated by threshold."""
    if threshold < 1:
        raise ValueError("use a positive threshold")
    sums = [0]
    low, high = {}, {}
    for end, count in enumerate(counts, 1):
        sums.append(sums[-1] + count)
        # Overlapping blocks reduce to disjoint ones by cancelling the overlap.
        for width in range(1, end // 2 + 1):
            b = end - width
            a = b - width
            earlier = (sums[b] - sums[a], a)
            low[width] = min(low.get(width, earlier), earlier)
            high[width] = max(high.get(width, earlier), earlier)
            last = sums[end] - sums[b]
            for total, start in (low[width], high[width]):
                if abs(last - total) >= threshold:
                    return EchoGap(start, b, width, total, last)
    return None


def echo_spread(counts, width):
    """Largest difference between two reported totals at the specified width."""
    if not 1 <= width <= len(counts):
        raise ValueError("window must fit the record")
    total = low = high = sum(counts[:width])
    for j in range(width, len(counts)):
        total += counts[j] - counts[j - width]
        low, high = min(low, total), max(high, total)
    return high - low


def penny_bound(spread):
    """Lower bound on the pocket size from this spread alone."""
    return max(0, (spread - 2) // 2)


def _negative_covariance(pairs):
    left = right = paired = n = 0
    for a, b in pairs:
        n += 1
        left += a
        right += b
        paired += a*b
    if not n:
        raise ValueError("at least one pair of reports is needed")
    return Fraction(left*right - n*paired, n*n)


def delayed_echo_score(stage, read_after):
    """One stage on a continuing clock. read_after(k) skips k, then gives one count."""
    if stage < 1:
        raise ValueError("stages start at one")
    pairs = ((read_after(0), read_after(gap))
             for gap in range(1, stage+1) for _ in range(2**stage))
    return stage * _negative_covariance(pairs)


def third_echo_score(counts):
    """Compare the outside two of each three arrivals, with no clock labels."""
    def pairs():
        older = previous = None
        for count in counts:
            if older is not None:
                yield older, count
            older, previous = previous, count
    return _negative_covariance(pairs())


def bet_on_pennies(first, third):
    """One triple after losing all zeros. Even odds on three pennies vs
    independent half-rate rereads, at the stride log2(5/2).
    """
    if first not in (1, 2, 3) or third not in (1, 2, 3):
        raise ValueError("expected the outside two delivered counts")
    return first % 2 != third % 2


def home_gaps(lamp):
    """One bit per knock. Count only gaps bounded by two sightings."""
    previous = None
    for knock, here in enumerate(lamp):
        if here not in (0, 1):
            raise ValueError("a home report must be a bit")
        if here:
            if previous is not None:
                yield knock - previous
            previous = knock


def pond_steps(sightings, houses=7):
    """Count advances between the first and last sighting, excluding both tails.

    Look one house clockwise each tick. The dark place stays or takes one step.
    A one-tick gap gains no ground. Every longer gap gains one whole circuit.
    """
    if not isinstance(houses, int) or houses < 2:
        raise ValueError("expected at least two houses")
    steps = 0
    for gap in home_gaps(sightings):
        if 1 < gap < houses:
            raise ValueError("too soon for another sighting")
        steps += gap if gap == 1 else gap - houses
    return steps


def read_invitations(reports):
    """One roll call per knock, mapping each seal to its exact entrance or wait.

    Chalk only the opening positions. Each traveller copies its stops up to
    the first chalk mark it reaches after launch. The mark names its host.
    Stop as soon as the last guest has found a host.
    """
    reports = iter(reports)
    opening = next(reports, None)
    if not opening or len(set(opening.values())) != len(opening):
        raise ValueError("start with distinct occupied slots")
    chalk = {slot: tag for tag, slot in opening.items()}
    stops = {tag: [slot] for tag, slot in opening.items()}
    waiting = set(opening)
    guests = {}
    for positions in reports:
        if positions.keys() != stops.keys() or len(set(positions.values())) != len(stops):
            raise ValueError("one distinct position per seal")
        for tag in tuple(waiting):
            slot = positions[tag]
            if slot in chalk:
                host = chalk[slot]
                if host in guests:
                    raise ValueError("two guests found the same host")
                guests[host] = tag
                waiting.remove(tag)
            else:
                stops[tag].append(slot)
        if not waiting:
            return {k: tuple(v) for k, v in stops.items()}, guests
    raise ValueError("a traveller has yet to find a mark")


def house_signal(last_three, leaving):
    """The two doors of one house are bits 1 and 2. Both together give 3.

    The switch can use the outgoing side after routing its mail. Only
    nonempty calls have entries. On reused paper the entries are sums mod 2
    on the two wires, and need no longer spell the three actual visits.
    """
    return leaving in (1, 2) and last_three == (leaving, 3, leaving)


def gaze_candidates(tapes, looks):
    """Index cyclic calibration tapes by words. The clock starts at any knock.

    Keys name the reference film and the boat's position at knock zero.
    The offset tells where the word starts in that tape.
    """
    if looks < 1:
        raise ValueError("take at least one look")
    index = {}
    for name, tape in tapes.items():
        if not tape:
            raise ValueError("a calibration tape must contain a period")
        repeated = tape * (1 + (looks + len(tape) - 2) // len(tape))
        for offset in range(len(tape)):
            word = repeated[offset:offset+looks]
            index.setdefault(word, []).append((name, offset))
    return index


def meeting_penny(reports, returns=16):
    """Each knock on the marked letter supplies (at Dido, meeting).

    Dido clips the penny on before the first departure from her house and
    reads it before the specified return departs. Only she counts returns.
    """
    if returns < 1:
        raise ValueError("wait for a return")
    face = None
    for here, together in reports:
        if here:
            if face is None:
                face = 0
            else:
                returns -= 1
                if not returns:
                    return face
        if face is not None and together:
            face ^= 1
    raise ValueError("the penny has yet to return")


def ask_the_penny(read):
    """Ask for three faces on one trip, with no dates or village count.

    read(n) shows the penny on return n after clipping it on heads up.
    Looking leaves the face unchanged. Zero means heads, one tails.
    """
    first = read(1)
    second = read(15 if first else 6)
    last = ((16, 11), (25, 16))[first][second]
    return -1 if read(last) else 1


class DoorKeeper:
    """One penny at a door. Only the preceding exchange can be read on arrival."""

    def __init__(self, is_dido):
        self.is_dido = is_dido
        self.face = False
        self.pending = None

    def visit(self, eve, dido_first):
        """Return a face to post and a local verdict about the previous trip."""
        verdict = None
        if self.pending is not None:
            end, visitor = self.pending
            verdict = (end, visitor == dido_first)

        first = self.is_dido == dido_first
        before = self.face
        self.face ^= eve
        self.pending = ("departure" if first else "arrival", eve)
        return (self.face if first else before), verdict


def meeting_points(n):
    """First n departures from 1, scaled by the common denominator 2**(2*n)."""
    p = 1
    for _ in range(n):
        yield p << (2*n + 1 - p.bit_length())
        p *= 3


def door_bounds(orders, *, only_sixes=False):
    """Enclose Dido's label from consecutive orders alone, starting anywhere.

    Alice is at 5/4. Assume the strict triangle, no ties, and the original
    penny rule. One means Dido first. See reports/retirement-01/address.md.
    With the extra promise 5/3 < Y <= 1280/729, set only_sixes to use
    clipped runs as well. Both doors in the player satisfy this promise.
    """
    tape = tuple(orders)
    if not tape or any(bit not in (0, 1) for bit in tape):
        raise ValueError("supply a nonempty sequence of order bits")
    if all(tape):
        if len(tape) > (6 if only_sixes else 11):
            raise ValueError("too many consecutive Dido orders")
        return Fraction(1), Fraction(2)
    if not only_sixes:
        # Trim Dido runs that might have been clipped at either end.
        tape = tape[tape.index(0):len(tape)-tape[::-1].index(0)]
    hits = set()
    start, direction = 0, True if only_sixes else None
    for q, g in groupby(tape):
        length = sum(1 for _ in g)
        if q and only_sixes:
            edge = start == 0 or start + length == len(tape)
            if length > 6 or (length < 6 and not edge):
                raise ValueError("expected runs of six")
            # Include the five preceding departures. For an initial partial
            # run the final Dido tells us exactly where the six began.
            hits.add(length - 1 if start == 0 else start + 5)
        elif q:
            higher = length != 1
            if length not in (1, 6, 11) or direction not in (None, higher):
                raise ValueError("incompatible complete runs")
            direction = higher
            hits.add(start)
            if length == 11:
                hits.add(start + 5)
        start += length

    # The unknown starting phase rotates this cloud. Scale to one denominator.
    n = len(tape) + (5 if only_sixes else 0)
    points = sorted((x, i in hits) for i, x in enumerate(meeting_points(n)))
    points.extend([(2*x, hit) for x, hit in points])
    middle = Fraction(5, 3)
    if not hits:
        gap = max(Fraction(points[i+1][0], points[i][0]) for i in range(n))
        return (middle if only_sixes else middle/gap), middle*gap

    # A single interval contains precisely the marked points in cyclic order.
    starts = [i for i in range(1, n+1) if points[i][1] and not points[i-1][1]]
    if len(starts) != 1:
        raise ValueError("marked departures must form one arc")
    first = starts[0]
    last = first + len(hits) - 1
    low = Fraction(points[last][0], points[first][0])
    high = Fraction(points[last+1][0], points[first-1][0])
    if direction:
        return middle*low, middle*high
    return middle/high, middle/low


class Silences(NamedTuple):
    closed: Counter
    age: Optional[int]

    def dark(self, memory):
        """Dark knocks since first contact. A visit resets age to zero."""
        if not isinstance(memory, int) or memory < 0:
            raise ValueError("expected a nonnegative lamp memory")
        tail = max((self.age or 0) - memory, 0)
        return tail + sum(n * (k - memory) for k, n in self.closed.items() if k > memory)


def silences(tape):
    """One bit per knock. Start counting at the first one, if any."""
    runs, age = Counter(), None
    for bit in tape:
        if bit not in (0, 1):
            raise ValueError("a junction report must be a bit")
        if bit:
            if age:
                runs[age] += 1
            age = 0
        elif age is not None:
            age += 1
    return Silences(runs, age)


def silence_endings(reports):
    """A stronger permission. Each tick reports all seals present together."""
    age = None
    for t, seals in enumerate(reports):
        if seals:
            if age:
                yield t, age, tuple(seals)
            age = 0
        elif age is not None:
            age += 1


def hear_trade(visits, *, register=False):
    """A trade, or a carry from an optional four-bit register, excludes the left."""
    word = 0
    for doors in visits:
        if len(doors) == 2:
            return 1
        if register:
            word = (word + 1) % 16
            if not word:
                return 1
    return None


def arrival_marks(visits, ink=()):
    """Only occupied doors toggle. A trade can report itself directly."""
    marked = set(ink)
    for doors in visits:
        if len(doors) not in (1, 2) or len(set(doors)) != len(doors):
            raise ValueError('these strips have one or two distinct occupied doors per visit')
        sign = 'x' if len(doors) == 2 else str(int(doors[0] in marked))
        marked.symmetric_difference_update(doors)
        yield sign


def hear_doors(marks):
    """First decisive prefix on the two calibrated strips. No end signal.

    None is the referee's observation that the instrument has yet to speak.
    """
    prefix = ''
    for mark in marks:
        prefix += mark
        if prefix in ('000', '0011', '001010'):
            return -1
        if prefix in ('0x', '0101', '0100', '001x', '001011', '00101x'):
            return 1
        if len(prefix) == 6:
            break
    return None


def packet_side(at_8, at_26):
    """Local opening 80, fresh strips only. First contact is knock zero."""
    if at_8 not in (0, 1) or at_26 not in (0, 1) or at_8 and at_26:
        raise ValueError("incompatible with either certified packet")
    return 1 if at_8 or at_26 else -1


def exposure_penny(bits, *, complete):
    """Latch the first flash. Only the end signal licenses a negative answer."""
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError("expected a lamp bit")
        if bit:
            return True
    return False if complete else None


# The date is local to the first letter. A fixed delay on Dido's wire
# lets her recover the old date from the meeting clock.
TURN_GATE = tuple(t not in (7, 8, 9, 10) for t in range(12))


def turn_penny(flash_dates, *, heads=False, gate=TURN_GATE):
    """Return the current face. Only the end of the trial licenses a verdict."""
    if not gate or any(bit not in (0, 1) for bit in gate):
        raise ValueError("give one bit per place on the clock")
    for date in flash_dates:
        if not isinstance(date, int) or date < 6:
            raise ValueError("expected a completed six-knock reading")
        if gate[date % len(gate)]:
            heads = not heads
    return heads


def tell_friend(flash_dates, *, second=False, shared=False):
    """One fixed message from one's own complete tape on the two local strips."""
    dates = set(flash_dates)
    if shared:  # Both have the correct existence verdict already.
        return (bool(dates.intersection((35, 36, 65, 66))),)
    first = (bool(dates),)
    return first + (bool(dates.intersection((47, 48))),) if second else first


def paired_windows(flash_dates):
    """Decode the two starts per flash on the local strips with one shared bell.

    The input is the dates of positive receipts, counted from first contact.
    This stronger permission costs a clock and a record beyond the penny.
    """
    for date in flash_dates:
        if not isinstance(date, int) or date < 6:
            raise ValueError("a six-knock receipt needs a closing boundary")
        start = date - 6
        even = start + start % 2
        yield even - 1
        yield even


def intercalary_letters(almanac, ticket):
    """The launch ticket selects a public forecast through the extra visit.

    Number calls from one. Consult the selected row, never a future caller.
    Each one in the result commits one letter to Eve at that visit.
    """
    if not 0 <= ticket < len(almanac):
        raise ValueError("unknown calendar")
    row = almanac[ticket]
    return bytes(eve and not following for eve, following in zip(row, row[1:]))


def pegs_bracket(lap):
    """Order of the four flags on a forward lap from Dido's door."""
    if len(lap) != 4 or set(lap) != {"peg", "near", "peg return", "near return"}:
        raise ValueError("expected two pegs and their two returns")
    return (lap.index("peg") < lap.index("near") and
            lap.index("near return") < lap.index("peg return"))


class PegMail:
    """Eve carries keep/post. A second, nearer peg enables a third reply."""

    def __init__(self):
        self.answer = "keep"  # the joint departure

    def contact(self, event):
        if event == "door":
            return self.answer
        if event == "peg":
            self.answer = "post"
        elif event == "meeting":
            self.answer = "keep"
        elif event == "near":
            if self.answer == "keep":  # met between the two pegs
                self.answer = "ask"
        else:
            raise ValueError("expected a peg, a meeting or Dido's door")


class EntranceClock:
    """After the marked arrival, did the next nonempty knock skip this input?"""

    def __init__(self, now):
        self.start = now
        self.other = self.decided = None

    def hear(self, now, here):
        if self.decided is None:
            self.other = not here
            self.decided = now


def next_delays(tape, heard, other=None):
    """All next answers on a public cycle with an unknown starting phase.

    A witness, when requested, answers only at the last entrance heard.
    No consistent phase gives the empty set. A singleton licenses a forecast.
    """
    if not tape or not heard:
        raise ValueError("supply a calibration and at least one report")
    n = len(tape)
    return {tape[(i+1) % n][0] for i, (_, flag) in enumerate(tape)
            if (other is None or flag == other)
            and all(tape[(i-j) % n][0] == d for j, d in enumerate(reversed(heard)))}


def exit_forecast(tape, heard, *, direct, spare=False):
    """Try the calibrated forecast. Consult one exit only to settle a tie.

    On the rider's own exit a direct road stands for 'other'. On the
    visiting letter's input the convention is reversed. Neither convention
    guarantees the old forecast survives a change of traffic.
    """
    answers = next_delays(tape, heard)
    if len(answers) <= 1:
        return answers
    return next_delays(tape, heard, other=direct != spare)


class CompanionHand:
    """Anna sets zero at her first 668. Read there before advancing.

    A caller supplies one tick per junction, or one per knock including
    waits. The hand has no station counter or access to Eve's company.
    """

    def __init__(self, *, waits=False):
        self.places, self.present = (13, 6) if waits else (3, 1)
        self.face = 0

    def tick(self):
        self.face = (self.face + 1) % self.places

    def read(self):
        if self.face not in (0, self.present):
            raise ValueError("off the calibrated street")
        return self.face == self.present


def penny_relay(door, flash, traveller=None):
    """Flip a stationary penny on a flash. Show it to a caller, if any.
    The caller flips their own penny when the stationary one shows tails.
    """
    door ^= flash
    return door, None if traveller is None else traveller ^ door


class PreviousKnock:
    """Entrance 990 reads 997's previous occupancy, then refresh the lamp.
    The face counts are calibrated on the two usual launches of seed 149.
    """

    def __init__(self):
        self.lit = None

    def read(self, occupied):
        old, self.lit = self.lit, occupied
        return None if old is None else (6 if old else 2)


class CircuitHand:
    """One click per delivered hop. Only the marks at the arrivals are public.

    Count up to the first partner. Thereafter keep the current hand size
    and face, with two receipts for the two different partners.
    """

    def __init__(self):
        self.places = self.face = 0
        self.owed = {"before", "after"}

    def tick(self, mark):
        self.face += 1
        if self.places:
            self.face %= self.places
        if mark is None:
            return None
        if mark == "home":
            if self.owed:
                raise ValueError("missing a partner on the lap")
        elif mark in self.owed:
            self.owed.remove(mark)
        else:
            raise ValueError("another exchange or a repeated mark")
        self.places = gcd(self.places, self.face)
        self.face = 0
        return self.places if mark == "home" else None


def common_hand(invitations, trades, root):
    """Which hand works on the history connected to one letter?

    Guests report only (host, hops). The undated pairs actually exchanged
    exits. Return the hand size and the opening face of each connected seal.
    """
    if {y for y, _ in invitations.values()} != set(invitations):
        raise ValueError("each host must have one guest")
    constraints = {}
    for guest, (host, gap) in invitations.items():
        if gap <= 0:
            raise ValueError("the first return must take a positive number of hops")
        constraints[guest] = [(host, gap)]
    for a, b in trades:
        constraints[a].append((b, 0))
        constraints[b].append((a, 0))
    # Each invitation lies on a directed cycle. Its reverse can therefore
    # be reached too. Keep the first total and charge subsequent differences.
    distance = {root: 0}
    pending = [root]
    size = 0
    while pending:
        x = pending.pop()
        for y, step in constraints[x]:
            proposed = distance[x] + step
            if y in distance:
                size = gcd(size, proposed - distance[y])
            else:
                distance[y] = proposed
                pending.append(y)
    return size, {k: v % size for k, v in distance.items()}


class CompanyReader:
    """One bit on reaching a junction. Silence during waits conveys nothing.

    The lamp is on when somebody else is there. Recognize punctuation in
    the last eight visits, then take the next bit as the answer.
    """

    def __init__(self):
        self.recent = ()
        self.answer = None

    def visit(self, together):
        if self.answer is None:
            if self.recent == (0, 0, 1, 0, 0, 0, 0, 1):
                self.answer = bool(together)
            else:
                self.recent = self.recent[-7:] + (int(together),)
        return self.answer


class WatchHand:
    """One travelling seal. Fit a penny at a meeting or a return to launch."""

    def __init__(self, penny=None):
        if penny not in (None, "company", "home"):
            raise ValueError("choose no penny, company, or home")
        self.penny = penny
        self.face = None if penny is None else False

    def cross(self, *, company, home):
        # The same flip undoes this arrival when leaving in reverse.
        if (self.penny == "company" and company) or (self.penny == "home" and home):
            self.face = not self.face

    def accepts(self, face_at_mark):
        """Called locally at a coincidence. No dates or path lengths."""
        return self.face == face_at_mark


def street_age(calls):
    """Date waking on the sixteen streets of growth/WHEN.md.

    One reading per audible appointment, starting with the lone caller
    who wakes us. There are no empty appointments up to the verdict in
    this deal. A hand with three positions advances once per appointment.
    """
    hand = singles = 0
    for count in calls:
        if count not in (1, 2) or (not singles and count != 1):
            raise ValueError("start with the waking caller, then give ones or twos")
        if count == 1:
            singles += 1
            if singles == 11:
                even = hand
            if singles == 47:
                odd = (hand + even - 1) % 3
                return 1416 + 8*(even + odd)
        hand = (hand + 1) % 3
    return None


def anna_date(wait):
    """In the sisters' deal, elapsed knocks from waking to Anna's short call."""
    if not isinstance(wait, int) or wait <= 0 or wait % 4:
        raise ValueError("expected whole appointments after waking")
    return (3336 - wait) // 2


def echo_date(dates, *, site=240, restored=False):
    """Local dates of shortages, starting at waking, after any replacement.

    A burst begins after more than 200 quiet knocks. The two westward
    journeys run from burst 2 to 3 and 8 to 9. See growth/CALENDARS.md
    for the two separate calibrations.
    """
    if restored and site != 240:
        raise ValueError("the replacement trial is calibrated at corner 240")
    bursts = []
    previous = None
    for t in dates:
        if not isinstance(t, int) or t % 4:
            raise ValueError("expected whole appointments")
        if (previous is None and t != 0) or (previous is not None and t <= previous):
            raise ValueError("give increasing appointment dates starting at zero")
        if previous is None or t - previous > 200:
            bursts.append(t)
        previous = t
        if len(bursts) == 9:
            half = (bursts[2] - bursts[1] + bursts[8] - bursts[7]) // 2
            return 4426 - half if restored else half - (1546 + 6*(site - 240))
    return None


def corrected_date(anna, wall):
    """Either the agreed street or one extra exchange at 98..101 on knock 800."""
    return anna + (anna - wall)


def mean_company(counts):
    """Each reporting cell sends its letter count once, including all waits."""
    pairs = letters = 0
    for c in counts:
        if not isinstance(c, int) or c < 0:
            raise ValueError("expected nonnegative integer counts")
        letters += c
        pairs += c*(c-1)
    if not letters:
        raise ValueError("no letter to sample")
    return Fraction(pairs, letters)


def galaxy_turn(first_home, *, strength):
    """0 names ADEA, 1 names AEDA. Which launch site will Alice visit next?

    The post's rule is public. Only its side of one matters to the decoder.
    """
    if not 0 <= strength <= 2 or strength == 1:
        raise ValueError("need an informative post from the rotation game")
    if not isinstance(first_home, int) or first_home not in (0, 1):
        raise ValueError("need a resolved first return")
    return ("ED" if strength < 1 else "DE")[first_home]


def is_zero(value):
    return value == 0


def marked_triples(arrivals, *, event=is_zero):
    """Count marks and eligible middles on a single, possibly undated record.

    Mark a middle when both neighbours satisfy event. Triples overlap.
    """
    older = previous = False
    marks = length = 0
    for value in arrivals:
        hit = bool(event(value))
        marks += older and hit
        older, previous = previous, hit
        length += 1
    return marks, max(0, length - 2)


class FlockSetup(NamedTuple):
    """Public recipe for the initial coordinates in notebook D (metres)."""
    layout: str = "closed"
    alice_distance: float = 8.0
    gate_distance: Optional[float] = None


Point = Tuple[float, float, float]


class BirdRecord(NamedTuple):
    """One frame interval starting at release. The clock reads model steps."""
    setup: FlockSetup
    sign: int
    start: Point
    finish: Point
    steps: Fraction


def signed_travel(record):
    """Displacement along the imposed turn, in metres."""
    return record.sign * (record.finish[2] - record.start[2])


def heading_counts(record):
    """Decode (straight moves, tilted moves) on a legal noiseless base-release record."""
    if record.setup not in (FlockSetup(), FlockSetup("open")) or not 0 <= record.steps <= 1:
        raise ValueError("the two-heading decoder is certified only through the first base step")
    angle = radians(2)
    tilted = round(signed_travel(record) / (0.2 * sin(angle)))
    forward_distance = record.finish[0] - record.start[0]
    straight = round(forward_distance / 0.2 - tilted * cos(angle))
    return straight, tilted


def excludes_seven(record):
    """Certificates from a release frame. False means this test gives no exclusion."""
    if not 0 < record.steps <= 1:
        return False
    if record.setup.layout == "closed" and 8 <= record.setup.alice_distance <= 16:
        return signed_travel(record) > 0
    if record.setup == FlockSetup("open"):
        straight, tilted = heading_counts(record)
        return tilted > 0 and straight + tilted == 9 * record.steps
    return False


def red_counts(flashes, predecessor=None):
    """Exact support on a legal ordered tape of either deal, optionally with card 0."""
    if predecessor not in (None, "R", "B"):
        raise ValueError("the reference card must be R or B")
    length, balance = _relative_window(flashes)
    k = (length + balance) // 2
    if predecessor == "R":
        return {k}
    if predecessor == "B":
        return {length - k}
    return {k, length - k}


def red_counts_from_total(length, total, deal, offset=None):
    """Possible red counts after discarding the order of the entry flashes."""
    if deal == "paired":
        counts = set()
        for square in squared_errors_from_total(length, total, offset):
            imbalance = isqrt(int(4 * square))
            counts.update(((length - imbalance) // 2, (length + imbalance) // 2))
        return counts
    if deal != "independent" or offset is not None or length < 0:
        raise ValueError("specify an independent deal or a paired deal with optional offset")
    if not 0 <= total <= length:
        return set()
    if length == 0:
        return {0}
    counts = set()
    for internal_changes in (total, total - 1):  # the entry comparison may have flashed
        if 0 <= internal_changes < length:
            if internal_changes == 0:
                counts.update((0, length))
            else:
                fewer_runs = (internal_changes + 1) // 2
                counts.update(range(fewer_runs, length - fewer_runs + 1))
    return counts


def _least_divisor(n):
    """Smallest divisor greater than one, for a public candidate n >= 2."""
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


def prime_power_base(n):
    """Return p if the public candidate is p**e for e >= 1."""
    if n < 2:
        return None
    p = _least_divisor(n)
    while n % p == 0:
        n //= p
    return p if n == 1 else None


def valuation(n, p):
    """Exponent on a public nonnegative candidate. Every p**e divides zero."""
    if n < 0 or p < 2 or _least_divisor(p) != p:
        raise ValueError("expected a nonnegative integer and a prime")
    if n == 0:
        return inf
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def card_arithmetic(counts, modulus, prime):
    """A singleton answer set settles that question on the supplied public support."""
    if modulus < 1:
        raise ValueError("use a positive divisor for divisibility and coprimality")
    counts = set(counts)
    return {
        "divisible": {n % modulus == 0 for n in counts},
        "valuation": {valuation(n, prime) for n in counts},
        "coprime": {gcd(n, modulus) == 1 for n in counts},
        "prime": {n >= 2 and _least_divisor(n) == n for n in counts},
        "prime_power": {prime_power_base(n) is not None for n in counts},
    }


class DialFilm(NamedTuple):
    """Calibrated pair orders, public strokes (None for a free choice), end-tick lamps."""
    orders: Tuple[int, ...]
    strokes: Tuple[Optional[int], ...]
    lamps: Tuple[Tuple[bool, ...], ...]


def final_lamp_reading(frames, *, latch_ab):
    """Read the stream once, keeping the last frame and, if armed, AB on tick 1."""
    last = saved = None
    for tick, frame in enumerate(frames, 1):
        if latch_ab and tick == 1:
            saved = frame[0]
        last = frame
    if last is None:
        raise ValueError("the late reading requires at least one frame")
    return last, saved


def _lcm(a, b):
    return a // gcd(a, b) * b


class ProductAnswers(NamedTuple):
    """All possible products at one cut of a legal film, by divisibility tests."""
    fixed_product: int
    required: int  # least possible product of free instructions by the cut
    fixed_only: bool
    dark_tests: Tuple[Tuple[int, int], ...]  # (unmet order, required free product at its block)

    @property
    def common_divisor(self):
        return self.fixed_product * self.required

    def allows(self, n):
        if n < 1 or n % self.common_divisor:
            return False
        if self.fixed_only:
            return n == self.common_divisor
        free_product = n // self.fixed_product
        return all(_lcm(free_product, later_required) % order != 0
                   for order, later_required in self.dark_tests)

    def valuations(self, p):
        """Inclusive minimum and maximum on the film. None means no upper bound."""
        low = valuation(self.common_divisor, p)
        if self.fixed_only:
            return low, low
        # Beyond every lamp's exponent, further p's cannot change any test.
        depth = max((valuation(order, p) for order, _ in self.dark_tests), default=0)
        candidate = self.common_divisor
        for extra in range(1, depth + 1):
            candidate *= p
            if not self.allows(candidate):
                return low, low + extra - 1
        return low, None

    def power_exponents(self, p):
        """Exactly which positive exponents e permit the candidate p**e."""
        low, high = self.valuations(p)
        if p**low != self.common_divisor or high == 0:
            return None
        return max(1, low), high


def product_answers(film, cut=None):
    """Decode N at cut 0..T using all T frames. Free instructions are positive integers."""
    if cut is None:
        cut = len(film.strokes)
    if len(film.lamps) != len(film.strokes) or not 0 <= cut <= len(film.strokes):
        raise ValueError("one lamp frame per stroke and a cut in the film are required")
    if any(order < 1 for order in film.orders):
        raise ValueError("comparison orders must be positive")
    fixed = cut_fixed = 1
    cut_block = 0
    required, dark = [1], [set()]
    for tick, (stroke, frame) in enumerate(zip(film.strokes, film.lamps), 1):
        if stroke is None:
            required.append(required[-1])
            dark.append(set())
        elif stroke >= 1:
            fixed *= stroke
        else:
            raise ValueError("a printed multiplier must be positive")
        if len(frame) != len(film.orders):
            raise ValueError("each frame needs one bit per comparison")
        for order, lit in zip(film.orders, frame):
            if lit not in (False, True):
                raise ValueError("lamp readings must be bits")
            reduced = order // gcd(order, fixed)
            if lit:
                required[-1] = _lcm(required[-1], reduced)
            else:
                dark[-1].add(reduced)
        if tick == cut:
            cut_fixed, cut_block = fixed, len(required) - 1
    if required[0] != 1 or any(minimum % order == 0
                               for minimum, unlit in zip(required, dark) for order in unlit):
        raise ValueError("no instruction history produces these lamp readings")
    tests = {(order, required[b]) for b in range(cut_block, len(required)) for order in dark[b]}
    return ProductAnswers(cut_fixed, required[cut_block], cut_block == 0, tuple(sorted(tests)))


def repair_order(door, bright):
    """At the second arrival, the two doors name the two possible payers."""
    if door not in ("straight", "detour") or type(bright) is not bool:
        raise ValueError("wait for a named door and a definite lamp reading")
    if bright:
        return None
    return 0 if door == "straight" else 1


def road_from_receipts(tape):
    """Six split tickets. A 1 carries the stamp of a separate return.

    Discard the two opening tickets. A fixed three alternates, a fixed
    four keeps paying, and the moving turnout has both a 0 and a pair of 1s.
    """
    if len(tape) != 6 or any(mark not in "01" for mark in tape):
        raise ValueError("give six completed tickets as a word of 0s and 1s")
    last = tape[2:]
    if last == "1111":
        return "4"
    if last in ("0101", "1010"):
        return "3"
    if last in ("0110", "1101", "1011"):
        return "live"
    raise ValueError("the last four tickets break the three-road promise")


def roads_from_total(tickets, punches):
    """Read a box filled from launch. Only its capacity and punch tally survive."""
    if type(tickets) is not int or type(punches) is not int or not 0 <= punches <= tickets:
        raise ValueError("the punch count must fit in the box")
    if tickets <= 1:
        return ("3", "4", "live")
    # See notes/UNIVERSE.md, The fifteenth ticket. Each full period adds a fixed sum.
    bands = (("3", (tickets - 1) // 2, tickets // 2 + 1),
             ("4", tickets - 2, tickets),
             ("live", 2 * tickets // 3 - 1, 2 * tickets // 3 + 1))
    return tuple(road for road, low, high in bands if low <= punches <= high)


def read_marks(own_total, reply):
    """After you. Subtract one private total from the first public replacement.

    The largest Fibonacci summand F[n+6] names the length n. The mark on
    addition i, counting from 1, contributes F[n+4-i]. See notes/AFTER-YOU.md.
    """
    if any(type(x) is not int or x <= 0 for x in (own_total, reply)):
        raise ValueError("give a positive total and a positive reply")
    total = reply - own_total
    fib = [0, 1]
    while fib[-1] <= total:
        fib.append(fib[-1] + fib[-2])
    leader = len(fib) - 2  # The next number is the first one too large.
    n = leader - 6
    if n < 2:
        raise ValueError("the other total is too small for a letter")
    rest = total - fib[leader]
    marks = []
    for i in range(1, n + 1):
        weight = fib[n + 4 - i]
        if rest >= weight:
            rest -= weight
            marks.append("+")
        else:
            marks.append(".")
    strokes = "".join(marks)
    if rest or "++" in strokes or strokes.endswith("+"):
        raise ValueError("the total cannot come from this spelling rule")
    return strokes


def read_letter(own_total, reply):
    """Read the first complete word from the two numbers at the join."""
    strokes = read_marks(own_total, reply)
    # Later work can include further letters. Read only through the first stop.
    bits = []
    pos = 0
    while pos < len(strokes):
        if strokes.startswith("+.", pos):
            return "".join(bits)
        if strokes.startswith("..", pos):
            bits.append("0")
            pos += 2
        elif strokes.startswith(".+.", pos):
            bits.append("1")
            pos += 3
        else:
            break
    raise ValueError("there is no complete letter in this total")


def read_456(reply):
    """First replacement after my helper meets one of the two four-traveller exits."""
    if type(reply) is not int or reply not in (2388, 2389):
        raise ValueError("wait for a reply from the table at 456")
    return reply - 2388


def read_addition(word, reply, *, together=False):
    """The two free slips were both due to say word. What made the first one?

    Return the two summands in increasing order. A second call of word
    consumes the evidence. With the agreed join, subtract the other slip's
    total too. Neither a name nor a timestamp reaches this reader.
    """
    if any(type(n) is not int or n <= 0 for n in (word, reply)):
        raise ValueError("give two positive replacements")
    if not together and reply == word:
        return None
    kept = reply - (2 if together else 1)*word
    if not 0 < word-kept < kept:
        raise ValueError("the two words break the common total promise")
    return word-kept, kept


def read_right_join(word, reply, partner):
    """Both can write word on the right. My partner meets the writer first.

    The unused slip then joins them and the result makes one replacement.
    Did the FIRST join produce equal entries?
    """
    _, kept = read_addition(word, reply-sum(partner), together=True)
    return kept+partner[0] == word+partner[1]


def read_meeting(device, reply):
    """Use just the prepared slips and one replacement at the common ear."""
    if type(reply) is not int:
        raise ValueError("wait for the ear's first replacement")
    c = sum(device.ear)
    p = reply - 4*c - max(device.ear)
    for depth, helper in enumerate(device.inlets):
        x = sum(helper)
        if p == 3*x:
            return depth, "LL"
        if p == c - 2*x - max(helper):
            return depth, "RR"
    raise ValueError("the number does not fit this receiver")


def echo_contacts(age, work):
    """One beat per edge each way, with paid additions on the outward trip.

    Use the listener's own elapsed beats and the tally on this reply.
    A silent worker still adds to the tally passed to its neighbour.
    """
    if type(age) is not int or type(work) is not int or work < 0:
        raise ValueError("give a whole number of beats and a nonnegative tally")
    contacts, odd = divmod(age - work, 2)
    if odd or contacts < 1:
        raise ValueError("this receipt cannot make a round trip")
    return contacts


def sky_rim(counts):
    """Keep only occupied windows in circular order, with neither end marked.

    The holder may turn the strip over or start reading at any window.
    Return one spelling shared by all such readings.
    """
    counts = tuple(counts)
    if not counts or any(type(n) is not int or n < 0 for n in counts):
        raise ValueError("give a nonempty ring of arrival counts")
    rim = bytes(n > 0 for n in counts)
    return min(word[i:]+word[:i] for word in (rim, rim[::-1]) for i in range(len(rim)))


def pointing_word(counts, mark, *, neighbours=False):
    """What can I write without giving my compass number or handedness?"""
    if not 0 <= mark < len(counts) or counts[mark] <= 0:
        raise ValueError("choose a lit mark on your own compass")
    if not neighbours:
        return (counts[mark],)
    a, b = counts[mark-1], counts[(mark+1) % len(counts)]
    return counts[mark], min(a, b), max(a, b)


def pointing_index(counts, *, neighbours=False):
    """File the lit marks of one local reading under their possible descriptions."""
    index = {}
    for mark, n in enumerate(counts):
        if n:
            word = pointing_word(counts, mark, neighbours=neighbours)
            index.setdefault(word, []).append(mark)
    return index


def pointing_forecast(sections):
    """Predict the number of lit sections from Dido's returned pair alone."""
    sections = tuple(sections)
    if len(sections) != 2 or any(type(n) is not int or n < 0 for n in sections):
        raise ValueError("give two nonnegative section counts")
    return sum(n > 0 for n in sections)


def pointing_count_forecast(count):
    """Before fitting, predict from Alice's own coarse count at her selected mark."""
    if type(count) is not int or count < 0:
        raise ValueError("give one nonnegative arrival count")
    return min(count, 2)


def read_nine(reply, first_total=14, partner_total=7):
    """Read the kept entry from a last word, with two public totals.

    The first join of two positive slips was allowed zero or one move
    before the last partner joined. None means the word certifies zero
    earlier moves, not that silence is an answer.
    """
    if (type(reply) is not int or type(first_total) is not int
            or type(partner_total) is not int
            or reply <= 0 or first_total < 4 or partner_total < 2):
        raise ValueError("give a spoken word and the two positive input totals")
    kept = reply - first_total - partner_total
    if kept == 0:
        if first_total == 4 and partner_total == 2:
            raise ValueError("the only promised final slip is at rest")
        return None
    if not first_total // 2 < kept <= first_total - 2:
        raise ValueError("word is incompatible with the promised first join")
    return kept


def read_nine_probe(reply, helper=(3, 1), *, first_total=14, rivals=(8, 9)):
    """Hear only the second word after lending a fresh asymmetric slip.

    The first join has already moved once, and its kept entry belongs to
    the public rival set. Return (kept, original side) if this second
    word determines both. Decline a collision. Refuse a setup in which
    a promised candidate could rest before speaking.
    """
    helper = tuple(helper)
    rivals = tuple(rivals)
    if (type(reply) is not int or reply <= 0 or type(first_total) is not int
            or first_total < 4 or len(helper) != 2
            or any(type(n) is not int or n <= 0 for n in helper)
            or not rivals or any(type(n) is not int
                                 or not first_total // 2 < n <= first_total - 2
                                 for n in rivals)):
        raise ValueError("give a spoken word, two helper entries and promised kept entries")
    matches = []
    for kept in dict.fromkeys(rivals):
        for side, (a, b) in (("left", (kept, first_total)),
                            ("right", (first_total, kept))):
            left, right = a + helper[0], b + helper[1]
            if left == right:
                raise ValueError("this helper can silence a promised slip")
            if reply == left + right + max(left, right):
                matches.append((kept, side))
    if not matches:
        raise ValueError("word is incompatible with the promised probe")
    return matches[0] if len(matches) == 1 else None


def heard_nine(first, second):
    """Two fresh words from a handed-over sum-seven slip.

    The sender has taken one move and joined (1, 1), in either order.
    Return whether the join happened first, using the kept entry in the
    two fresh words. Only a complete legal pair is a report.
    """
    if type(first) is not int or type(second) is not int:
        raise ValueError("give two integer replacement words")
    kept = second - first
    if kept == 8 and 13 <= first <= 15:
        return False
    if kept == 9 and 14 <= first <= 16:
        return True
    raise ValueError("the words break the sum-seven preparation promise")
