"""Turn the displayed arithmetic and selected table cells into Lean statements.

Only numbers, pairs, four named slips and the operations below can enter
the generated code. Unknown display forms fail the build.
"""

import re
import subprocess

PAIR = r"\([0-9]+,[0-9]+\)"
HEADER = "| Where 195 was written | Calls | Marks | Slip left | Send | Next call |"
CASES = (("Opposite sides", "true"), ("Both left", "false"))


def comparison_table(text, values):
    """Typeset the right side of Rocq's checked one_more_zero equality."""
    rows = [HEADER, "|---|---|---|---|---|---|"]
    for (label, _), (a, b, i, j, x, y, u, v, n) in zip(CASES, values):
        rows.append(f"| {label} | {a}, {b} | {i}{j} | $({x},{y})$ | $({u},{v})$ | {n} |")
    if text.count(HEADER) != 1:
        raise ValueError("Expected the table in One more zero")
    before, rest = text.split(HEADER)
    _, after = rest.split("\n\n", 1)
    return before + "\n".join(rows) + "\n\n" + after


def slip(expr):
    if expr in ("A", "E", "P", "Q"):
        return "Spend." + expr
    if re.fullmatch(PAIR, expr):
        return f"({expr} : Slip)"
    depth = 0
    for i, ch in enumerate(expr):
        if ch == "+" and depth == 0:
            return f"(join {slip(expr[:i])} {slip(expr[i+1:])})"
        depth += (ch == "(") - (ch == ")")
        if depth < 0:
            break
    if not depth and expr.startswith("(") and expr.endswith(")"):
        return slip(expr[1:-1])
    raise ValueError(f"Unknown expression in print: {expr}")


def display(line):
    if re.fullmatch(r"[0-9]+\+[0-9]+=[0-9]+", line):
        yield line
        return
    if line == r"2n+r\lec":
        yield ("∀ {e n : Nat} {xs out : List Slip}, 0 < e → Spend.Run e xs out n → "
               "(∀ a ∈ xs, Spend.ok e a) → 2*n + Spend.cost e out ≤ Spend.cost e xs := @Spend.budget")
        return
    parts = re.split(r"(=|\\longrightarrow)", line)
    if len(parts) < 3:
        raise ValueError(f"Unknown display in print: {line}")
    for left, op, right in zip(parts[::2], parts[1::2], parts[2::2]):
        a, b = slip(left), slip(right)
        if op == "=":
            yield f"{a} = {b}"
        else:
            yield f"Receipt.ordinary {a} = some (Receipt.mark {a}, {b})"


def displays(text, *, check_joins=False):
    if "$" in text.splitlines() or text.splitlines().count("$$") % 2:
        raise ValueError("Use paired $$ delimiters for each printed calculation")
    for block in re.findall(r"\$\$(.*?)\$\$", text, re.S):
        block = block.replace("\n\\longrightarrow", "\\longrightarrow")
        for line in re.split(r"\n|\\q?quad\b", block):
            line = re.sub(r"\\(?:begin|end)\{aligned\}|\\text\{[^}]*\}|&|\s", "", line)
            line = line.removesuffix("\\\\").rstrip(".,")
            if line:
                if check_joins:
                    for a, b in re.findall(rf"({PAIR})\+({PAIR})", line):
                        yield (f"Spend.JoinAllowed {a} {b} := by "
                               "simp [Spend.JoinAllowed, Spend.fits_iff, ThreeHands.held, Live, admissible]")
                yield from display(line)


def begin_again(text):
    """Read Alice's opening and check the joins as well as the sums."""
    hand = re.search(rf"\$\$\s*({PAIR})\\qquad\s*({PAIR})\\qquad\s*({PAIR})\s*\$\$", text)
    if not hand:
        raise ValueError("Expected Alice's three slips in Begin, again.")
    yield f"Delivery.originals.map Reach.Piece.slip = [{','.join(hand.groups())}]"
    yield from displays(text[:hand.start()] + text[hand.end():], check_joins=True)


