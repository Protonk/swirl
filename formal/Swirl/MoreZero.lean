import Swirl.InHand
import Swirl.Spend

namespace Swirl.MoreZero
open Receipt Spend ThreeHands

/- Prediction before testing: with two genuine lefts or one of each,
   the first two marks after the visitor are 00 in both cases. A
   one-slip choice needs the side of the first new call or an equivalent
   distinction. A second reachable spare removes this obligation. -/

/-- The Boolean indexes two preparations in the proof. It is not sent. -/
def pair (opposite : Bool) := join (InHand.stopped opposite) (InHand.stopped false)
def start (opposite : Bool) := join (pair opposite) (500,300)

def put (s : Slip) : Option Slip := (ordinary s).map Prod.snd

def result (o : Bool) := (put (start o)).bind put

def offer (right : Bool) : Slip := if right then (3,5) else (5,3)
def side (o : Bool) := decide ((start o).2 < (start o).1)

/-- A call exists only if an ordinary move took place. -/
def say (s : Slip) : Option Nat := (ordinary s).map fun _ => mass s

def send (o b : Bool) : Option Nat :=
  (result o).bind fun s => say (join s (offer b))

/-- A row contains calls, their parity, the returned slip, the chosen
    payment and the call it buys. It is an account for the proof. -/
def row (o : Bool) : Option (Nat × Nat × Bool × Bool × Slip × Slip × Nat) := do
  let s := start o
  let (a, t) ← ordinary s
  let (b, u) ← ordinary t
  let payment := offer (side o)
  let next ← say (join u payment)
  return (mass s, mass t, a, b, u, payment, next)

theorem joins (o b : Bool) :
    JoinAllowed (InHand.stopped o) (InHand.stopped false) ∧
    JoinAllowed (pair o) (500,300) ∧
    ∃ s, result o = some s ∧ held s ∧ held (offer b) ∧ JoinAllowed s (offer b) := by
  cases o <;> cases b <;>
    simp [JoinAllowed, Fits, GuestAt, held, Live, pair, result, start, put, ordinary,
      mark, move, InHand.stopped, join, offer]

theorem rows :
    row true = some (1800,2800,false,false,(2800,1800),(3,5),4608) ∧
    row false = some (1800,2710,false,false,(1800,2710),(5,3),4518) := by exact ⟨rfl,rfl⟩

/-- Project away the words, the side and the physical slips. -/
def readMarks (o : Bool) : Option (Bool × Bool) := do
  let (a, s) ← ordinary (start o)
  let (b, _) ← ordinary s
  return (a,b)

def succeeds (o b : Bool) : Prop := ∃ n, send o b = some n ∧ n % 2 = 0

theorem required (o b : Bool) :
    readMarks o = some (false,false) ∧ side o = o ∧
    send o b = (if b = o then some (if o then 4608 else 4518) else none) := by
  cases o <;> cases b <;> decide

theorem by_side (o b : Bool) : succeeds o b ↔ b = side o := by
  unfold succeeds
  rw [(required o b).2.2, (required o b).2.1]
  cases b <;> cases o <;> simp

theorem no_reader : ¬ ∃ f : Bool × Bool → Bool,
    ∀ o marks, readMarks o = some marks → succeeds o (f marks) := by
  rintro ⟨f, works⟩
  have a := (by_side true _).mp (works true (false,false) rfl)
  have b := (by_side false _).mp (works false (false,false) rfl)
  exact Bool.noConfusion (show true = false from a.symm.trans b)

/-- A local join is available only if the first result holds. -/
def withSpare (o : Bool) : Option (Nat × Option Slip) := do
  let s ← result o
  let t := join s (3,5)
  if min t.1 t.2 % 3 = 0 then
    return (← say (join t (5,3)), none)
  else
    return (← say t, some (5,3))

theorem extra_reach :
    withSpare true = some (4608, some (5,3)) ∧
    withSpare false = some (4526, none) ∧
    JoinAllowed (1803,2715) (5,3) ∧ ¬ JoinAllowed (2803,1805) (5,3) := by
  refine ⟨by decide, by decide, ?_⟩
  simp [JoinAllowed, held, Live, Fits]

theorem joined_too_soon (o : Bool) : join (3,5) (5,3) = (8,8) ∧
    ∀ s, result o = some s → ¬ JoinAllowed (8,8) s := by
  cases o <;>
    simp [result, put, start, ordinary, mark, move, pair, InHand.stopped, join,
      JoinAllowed, Fits, held, Live, GuestAt]

end Swirl.MoreZero
