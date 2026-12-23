"""Compile, audit and independently recheck the comparisons in Connections.v."""

from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

SOURCE = Path(__file__).with_name("Connections.v")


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
        commands = ["Require Import Connections."]
        commands.extend(f"Print Assumptions {key}." for key in declarations)
        (Path(tmp) / "Audit.v").write_text("\n".join(commands) + "\n", encoding="utf-8")
        report = run("compile", "-q", "Audit.v")
        if report.count("Closed under the global context") != len(declarations):
            raise ValueError(f"Unexpected proof assumptions\n{report}")
        run("check", "-silent", "Connections")
    print(f"Rocq checked {len(sentences)} comparisons and audited {len(declarations)} declarations.")


if __name__ == "__main__":
    check()