def table(text, header, size):
    if text.count(header) != 1:
        raise ValueError(f"Need one table beginning {header}")
    lines = text.split(header)[1].split("\n\n", 1)[0].splitlines()[2:]
    if len(lines) != size:
        raise ValueError(f"Expected {size} rows after {header}")
    return [[c.strip().strip("$") for c in row.strip("|").split("|")] for row in lines]


def tables(books):
    rows = table(books["Conditions"], "| Arrival | Send $P$ | Send $Q$ | Send $P+Q$ |", 3)
    for (label, *cells), offer in zip(rows, ("a", "e", "j")):
        if len(cells) != 3:
            raise ValueError("Check the three possible payments")
        yield f"Discovery.slip .{offer} = {slip(label.split('$')[-1])}"
        for cell, choice in zip(cells, ("a", "e", "j")):
            value = f"(Discovery.spend .{offer} .{choice})"
            if re.fullmatch("[0-9]+", cell):
                yield f"Spend.mass {value} = {cell} ∧ (Receipt.ordinary {value}).isSome"
            elif re.fullmatch(r"\(([0-9]+),\1\)", cell):
                yield f"{value} = {slip(cell)} ∧ move {value} = none"
            else:
                raise ValueError(f"Check the promised sum or table {cell}")

    header = "| First join | Slip after 36 | Your next sum | X already used |"
    rows = table(books["Conditions"], header, 3)
    orders = (("X with Y", "(10,10)", "1"), ("X with Z", "(12,17)", "2.1"),
              ("Y with Z", "(10,13)", "2.2"))
    for i, ((pair, s, n, used), (name, joined, proof)) in enumerate(zip(rows, orders)):
        if pair != name or not re.fullmatch("[0-9]+", n) or used not in ("Yes", "No"):
            raise ValueError("Check the first join and remaining work at 36")
        bit = "true" if used == "Yes" else "false"
        yield (f"Delivery.printed {i} = some ({joined}, {slip(s)}, {n}, {bit}) "
               f":= Delivery.printed_rows.{proof}")

    rows = table(books["Third Zero"], "| Hand | Arrival | Slip after joining | Calls | Marks |", 4)
    seen = set()
    for hand, arrival, pair, calls, marks in rows:
        if (hand not in ("Left", "Right") or arrival not in ("E", "J")
                or not re.fullmatch("[0-9]+, [0-9]+", calls) or not re.fullmatch("[01]{2}", marks)):
            raise ValueError("Check the hands, arrivals, calls and marks")
        args = f"{hand == 'Right'} {arrival == 'J'}".lower()
        seen.add(args)
        bits = ", ".join("true" if m == "1" else "false" for m in marks)
        s, t = f"(Receipt.paid {args})", f"(Receipt.middle {args})"
        yield (f"{s} = {slip(pair)} ∧ [Spend.mass {s}, Spend.mass {t}] = [{calls}] ∧ "
               f"[Receipt.mark {s}, Receipt.mark {t}] = [{bits}]")
    if len(seen) != 4:
        raise ValueError("Both hands need both arrivals")

    rows = table(books["Third Zero"], "| First pair joined | Calls on E | Calls on J |", 3)
    for (pair, eve, joined), (label, kind) in zip(rows, (("P,T", "payment"), ("T,X", "tagArrival"),
                                                        ("P,X", "payArrival"))):
        if pair != label:
            raise ValueError(f"Expected first pair {label}")
        for b, calls in (("false", eve), ("true", joined)):
            if not re.fullmatch("[0-9]+, [0-9]+", calls):
                raise ValueError("Expected two calls")
            yield f"(Third.freeRoute .{kind} {b}).map Prod.fst = some [{calls}]"

    rows = table(books["Third Zero"], HEADER, len(CASES))
    for (title, calls, marks, remainder, offer, next_call), (label, flag) in zip(rows, CASES):
        if (title != label or not re.fullmatch("[0-9]+, [0-9]+", calls)
                or not re.fullmatch("[01]{2}", marks) or not re.fullmatch("[0-9]+", next_call)):
            raise ValueError("Check the calls, marks and help in One more zero")
        bits = ", ".join("true" if m == "1" else "false" for m in marks)
        yield (f"MoreZero.row {flag} = some ({calls}, {bits}, {slip(remainder)}, "
               f"{slip(offer)}, {next_call}) := MoreZero.rows.{'1' if flag == 'true' else '2'}")

    rows = table(books["Third Zero"], "| Case | Fourth call | Fifth call | When the visitor joins |", 2)
    for (case, fourth, fifth, when), (label, flag) in zip(rows, CASES):
        if case != label or not all(re.fullmatch("[0-9]+", w) for w in (fourth, fifth)):
            raise ValueError("Check the words around the visitor's join")
        if when == "Before the fourth call":
            words = f"[] [{fourth},{fifth}]"
        elif when == "Before the fifth call":
            words = f"[{fourth}] [{fifth}]"
        else:
            raise ValueError("Check the place of the visitor's join")
        result, part = ("(7414,12026)", 1) if flag == "true" else ("(11780,7251)", 2)
        yield (f"Complement.printedRow {flag} {words} = some {result} "
               f":= Complement.printed_rows.{part}")

    rows = table(books["Fifty-Five"], "| First pair for $Q$ | First pair for $E$ | Tables used |", 3)
    for (q, e, count), (first, second, theorem) in zip(rows, (
            ("P+Q", "A+E", "six_bypass_path"), ("A+P", "A+E", "six_one_path"), ("A+P", "A+P", "twice_path"))):
        if (q, e) != (first, second) or not re.fullmatch("[0-9]+", count):
            raise ValueError("Match each six-slip route with its construction")
        yield (f"Spend.LegalRun 55 (Spend.opening ++ [Spend.A,Spend.P]) "
               f"[(195,110),(110,195)] {count} [195,195] := Spend.{theorem}")


