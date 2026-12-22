import Swirl.Penny
import Swirl.Contact
import Swirl.Carry

/- Alice has two *occurrences* in the same order. She moves one, hears its
   word, sends it away and joins the delivery to the one she kept. The
   return apparatus supplies a permutation of two places. It has no power
   to create, move or replace an entry. Her two further words use the same
   covered listener as the spare. -/
namespace Swirl.TwoWords

def deliver (home away : Slip) (crossed : Bool) : Option Slip := do
  let t ← move away
  return join home (Carry.turn crossed t)

def record (home away : Slip) (crossed : Bool) : Option (Nat × Nat × Nat) := do
  let s ← deliver home away crossed
  let pair ← Penny.listen s
  return (away.1 + away.2, pair)

def evenGaps (x y z : Nat) : Bool := decide (x + z = y + y)

/-- An independent reversal at departure and an opposite return cancel
    before the join. Even the ordered delivery agrees. -/
theorem counterfeit (home away : Slip) (crossed : Bool) :
    deliver home (Carry.mirror away) (!crossed) = deliver home away crossed ∧
    record home (Carry.mirror away) (!crossed) = record home away crossed := by
  have h : deliver home (Carry.mirror away) (!crossed) = deliver home away crossed := by
    unfold deliver
    rw [Carry.mirror_move]
    cases move away <;> cases crossed <;> rfl
  refine ⟨h, ?_⟩
  unfold record
  rw [h]
  simp [Carry.mirror, Nat.add_comm]

theorem words (u v : Nat) (hu : 0 < u) (hv : 0 < v) :
    Penny.listen (u,v) =
      if u = v then none else some (u + v, u + v + max u v) := by
  by_cases h : u < v
  · have t : ¬ u + v < v := by omega
    have q : v < u + v := by omega
    simp [Penny.listen, move, h, t, q, Nat.ne_of_lt h, Nat.max_eq_right (Nat.le_of_lt h)]
  · by_cases k : v < u
    · have t : u < u + v := by omega
      simp [Penny.listen, move, h, k, t, Ne.symm (Nat.ne_of_lt k),
        Nat.max_eq_left (Nat.le_of_lt k), Nat.add_comm]
    · have e : u = v := by omega
      simp [Penny.listen, move, e]

/-- All joins are silent. The delivery admits no listener move exactly
    when the larger entry doubles the smaller one and the places
    come back unchanged. -/
theorem complete (s : Slip) (h : Live s) (crossed : Bool) :
    record s s crossed = none ↔
    crossed = false ∧ (s.1 = s.2 + s.2 ∨ s.2 = s.1 + s.1) := by
  rcases s with ⟨a, b⟩
  simp only [Live] at h
  have hab : a < b ∨ b < a := by omega
  rcases hab with hab | hba
  · cases crossed <;> simp (disch := omega) [record, deliver, move, join, Carry.turn, Carry.mirror, hab,
      words] <;> omega
  · have hab : ¬ a < b := by omega
    cases crossed <;> simp (disch := omega) [record, deliver, move, join, Carry.turn, Carry.mirror, hab, hba,
      words] <;> omega

/-- The opening sizes and the names of the columns are unnecessary.
    This conclusion applies only after three successful moves. -/
theorem hear (s : Slip) (h : Live s) (crossed : Bool) (x y z : Nat)
    (hr : record s s crossed = some (x, y, z)) :
    x < y ∧ y < z ∧ evenGaps x y z = crossed := by
  rcases s with ⟨a, b⟩
  simp only [Live] at h
  have hab : a < b ∨ b < a := by omega
  rcases hab with hab | hba
  · cases crossed <;> simp (disch := omega) [record, deliver, move, join, Carry.turn, Carry.mirror, hab,
      words] at hr <;>
      split at hr <;> simp [evenGaps] at * <;> omega
  · have hab : ¬ a < b := by omega
    cases crossed <;> simp (disch := omega) [record, deliver, move, join, Carry.turn, Carry.mirror, hab, hba,
      words] at hr <;>
      split at hr <;> simp [evenGaps] at * <;> omega

/-- What the earlier contact test used in addition to the spacing. -/
theorem contact (x y z tick index : Nat) (hxy : x < y) (hyz : y < z) :
    Contact.admits y tick x z index = true ↔
    evenGaps x y z = true ∧ index % 6 = tick % 6 := by
  simp [Contact.admits, evenGaps, hxy, hyz]
  omega

example : record (3,5) (3,5) false = some (8,21,32) := by decide
example : record (3,5) (3,5) true = some (8,21,34) := by decide
example : record (3,5) (5,3) false = record (3,5) (3,5) true := by decide
example : deliver (4,5) (4,5) true = deliver (1,7) (1,7) false := by decide
example : record (1,2) (1,2) false = none := by decide

end Swirl.TwoWords
