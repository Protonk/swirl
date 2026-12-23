"""Turn the displayed arithmetic and selected table cells into Lean statements.

Only numbers, pairs, four named slips and the operations below can enter
the generated code. Unknown display forms fail the build.
"""

import re
import subprocess

PAIR = r"\([0-9]+,[0-9]+\)"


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


def displays(text):
    for block in re.findall(r"\$\$(.*?)\$\$", text, re.S):
        for line in re.split(r"\n|\\q?quad\b", block):
            line = re.sub(r"\\(?:begin|end)\{aligned\}|\\text\{[^}]*\}|&|\s", "", line)
            line = line.removesuffix("\\\\").rstrip(".,")
            if line:
                yield from display(line)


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

    rows = table(books["Fifty-Five"], "| First pair for $Q$ | First pair for $E$ | Tables used |", 3)
    for (q, e, count), (first, second, theorem) in zip(rows, (
            ("P+Q", "A+E", "six_bypass_path"), ("A+P", "A+E", "six_one_path"), ("A+P", "A+P", "twice_path"))):
        if (q, e) != (first, second) or not re.fullmatch("[0-9]+", count):
            raise ValueError("Match each six-slip route with its construction")
        yield (f"Spend.LegalRun 55 (Spend.opening ++ [Spend.A,Spend.P]) "
               f"[(195,110),(110,195)] {count} [195,195] := Spend.{theorem}")


def goals(books):
    problems = []
    for book in books.values():
        problems.extend(displays(book))
    problems.extend(tables(books))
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
