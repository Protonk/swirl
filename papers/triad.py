"""Keep the three papers, section comparisons and proof locations together."""

from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))
from formal import rocq
from papers import printed

WEB = "https://github.com/Protonk/swirl/blob/main/"
BOOKS = {
    "Conditions": "the-conditions-of-a-calculation",
    "Third Zero": "the-third-zero",
    "Fifty-Five": "can-we-spend-fifty-five-twice",
}
GUIDE = "formal/Connections.md"
MARKER = "<!-- comparisons -->"

# Headings and section numbers come from the manuscripts. Each cross-reference
# names a particular argument, so reordering a section preserves the route.
ROUTES = {
    "first_choice": ("both_hands", "hidden_use", "Discovery.no_constant Discovery.productive"),
    "same_job": ("exact_echo", "double_delivery", "Discovery.two_answers Discovery.both_yes"),
    "solo": ("spare", "double_delivery", "Listening.all_lengths Discovery.all_three_installations Discovery.binary_cross Discovery.reading_lost"),
    "written_side": ("exact_echo", "hidden_use", "Discovery.actual_calls Discovery.reading_word_injective"),
    "grouping": ("spare", "hidden_use", "Discovery.same_stock Discovery.delayed_reserve"),
    "both_hands": ("same_job", "opening_credit", "Receipt.three_zeros Receipt.complete_reader"),
    "fourth_call": ("written_side", "hidden_use", "Third.timing_cuts Third.right_waits"),
    "spare": ("grouping", "fit", "Listening.out_of_order Receipt.reordered_J Third.first_legal Third.free_routes"),
    "exact_echo": ("same_job", "double_delivery", "Third.exact_collision Third.larger_increases"),
    "opening_credit": ("first_choice", "both_hands", "Listening.charged_reports Spend.budget Spend.join_cost Spend.walk_cost"),
    "hidden_use": ("grouping", "fourth_call", "Spend.use_path Spend.bypass_path Spend.no_use_decoder"),
    "double_delivery": ("written_side", "exact_echo", "Spend.legal_once Spend.six_counts"),
    "fit": ("first_choice", "spare", "Spend.fits_iff Spend.use_path"),
    "in_hand": ("one_more_zero", "double_delivery", "InHand.in_hand InHand.stopped_join InHand.same_calls"),
    "return_post": ("in_hand", "one_more_zero", "Before.two_ways ReturnPost.precursor_join ReturnPost.closed_join ReturnPost.table_iff"),
    "supplied": ("in_hand", "one_more_zero", "Before.two_earlier Before.two_originals ReturnPost.word_budget Before.imported"),
    "work_left": ("old_box", "another_table", "Delivery.bare_first_36 Delivery.printed_rows Delivery.bare Relay.meeting Relay.together Relay.apart Relay.next_parity"),
    "old_box": ("work_left", "another_table", "Inherited.indistinguishable Inherited.no_positive_reader Inherited.contact_returns Inherited.no_equal_table Alone.early Alone.in_hand Alone.no_late_46 Alone.other_supply"),
    "another_table": ("work_left", "old_box", "Delivery.no_table_reader Delivery.assembled Delivery.arms_make_table Delivery.table_route Delivery.bypass Delivery.missing_y Delivery.missing_y_final Delivery.next_distinguishes Relay.seed Relay.again Relay.arms Relay.any_length"),
    "fourth_speaker": ("in_hand", "return_post", "Complement.need_meeting Reach.fifth Reach.seven Reach.odd_until_meeting Complement.printed_rows Complement.reversed Complement.standing Complement.contact_legal Complement.legal Complement.opportunity Complement.visitor_opportunity Complement.fourth Complement.four_marks Complement.no_speaker_reader Complement.other_reach"),
    "one_more_zero": ("in_hand", "return_post", "MoreZero.no_reader MoreZero.joins MoreZero.rows MoreZero.by_side MoreZero.extra_reach MoreZero.joined_too_soon"),
}


def section_map(books):
    places = {}
    for label, body in books.items():
        source = BOOKS[label]
        sections = re.split(r"^## (.+)$", body, flags=re.M)
        if re.search(r"^#{3,} ", body, re.M):
            raise ValueError(f"Keep each argument under a second-level heading in {source}")
        for i, (title, section) in enumerate(zip(sections[1::2], sections[2::2]), 1):
            ids = re.findall(r"\[\^(\w+)\]", section)
            if len(ids) != 1 or ids[0] in places:
                raise ValueError(f"Need one distinct comparison in {source} / {title}")
            anchor = title.lower().replace(" ", "-").replace(",", "").replace("'", "")
            if not re.fullmatch("[a-z0-9-]+", anchor):
                raise ValueError(f"Check the GitHub anchor for {title}")
            places[ids[0]] = (f"{label} §{i}", title, f"papers/{source}/{source}.md#{anchor}")
    if set(places) != set(ROUTES) or len({p[2] for p in places.values()}) != len(places):
        raise ValueError("Check the section names and comparison markers across all three papers")
    for name, (a, b, _) in ROUTES.items():
        if len({places[key][2].split("#")[0] for key in (name, a, b)}) != len(BOOKS):
            raise ValueError(f"{name} must reach both other papers")
    return places


def locate(source, pattern):
    hits = [i for i, line in enumerate((ROOT / source).read_text(encoding="utf-8").splitlines(), 1)
            if re.match(pattern, line)]
    if len(hits) != 1:
        raise ValueError(f"Expected one {pattern} in {source}")
    return f"{source}#L{hits[0]}"