def earlier_additions(text):
    """Bind the quantified conclusion to its stated supply and actual calls."""
    claim = re.search(
        r"If Alice herself makes the addition that says ([0-9]+), at least two additions of "
        r"([0-9]+) have already taken place\.\*\*\s+She need never have heard them\.\s+"
        rf"We can start with any number of \$({PAIR})\$, \$({PAIR})\$ and \$({PAIR})\$\.", text)
    if not claim:
        raise ValueError("Check the statement and starting slips in What 1800 can tell Alice")
    target, earlier, a, b, guest = claim.groups()
    return ("∀ {xs out : List Slip} {address n : Nat} {words : List Nat}, "
            f"(∀ s ∈ xs, s = {a} ∨ s = {b} ∨ s = {guest}) → "
            f"Spend.LegalRun address xs out n words → {target} ∈ words → "
            f"2 ≤ (words.takeWhile (· != {target})).count {earlier} := @Before.two_earlier")


def goals(books):
    problems = []
    for book in books.values():
        problems.extend(displays(book))
    problems.extend(tables(books))
    problems.append(earlier_additions(books["Fifty-Five"]))
    if not any("@Spend.budget" in x for x in problems):
        raise ValueError("Missing the displayed spending bound")
    return problems


def check(root, problems):
    lines = ["import Swirl", "open Swirl"]
    for goal in problems:
        proof = "" if " := " in goal else " := by decide"
        lines.append(f"example : {goal}{proof}")
    for args in (["build"], ["env", "lean", "Audit.lean"], ["env", "lean", "--stdin"]):
        result = subprocess.run(["lake", *args], cwd=root / "formal", text=True,
                                input="\n".join(lines) + "\n" if "--stdin" in args else None,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode:
            raise ValueError(result.stdout)
    print(f"Lean checked {len(problems)} printed calculations and claims.")
