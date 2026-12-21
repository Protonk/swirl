import Bell
open Swirl.Bell Underhand.Circuit

-- Pick a switch of the first piece (0, 1 or 2) and count quiet ticks.
def door : Door := 0
def ticks := 8

-- The investigator keeps the settings out of the public report.
def starts : List Ends :=
  let bits := [true, false]
  bits.flatMap fun a => bits.flatMap fun b => bits.map fun c => (a,b,c)

def surviving (i : Door) (n : Nat) :=
  starts.filter fun p => n ≤ inv (state i p).2

-- Which answers are still possible? An empty list rejects the record.
#eval ((surviving door ticks).map agree).eraseDups

-- Lift the cover.
#eval (surviving door ticks).map fun p => (p, inv (state door p).2)
