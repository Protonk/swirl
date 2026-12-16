import Toromi.Records
import Tape

/- The tape is supplied by the post. Make every cut, including those
   across the join, before asking which forecasts the record permits. -/
namespace Swirl.Focus
open Toromi.Records
set_option maxHeartbeats 6000000

def legal := List.range tape.length
def atCut (i : Nat) := (tape ++ tape).drop i
def bare (i : Nat) := ((atCut i).take 9).map Prod.fst
def read (i : Nat) := (bare i, ((atCut i)[8]?.getD (0, false)).2)
def ask (i : Nat) (_ : Unit) := ((atCut i)[9]?.getD (0, false)).1
def nines := List.replicate 9 78

theorem collision :
    lookup legal bare ask nines () = .ambiguous ∧
    lookup legal read ask (nines, true) () = .value 74 ∧
    lookup legal read ask (nines, false) () = .value 66 := by decide +kernel

theorem every_cut :
    tape.length = 36 ∧
    (legal.all fun i => decide (lookup legal read ask (read i) () = .value (ask i ()))) = true :=
  by decide +kernel

#print axioms collision
#print axioms every_cut
end Swirl.Focus
