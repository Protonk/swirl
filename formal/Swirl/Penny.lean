import Swirl.Slip

namespace Swirl.Penny

/-- A spare is consumed by the join; the other operation is one actual move. -/
def paid (joinFirst : Bool) (s : Slip) : Option Slip :=
  if joinFirst then move (join s (1,1))
  else (move s).map fun t => join t (1,1)

/-- The receiver is handed just one slip and pays two ordinary moves. -/
def listen (s : Slip) : Option (Nat × Nat) := do
  let t ← move s
  let _ ← move t
  return (s.1+s.2, t.1+t.2)

def receipt (joinFirst : Bool) (s : Slip) : Option (Nat × Nat) :=
  (paid joinFirst s).bind listen

/-- No flag reaches the listener. The two words recover the order. -/
theorem paid_gap (s : Slip) (hl : 0 < s.1) (hr : 0 < s.2)
    (hs : s.1+s.2 = 7) (joinFirst : Bool) :
    ∃ w₁ w₂ : Nat, receipt joinFirst s = some (w₁,w₂) ∧
      w₂-w₁ = (if joinFirst then 9 else 8) := by
  rcases s with ⟨a,b⟩
  have hcases : (a=1 ∧ b=6) ∨ (a=2 ∧ b=5) ∨ (a=3 ∧ b=4) ∨
    (a=4 ∧ b=3) ∨ (a=5 ∧ b=2) ∨ (a=6 ∧ b=1) := by
    simp at *
    omega
  rcases hcases with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ |
    ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> cases joinFirst <;>
    simp [receipt, paid, listen, move, join] <;> exact ⟨_, _, ⟨rfl, rfl⟩, rfl⟩

theorem gap_iff (s : Slip) (hl : 0 < s.1) (hr : 0 < s.2)
    (hs : s.1+s.2 = 7) (joinFirst : Bool) (w₁ w₂ : Nat)
    (h : receipt joinFirst s = some (w₁,w₂)) :
    (w₂-w₁ = 9 ↔ joinFirst = true) ∧ (w₂-w₁ = 8 ↔ joinFirst = false) := by
  obtain ⟨a,b,hr,hd⟩ := paid_gap s hl hr hs joinFirst
  rw [h] at hr
  simp at hr
  obtain ⟨rfl,rfl⟩ := hr
  cases joinFirst <;> simp_all

example : paid true (4,3) = some (5,9) := by decide
example : receipt true (4,3) = some (14,23) := by decide
example : paid false (4,3) = some (5,8) := by decide
example : receipt false (4,3) = some (13,21) := by decide
example : paid false (5,2) = some (6,8) := by decide
example : receipt false (5,2) = some (14,22) := by decide

/-- Two legal preparations give the same first word and opposite orders,
    defeating any decoder of that word alone. -/
theorem no_first_word_decoder :
    ¬ ∃ decode : Nat → Bool, ∀ s : Slip, Positive s → s.1+s.2 = 7 →
      ∀ order : Bool, ∀ a b : Nat, receipt order s = some (a,b) → decode a = order := by
  rintro ⟨decode, h⟩
  have ht := h (4,3) (by simp [Positive]) (by decide) true 14 23 (by decide)
  have hf := h (5,2) (by simp [Positive]) (by decide) false 14 22 (by decide)
  rw [ht] at hf
  contradiction

/-- The least positive spare has total two, uniquely (1,1). -/
theorem spare_minimal (s : Slip) (hl : 0 < s.1) (hr : 0 < s.2) :
    2 ≤ s.1+s.2 ∧ (s.1+s.2 = 2 ↔ s = (1,1)) := by
  rcases s with ⟨a,b⟩
  simp at *
  omega

-- Removing the promise on the opening total makes even the entire
-- delivery agree under opposite histories.
example : paid true (5,2) = some (6,9) := by decide
example : paid false (5,3) = paid true (5,2) := by decide

end Swirl.Penny
