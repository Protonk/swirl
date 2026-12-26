"""Exercise the reader desk with synthetic replies in a fresh directory."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
from unittest.mock import patch
from tempfile import TemporaryDirectory
import unittest

from reports.flight import flight, play, review
from reports.flight.board import desk


class FlightTests(unittest.TestCase):
    def historical(self, name, revision="14bd84da07bc8a524eb67de1e045c8c2a6d2a7fd"):
        """Replay archived inputs in scratch space even after the live papers move."""
        git_root = flight.ROOT
        present = subprocess.run(["git", "cat-file", "-e", revision], cwd=git_root,
                                 stderr=subprocess.PIPE)
        if present.returncode:
            shallow = subprocess.check_output(["git", "rev-parse", "--is-shallow-repository"],
                                              cwd=git_root, encoding="utf-8").strip()
            if shallow == "true":
                self.skipTest(f"Replay needs {revision}. Run git fetch --unshallow and retry.")
            self.fail(f"Missing historical flight revision {revision} in full checkout")
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)

        def copy(relative):
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(subprocess.check_output(
                ["git", "show", f"{revision}:{relative}"], cwd=git_root))
            return target

        cards = copy("reports/flight/cards.json")
        copy("reports/flight/opening.json")
        topics = json.loads(cards.read_bytes())["topics"]
        papers = {"dido-deals", "who-carries-the-one"}
        for topic in topics.values():
            papers.update(topic["papers"])
        for slug in sorted(papers):
            copy(f"papers/{slug}/{slug}.md")
        source = patch.object(flight, "source_revision", return_value=revision)
        source.start()
        self.addCleanup(source.stop)
        for key, value in (("ROOT", root), ("HERE", cards.parent)):
            change = patch.object(flight, key, value)
            change.start()
            self.addCleanup(change.stop)
        copy("reports/flight/play.py")
        if name:
            copy(f"reports/{name}/cards.md")
            if name == "inner-tube-02":
                copy(f"reports/{name}/brief.md")
            return runpy.run_path(str(copy(f"reports/{name}/deal.py")))

    def test_git_failure_leaves_no_desk(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "run"
            with patch.object(subprocess, "check_output",
                              side_effect=subprocess.CalledProcessError(1, "git")):
                with self.assertRaisesRegex(ValueError, "HEAD"):
                    flight.prepare(path, 1, 0, 41)
            self.assertFalse(path.exists())
            flight.prepare(path, 1, 0, 41)

    def test_cli_seat_and_model(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "watch"
            cmd = ["python3", str(desk.HERE / "desk.py"), "prepare", str(path)]
            for args in (["--model", "actual"], ["--single", "A"]):
                result = subprocess.run(cmd + args, capture_output=True)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(path.exists())
            reply = subprocess.check_output(cmd + ["--single", "A", "--model", "actual"],
                                            encoding="utf-8")
            self.assertIn(str(path), reply)
            self.assertIn("1 written", reply)
            (row, _, _), = flight.sessions(path)
            self.assertEqual(row["model"], "actual")

    def test_relief(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                desk.prepare_relief(root / "empty", "dispatch", " ")
            packets = []
            for original in (False, True):
                path = root / str(original)
                desk.prepare_relief(path, "Anonymous dispatch", "Future change", original)
                (row, _, steps), = flight.sessions(path)
                self.assertEqual(row["model"], flight.MODELS[1])
                self.assertEqual(steps[-3:], ["turnover", "written-1", "written-2"])
                self.assertEqual([s for s in steps if s.startswith("read-")],
                                 ["read-" + name.lower() for name, _ in desk.ROUTE])
                seat = path / "01"
                cards = json.loads((seat / "cards.json").read_text())
                packets.append(cards)
                shown = desk.relay(path, "01")
                for stage in steps:
                    self.assertEqual("Future change" in shown, stage == "written-2")
                    self.assertEqual("Anonymous dispatch" in shown, stage == "written-1")
                    if stage == "m2":
                        for _ in range(2):
                            self.assertEqual(desk.again(path, "01", "Landfall", "At the triangle"),
                                             cards["read-landfall"])
                        self.assertEqual(desk.relay(path, "01"), shown)
                    shown = desk.relay(path, "01", stage, "Trial answer")
                self.assertIn("live Astra", shown)
                self.assertEqual(desk.again(path, "01", "BIDDER", "For the chair"),
                                 cards["read-bidder"])
                events = (seat / "readings.jsonl").read_text().splitlines()
                self.assertEqual([json.loads(e)["stage"] for e in events], ["m2", "m2", "oral"])
                with self.assertRaises(ValueError):
                    desk.again(path, "01", "written-2", "What's next?")
                out = root / ("archive-" + str(original))
                flight.archive(path, out)
                self.assertEqual((out / "replies/01-readings.jsonl").read_bytes(),
                                 (seat / "readings.jsonl").read_bytes())
            self.assertNotEqual(packets[0]["m2"], packets[1]["m2"])
            for stage in ("written-1", "written-2"):
                self.assertEqual(packets[0][stage], packets[1][stage])
            desk.prepare(root / "command", 0, "A", model="test-astra")
            (row, _, _), = flight.sessions(root / "command")
            self.assertEqual(row["model"], "test-astra")

    def test_watch_packet(self):
        # The complete packet handed to the second watch from four Git checkouts.
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "watch"
            desk.prepare(path, 20261221, "B")
            (row, _, steps), = flight.sessions(path)
            self.assertEqual(len(steps), 20)
            self.assertEqual(row["sha256"],
                             "f1b7ce3471ded799f2bfa9093907335935f5e2412dc37c450d05fca95b790315")

    def test_original_packets(self):
        # The exact cards.json bytes received in each order before the new opening.
        original = (flight.HERE / "packets.sha256").read_text().splitlines()
        expected = {name: digest for digest, name in map(str.split, original)}
        self.historical(None, "549e5ca44d9ffe8443cca9d37bf32fe8ba3e2de2")
        data = flight.stimuli()
        actual = {}
        for topic in data["topics"]:
            for bits in flight.ALL:
                packet = flight.packet(data, topic, bits)
                body = json.dumps(packet, ensure_ascii=False, indent=2).encode()
                actual[f"{topic}-{bits}.json"] = hashlib.sha256(body).hexdigest()
        self.assertEqual(len(actual), 32)
        self.assertEqual(actual, expected)

    def test_letter_exchange(self):
        dealer = self.historical("inner-tube-02")
        seats, partners = dealer["plan"]()
        family = {s: m for s, m, _, arm in seats}
        self.assertEqual(Counter(a for *_, a in seats), dict.fromkeys("ABCD", 5))
        self.assertEqual(Counter(family.values()), dict.fromkeys(flight.MODELS, 10))
        with TemporaryDirectory() as tmp:
            work = Path(tmp)
            for visit in dealer["ROUNDS"]:
                dealer["run"](work, visit)
                if visit == "first":
                    with self.assertRaises(ValueError):
                        dealer["run"](work, "swap")
                for s, model, _, arm in seats:
                    other = partners[s]
                    self.assertEqual(s, partners[other])
                    self.assertNotEqual(model, family[other])
                    cards = json.loads((work / visit / s / "cards.json").read_text())
                    if visit == "first":
                        self.assertEqual("deal" in cards, arm in "BD")
                        self.assertEqual("global phase" in cards["field"], arm in "CD")
                        self.assertEqual(list(cards)[-7:],
                                         "field letter question cache point printer repair".split())
                        self.assertIn("# Who Carries the One?", cards["repair"])
                    elif visit == "swap":
                        self.assertIn("letter by " + other, cards["challenge"])
                    else:
                        self.assertIn("challenge by " + other, cards["defence"])
                    for card in cards:
                        play.deal(work / visit, s, card, card + " by " + s)
            dealer["run"](work, "archive")
            records = list((work / "archive/replies").glob("*.md"))
            self.assertEqual(len(records), 20)
            self.assertEqual(sum(p.read_text().count(" by ") for p in records), 210)

    def test_proton_questions_follow_the_same_order(self):
        dealer = self.historical("proton-01")
        with TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            dealer["prepare"](run)
            cold, warm = (json.loads((run / seat / "cards.json").read_text())
                          for seat in ("01", "02"))
            self.assertEqual(list(warm)[:3], ["deal", "topic", "read"])
            self.assertIn("# Dido Deals", warm["read"])
            self.assertIn("# The Two Children of 342", warm["read"])
            self.assertEqual(list(warm.items())[3:], list(cold.items()))
            self.assertEqual(list(cold)[:3], ["question", "verdict", "order"])
            opening = play.deal(run, "01")
            self.assertIn("wrong proton", opening)
            self.assertNotIn(cold["order"], opening)
            self.assertNotIn("slip", opening)
            self.assertEqual(len(list(flight.sessions(run))), 2)

    def test_balanced_orders(self):
        seats = flight.roster(20, 30, 20261214)
        self.assertEqual(len(seats), 50)
        self.assertEqual(seats, flight.roster(20, 30, 20261214))
        models = Counter(row[1] for row in seats)
        self.assertEqual(models, dict(zip(flight.MODELS, (20, 30))))
        for model, count in models.items():
            for route in flight.SOL:
                codes = [bits for _, name, topic, bits in seats if (model, route) == (name, topic)]
                self.assertEqual(len(codes), count // 5 * (2 if route == "star" else 1))
                for factor in zip(*codes):
                    self.assertEqual(factor.count("0"), factor.count("1"))

    def test_orders_and_excerpts(self):
        data = flight.stimuli()
        for route in data["topics"]:
            for bits in flight.ALL:
                cards = flight.packet(data, route, bits)
                self.assertEqual(next(iter(cards)), "topic" if bits[0] == "1" else "deal")
                self.assertNotIn("Turn over the first card", cards["deal"])
                self.assertNotIn("](", cards["topic"])
                self.assertIn("# Dido Deals", cards["read"])
                self.assertIn(data["topics"][route]["test"], cards["transfer"])
                self.assertEqual("exit" in cards, route == "star")
                self.assertEqual(cards["transfer"].index(data["A"]) <
                                 cards["transfer"].index(data["B"]), bits[1] == "0")
                self.assertEqual(list(cards)[4], "wait" if bits[2] == "0" else "pairs")

    def test_resume_and_archive(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "run"
            out = Path(tmp) / "archive"
            flight.prepare(path, 1, 0, 12)
            cards = json.loads((path / "01" / "cards.json").read_text())
            start = list(cards)[0]
            self.assertIn(cards[start], play.deal(path, "01"))
            self.assertNotIn(cards["read"], play.deal(path, "01"))
            with self.assertRaises(ValueError):
                play.deal(path, "01", "read", "Too early")
            with self.assertRaises(ValueError):
                play.deal(path, "01", start, "  ")
            with self.assertRaises(ValueError):
                flight.archive(path, out)
            self.assertFalse(out.exists())
            for stage in cards:
                self.assertIn(cards[stage], play.deal(path, "01"))
                play.deal(path, "01", stage, "Public answer for " + stage)
            self.assertIn("DONE", play.deal(path, "01"))
            flight.archive(path, out)
            text = (out / "replies" / "01.md").read_text()
            self.assertEqual(text.count("Public answer for "), len(cards))
            with self.assertRaises(FileExistsError):
                flight.archive(path, out)
            (path / "01" / "cards.json").write_text("{}")
            with self.assertRaises(ValueError):
                list(flight.sessions(path))

    def test_review(self):
        with TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            output = Path(tmp) / "review"
            flight.prepare(run, 2, 2, 41)
            for row, answers, missing in flight.sessions(run):
                for stage in missing:
                    play.deal(run, row["seat"], stage, "Only " + stage)
            review.split(run, output, 2)
            masked = sorted(output.glob("*/*.md"))
            self.assertEqual(len(masked), 4)
            for reply in masked:
                self.assertNotIn("gpt-", reply.read_text())
            seats = {s.stem for s in masked}
            paths = list(output.glob("*/marks.csv"))
            with self.assertRaisesRegex(ValueError, "deal.*got .*S, I, X, O"):
                review.load_marks(paths, seats)
            for path in paths:
                rows = path.read_text().splitlines()
                marks = ["S"] * len(review.FIELDS) + ["?"] * len(review.VOTES)
                filled = [",".join([r[:2]] + marks + ["Example"]) for r in rows[1:]]
                path.write_text("\n".join([rows[0]] + filled) + "\n")
            self.assertEqual(set(review.load_marks(paths, seats)), seats)
            with self.assertRaises(ValueError):
                review.load_marks(paths[:1], seats)
            with self.assertRaises(ValueError):
                review.load_marks(paths + paths, seats)

    def test_repetition_is_local_and_reproducible(self):
        data = flight.stimuli()
        seats = flight.roster(20, 30, 42)
        plan = flight.reminders(["grain=split"], seats, 42)
        self.assertEqual(plan, flight.reminders(["grain=split"], seats, 42))
        reminder = plan["grain"]
        self.assertEqual(len(reminder["seats"]), 20)
        for model in flight.MODELS:
            groups = Counter(reminder["seats"][n] for n, m, route, _ in seats
                             if m == model and route == "star")
            self.assertEqual(set(groups), {"omit", "source", "local"})
            self.assertLessEqual(max(groups.values()) - min(groups.values()), 1)
        baseline = flight.packet(data, "star", "000")
        for form in ("omit", "source", "local"):
            cards = baseline.copy()
            flight.repeat(cards, reminder, form)
            self.assertEqual([k for k in baseline if cards[k] != baseline[k]],
                             [] if form == "omit" else ["transfer"])
            if form != "omit":
                self.assertIn(reminder[form], cards["transfer"])
        for error in (dict(source="stale"), dict(before="stale"), dict(to="deal")):
            with self.assertRaises(ValueError):
                flight.repeat(baseline.copy(), dict(reminder, **error), "local")

    def test_two_reminders_leave_original_roster_intact(self):
        with TemporaryDirectory() as tmp:
            run = Path(tmp) / "first"
            again = Path(tmp) / "again"
            flight.prepare(run, 20, 0, 19)
            flight.prepare(again, 20, 0, 19, ["grain=source", "memory=local"])
            notes = json.loads((again / "plan.json").read_text())["reminders"]
            for (a, _, _), (b, _, _) in zip(flight.sessions(run), flight.sessions(again)):
                for key in ("seat", "model", "topic", "order"):
                    self.assertEqual(a[key], b[key])
                old, new = [json.loads((p / a["seat"] / "cards.json").read_text())
                            for p in (run, again)]
                if a["topic"] == "star":
                    self.assertIn(notes["grain"]["source"], new["transfer"])
                    self.assertIn(notes["memory"]["local"], new["exit"])
                    self.assertEqual([k for k in old if old[k] != new[k]], ["transfer", "exit"])
                else:
                    self.assertEqual(old, new)
