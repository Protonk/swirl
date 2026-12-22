import Swirl
import Lean

open Lean

-- Audit the transitive dependencies of every declaration in the new
-- Swirl library. No admissions and no trust in an external decider.
run_meta do
  let mut count : Nat := 0
  for (name, info) in (← getEnv).constants do
    if (`Swirl).isPrefixOf name && (info.isTheorem || info.isDefinition) then
      count := count + 1
      for dep in (← collectAxioms name) do
        unless #[`propext, `Classical.choice, `Quot.sound].contains dep do
          throwError "{name} relies on {dep}"
  unless count > 0 do throwError "No Swirl declarations found"
  logInfo m!"Checked axiom dependencies of {count} Swirl declarations."
