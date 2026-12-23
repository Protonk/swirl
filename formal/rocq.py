"""Compile, audit and independently recheck the comparisons in Connections.v."""

from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

SOURCE = Path(__file__).with_name("Connections.v")

# Edges between proofs. In contrast to a reading route, their direction
# matters. Check the terms Rocq prints after compiling the file.
USES = {
    "in_hand": ("double_delivery",),
    "return_post": ("in_hand", "grouping"),
    "one_more_zero": ("return_post",),
    "fourth_speaker": ("return_post", "one_more_zero"),
    "supplied": ("return_post", "one_more_zero"),
    "work_left": ("grouping",),
    "another_table": ("grouping", "work_left"),
    "old_box": ("another_table", "work_left"),
}


def rows(text, inputs="q e"):
    """Read the proved two-row equality from its source or Rocq's type."""
    match = re.search(r"\brows " + inputs + r"\s*=\s*\[\[([0-9;\s]+)\];\s*\[([0-9;\s]+)\]\]", text)
    if not match:
        raise ValueError("Missing the two rows of one_more_zero")
    values = [[int(value) for value in row.split(";")] for row in match.groups()]
    if any(len(row) != 9 or set(row[2:4]) - {0, 1} for row in values):
        raise ValueError("Expected two calls, two marks, a slip, a payment and a call")
    return values


def dependencies(report):
    for name, needed in USES.items():
        # Closed conjunctions have no Arguments line. Stop before the
        # printed type so a dependency must occur in the proof itself.
        term = re.search(rf"^{name} =\s*(.*?)(?=^     : |^Arguments {name}\b|^\w+ =)",
                         report, re.M | re.S)
        for premise in needed:
            if not term or not re.search(rf"\b{premise}\b", term[1]):
                raise ValueError(f"Missing proof dependency from {name} to {premise}")


def notes(text):
    pairs = re.findall(r"^\(\*\* Note: (.+) \*\)\nTheorem (\w+)\b", text, re.M)
    names = re.findall(r"^Theorem (\w+)\b", text, re.M)
    if not pairs or [name for _, name in pairs] != names or len(set(names)) != len(names):
        raise ValueError("Give each Rocq theorem a unique name and a preceding Note.")
    return {name: sentence for sentence, name in pairs}


def check():
    text = SOURCE.read_text(encoding="utf-8")
    sentences = notes(text)
    declarations = re.findall(r"^(?:Definition|Fixpoint|Lemma|Theorem) (\w+)\b", text, re.M)
    if re.search(r"\b(Admitted|admit|Axiom|Parameter|Conjecture|Abort|\w+_no_check)\b", text):
        raise ValueError("Unfinished or unchecked proof in Connections.v")
    with TemporaryDirectory() as tmp:
        def run(*args):
            result = subprocess.run(["rocq", *args], cwd=tmp, text=True,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if result.returncode:
                raise ValueError(result.stdout or "rocq failed")
            return result.stdout

        (Path(tmp) / SOURCE.name).write_text(text, encoding="utf-8")
        run("compile", "-q", SOURCE.name)
        commands = ["From Stdlib Require Import List.", "Import ListNotations.",
                    "Require Import Connections.", "Set Printing Width 400.",
                    "Check (proj1 (one_more_zero false false))."]
        commands.extend(f"Print {key}." for key in USES)
        commands.extend(f"Print Assumptions {key}." for key in declarations)
        (Path(tmp) / "Audit.v").write_text("\n".join(commands) + "\n", encoding="utf-8")
        report = run("compile", "-q", "Audit.v")
        if report.count("Closed under the global context") != len(declarations):
            raise ValueError(f"Unexpected proof assumptions\n{report}")
        dependencies(report)
        result = rows(report, "false false")
        if result != rows(text):
            raise ValueError("The checked type of one_more_zero differs from the source table")
        run("check", "-silent", "Connections")
    print(f"Rocq checked {len(sentences)} comparisons and audited {len(declarations)} declarations.")
    return result


if __name__ == "__main__":
    check()
