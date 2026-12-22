import Swirl.Slip

namespace Swirl.Hoop

/- Prediction: positive unequal entries stay unequal after adding equal
   stock and moving. The new maximum is the spoken sum, and the other
   entry is the old maximum plus the material just added. -/

def quiet (s : Slip) (k : Nat) : Slip := Swirl.join s (k,k)

def word (s : Slip) (k : Nat) : Nat :=
  (quiet s k).1 + (quiet s k).2

theorem local_step {s t : Slip} {k : Nat}
    (hp : Positive s) (hm : move (quiet s k) = some t) :
    Positive t ∧ max t.1 t.2 = word s k ∧
      t.1 + t.2 = word s k + max s.1 s.2 + k := by
  rcases s with ⟨a,b⟩
  by_cases h : a < b
  · have h' : a+k < b+k := by omega
    simp [quiet, Swirl.join, move, h'] at hm
    subst t
    simp [Positive, quiet, Swirl.join, word, Nat.max_eq_right (Nat.le_of_lt h)] at hp ⊢
    omega
  · by_cases g : b < a
    · have h' : ¬ a+k < b+k := by omega
      have g' : b+k < a+k := by omega
      simp [quiet, Swirl.join, move, h', g'] at hm
      subst t
      simp [Positive, quiet, Swirl.join, word, Nat.max_eq_left (Nat.le_of_lt g)] at hp ⊢
      omega
    · have eq : a = b := by omega
      simp [quiet, Swirl.join, move, eq] at hm

/-- The words x, y, z are spoken at three successive successful
    quiet additions and moves. No hypothesis about stations or stock
    ordering is required. -/
theorem recurrence {s t u v : Slip} {a b c : Nat}
    (hp : Positive s)
    (h₁ : move (quiet s a) = some t)
    (h₂ : move (quiet t b) = some u)
    (_h₃ : move (quiet u c) = some v) :
    word u c = word s a + word t b + b + 2*c := by
  obtain ⟨ht, hx, _⟩ := local_step hp h₁
  obtain ⟨_, _, hy⟩ := local_step ht h₂
  unfold word quiet Swirl.join at *
  omega

theorem parity {s t u v : Slip} {a b c : Nat}
    (hp : Positive s)
    (h₁ : move (quiet s a) = some t)
    (h₂ : move (quiet t b) = some u)
    (h₃ : move (quiet u c) = some v) :
    (word u c + word t b + word s a) % 2 = b % 2 := by
  rw [recurrence hp h₁ h₂ h₃]
  omega

end Swirl.Hoop