def lean_link(name):
    module, key = name.split(".")
    return locate(f"formal/Swirl/{module}.lean", rf"theorem {key}\b")


def synchronize(write=False):
    paths = {k: ROOT / "papers" / s / (s + ".md") for k, s in BOOKS.items()}
    originals = {k: p.read_text(encoding="utf-8") for k, p in paths.items()}
    books = {k: s.partition(MARKER)[0].rstrip() for k, s in originals.items()}
    places = section_map(books)
    text = rocq.SOURCE.read_text(encoding="utf-8")
    sentences = rocq.notes(text)
    if set(sentences) != set(places):
        raise ValueError("Rocq and the papers disagree about which comparisons exist")
    # A refresh takes its numbers from the compiled proposition. The offline
    # check compares the same rows against the written proposition.
    values = rocq.check() if write else rocq.rows(text)
    books["Third Zero"] = printed.comparison_table(books["Third Zero"], values)

    def link(k):
        label, _, path = places[k]
        return f"[{label}]({WEB}{path})"

    notes = {k: [] for k in paths}
    guide = ["# Three ways to read a calculation", "",
             "You heard 195. In [Conditions §4](../" + places["written_side"][2] +
             ") a mark on the right can identify Alice. In [Fifty-Five §2](../" +
             places["hidden_use"][2] + ") the same mark leaves a meeting undecided. "
             "In [Third Zero §4](../" + places["exact_echo"][2] +
             ") even an exact number can return without a second addition.", "",
             "Each row starts in the main argument. The Lean links lead to results used there. "
             "The last column gives an independent Rocq comparison and two places to try it. "
             "The links in the papers take the same routes.", ""]
    for key, slug in BOOKS.items():
        guide.extend(["## " + books[key].splitlines()[0][2:], "",
                      "| Section | Main argument in Lean | Comparison in Rocq |", "|---|---|---|"])
        for name, (label, title, path) in places.items():
            if not path.startswith(f"papers/{slug}/"):
                continue
            a, b, names = ROUTES[name]
            proofs = [(n, lean_link(n)) for n in names.split()]
            lean = " · ".join(f"[{n.split('.')[1]}](../{url})" for n, url in proofs)
            proof = locate("formal/Connections.v", rf"Theorem {name}\b")
            sentence = sentences[name]
            across = f"{link(a)} · {link(b)}"
            guide.append(f"| [{title}](../{path}) | {lean} | {sentence} [Rocq](../{proof}) · {across} |")
            notes[key].append(f"[^{name}]: {sentence} {across} · [Rocq]({WEB}{proof}) · [Lean]({WEB}{proofs[0][1]})")
        guide.append("")
    proof = locate("formal/Connections.v", r"Theorem one_more_zero\b")
    guide.extend(["## How the footnotes make a table", "",
                  "The two rows in " + link("one_more_zero") + " come from the proved equality in "
                  f"[one_more_zero](../{proof}). Follow the proof backwards. Each row below names a comparison and the earlier results it uses.", ""])
    for key, inputs in reversed(list(rocq.USES.items())):
        guide.append("* " + link(key) + " uses " + " and ".join(link(k) for k in inputs) + ".")
    guide.extend(["", "Lean reads the two printed rows back as claims about the moves Alice can make. "
                  "It checks the available joins, both failed choices, the need for a distinction and the effect of putting a second spare within reach.", "",
                  "## What was checked", "",
                  "Lean checks the named results and calculations taken from the printed tables and displays. "
                  "Rocq checks the comparisons on the specified inputs. A comparison about two lists of numbers "
                  "does not grant a listener access to those lists. Read the corresponding Lean histories for the operations "
                  "and the paper for the terms on which evidence reaches a person.", "",
                  "The proof languages are independent. The match from a sentence to its formal claim needs a human reading. "
                  "See the [printing instructions](../papers/README.md#checking-the-three-papers).", ""])
    expected = {ROOT / GUIDE: "\n".join(guide)}
    for key, p in paths.items():
        expected[p] = books[key] + "\n\n" + MARKER + "\n\n" + "\n\n".join(notes[key]) + "\n"
    goals = printed.goals(books)
    if write:
        # Check the proposed texts, including the new Rocq rows, before
        # changing the first manuscript or the guide.
        printed.check(ROOT, goals)
    for path, text in expected.items():
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            if not write:
                raise ValueError(f"Refresh {path.name} with python3 papers/triad.py --write")
            path.write_text(text, encoding="utf-8")
            print(path)
    return goals


def check_proofs(goals):
    printed.check(ROOT, goals)
    rocq.check()


def pdf_links(source, data):
    expected = source.read_text(encoding="utf-8").split(MARKER)[1]
    urls = set(re.findall(r"\]\((https://[^)]+)\)", expected))
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "book.pdf"
        path.write_bytes(data)
        info = subprocess.run(["pdfinfo", "-url", str(path)], text=True, capture_output=True)
    missing = urls - set(info.stdout.split())
    if info.returncode or missing:
        raise ValueError(f"Check printed footnote links in {source.name}: {sorted(missing)}")


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the notes and proof guide")
    args = parser.parse_args(argv)
    try:
        goals = synchronize(args.write)
        if not args.write:
            check_proofs(goals)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"{parser.prog}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
