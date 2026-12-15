"""Prepare the retirement, fresh shift and reunion with the same numbered seats."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[1]))
from reports.flight import flight

SEED = 20261216
ASTRA, SOL = "gpt-6.3-astra", "gpt-6.2-sol"
STAGES = ("owners", "staff", "reunion")
REMINDER = {"from": "handover", "to": "move",
            "source": "For each new keeper the first delivery consists only of that order and the identity of the visitor at her own door.",
            "local": "At 5/4 and at 5/3, each newcomer hears only the incoming order and recognizes her own visitor on the first delivery.",
            "before": "Can the replacements now take the job?"}


def roster(seed):
    rng = random.Random(seed)
    rows = []
    for model, size, forms in [(ASTRA, 2, ["omit", "local", "source", "omit"]),
                               (SOL, 5, ["omit", "local", "source", "local", "source"]*2)]:
        for i, arm in enumerate(("cold", "lamp")):
            repeats = forms[i*size:(i+1)*size]
            rng.shuffle(repeats)
            for j, repeat in enumerate(repeats):
                successor = ASTRA if model == SOL and j < 2 else SOL
                rows.append((model, arm+"-"+repeat, successor))
    rng.shuffle(rows)
    owners, staff = [], []
    for i, (model, route, successor) in enumerate(rows, 1):
        seat = f"{i:02}"
        owners.append((seat, model, "owner", route))
        staff.append((seat, successor, "staff", "manual"))
    return owners, staff


def omitted(staff, seed, ending):
    """Randomize the final question without changing a seat or an earlier card."""
    result = []
    for family in (ASTRA, SOL):
        group = [s for s, model, *_ in staff if model == family]
        if ending == "split":
            random.Random(f"{seed}/ending/{family}").shuffle(group)
            group = group[:len(group)//2]
        if ending != "printed":
            result.extend(group)
    return sorted(result)


def packet(stage, route, answers, omit=False):
    sections = (HERE / "cards.md").read_text().split("\n## ")[1:]
    cards = dict(s.strip().split("\n\n", 1) for s in sections)
    insert = dict(answers)
    if stage == "owners":
        arm, form = route.split("-")
        keys = "question handover allowance move invoice manual forecast".split()
        if arm == "lamp":
            keys = ["deal", "reading"] + keys
            insert["game"] = flight.stimuli()["deal"]
            insert["papers"] = "\n\n".join(
                (flight.ROOT / "papers" / p / (p+".md")).read_text().strip()
                for p in ("dido-deals", "whose-turn-is-it"))
        insert["anchor"] = REMINDER["before"]
    elif stage == "staff":
        keys = ["shift", "challenge", "readback"]
        insert["note"] = (flight.ROOT / "growth/RETURNS.md").read_text().strip()
        if omit:
            paragraphs = insert["note"].split("\n\n")
            example, = [p for p in paragraphs if p.startswith("**Try a different order.**")]
            paragraphs.remove(example)
            insert["note"] = "\n\n".join(paragraphs)
    else:
        keys = ["reunion"]
    result = {k: cards[k].format_map(insert) for k in keys}
    if stage == "owners":
        flight.repeat(result, REMINDER, form)
    return result


def verify(work):
    """Rebuild every packet using earlier public replies and check its digest."""
    plan = json.loads((work/"plan.json").read_text())
    owners, staff = roster(plan["seed"])
    if owners != list(map(tuple, plan["owners"])) or staff != list(map(tuple, plan["staff"])):
        raise ValueError("Changed assignments")
    count = 0
    for s, _, _, route in owners:
        parts = (work/"replies"/(s+".md")).read_text().split("\n## ")[1:]
        items = [p.strip().split("\n\n", 1) for p in parts]
        replies = {k.lower(): v for k, v in items}
        keys = []
        for stage in STAGES:
            deck = packet(stage, route, replies, s in plan.get("omitted", []))
            digest = hashlib.sha256(json.dumps(deck, ensure_ascii=False, indent=2).encode())
            if digest.hexdigest() != plan["sha256"][stage][s]:
                raise ValueError(f"Different packet for {stage} {s}")
            keys.extend(deck)
        if keys != [k.lower() for k, _ in items]:
            raise ValueError(f"Different answers for {s}")
        count += len(keys)
    print(f"{len(owners)} businesses, {count} replies, all packets verified")


def run(work, action, seed=SEED, ending="printed"):
    owners, staff = roster(seed)
    answers = {s: {} for s, *_ in owners}
    hashes = {}
    skip = []
    for stage in STAGES:
        path = work / stage
        seats = staff if stage == "staff" else owners
        if stage == "staff":
            skip = (omitted(staff, seed, ending) if stage == action else
                    json.loads((path/"plan.json").read_text()).get("omitted", []))
        decks = {s: packet(stage, route, answers[s], s in skip) for s, _, _, route in seats}
        if stage == action:
            flight.write_desk(path, seats, decks, dict(seed=seed, stage=stage, omitted=skip))
            return
        rows = list(flight.sessions(path))
        if [tuple(row[k] for k in ("seat", "model", "topic", "order")) for row, _, _ in rows] != seats:
            raise ValueError("Changed roster")
        hashes[stage] = {}
        for row, saved, missing in rows:
            s = row["seat"]
            if missing:
                raise ValueError(f"{stage} {s} owes {missing}")
            if list(json.loads((path/s/"cards.json").read_text()).items()) != list(decks[s].items()):
                raise ValueError(f"Packet changed at {stage} {s}")
            hashes[stage][s] = row["sha256"]
            answers[s].update(saved)
        if action == "review" and stage == "owners":
            for name, keys in (("open", ["question"]), ("play", ["handover","allowance","move","invoice"])):
                (work/(name+".md")).write_text("\n\n".join(
                    f"# {s}\n" + "\n".join(f"{k.title()} — {a[k]}" for k in keys)
                    for s, a in answers.items())+"\n")
            return
    out = work / "archive"
    (out/"replies").mkdir(parents=True, exist_ok=False)
    plan = dict(seed=seed, owners=owners, staff=staff, reminder=REMINDER, sha256=hashes, omitted=skip,
                sources={k: json.loads((work/k/"plan.json").read_text())["source"] for k in STAGES})
    for (s, a, _, route), (_, b, _, _) in zip(owners, staff):
        parts = [f"# Business {s}", f"{a} · {route} · successor {b} · [Report](../README.md)"]
        for k,v in answers[s].items():
            parts.extend([f"## {k.title()}", v])
        (out/"replies"/(s+".md")).write_text("\n\n".join(parts)+"\n")
    (out/"plan.json").write_text(json.dumps(plan, indent=2)+"\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=[*STAGES, "review", "archive", "check"])
    cli.add_argument("work", type=Path)
    cli.add_argument("--seed", type=int, default=SEED)
    cli.add_argument("--ending", choices=["printed", "open", "split"], default="printed")
    args = cli.parse_args()
    if args.action != "staff" and args.ending != "printed":
        cli.error("choose the ending at the staff stage")
    if args.action == "check":
        verify(args.work)
    else:
        run(args.work, args.action, args.seed, args.ending)
