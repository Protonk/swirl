import Swirl.Receipt

namespace Swirl.InHand
open Receipt ThreeHands

/- Prediction before checking: the two opposite 195 deliveries both
   speak 305 and stop. Their actual sides survive that work. Two
   like deliveries also stop after joining, so silence alone cannot
   test whether two authentic opposite operands were present. -/

def delivery (right : Bool) : Slip :=
  if right then (110,195) else (195,110)

def stopped (right : Bool) : Slip :=
  if right then (305,195) else (195,305)

def word (s : Slip) : Nat := s.1+s.2

theorem in_hand (right : Bool) :
    word (delivery right) = 305 ∧
    ordinary (delivery right) = some (true, stopped right) ∧
    held (stopped right) ∧ ordinary (stopped right) = none ∧
    ((stopped right).1 > (stopped right).2 ↔ right = true) := by
  cases right <;> simp [word, delivery, stopped, ordinary, mark, move, held, Live]

theorem stopped_join (a b : Bool) :
    ((join (stopped a) (stopped b)).1 = (join (stopped a) (stopped b)).2 ↔ a ≠ b) ∧
    (held (join (stopped a) (stopped b)) ↔ a = b) ∧
    ordinary (join (stopped a) (stopped b)) = none := by
  cases a <;> cases b <;>
    simp [stopped, held, Live, join, ordinary, move]

/-- The two word-only histories agree on both calls while the resulting
    ordered pairs differ. Descriptions of the calls do not supply a
    second occurrence of the actual operand. -/
theorem same_calls :
    word (delivery true) = word (delivery false) ∧
    stopped true ≠ stopped false ∧
    ordinary (join (stopped true) (stopped true)) = none ∧
    ordinary (join (stopped true) (stopped false)) = none := by decide

end Swirl.InHand
