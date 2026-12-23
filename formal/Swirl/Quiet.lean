import Swirl.Late

namespace Swirl.Quiet
open Occasion

/- Prediction: simultaneous divisibility by a fixed modulus is
   invariant in both directions under a successful solo move. A 33
   arm is simultaneously divisible by 2 only, and a 34 arm by 3 only.
   When different arms join, the divisible arm contributes zero in
   its modulus and cannot cancel the other arm's nonzero residue. -/

def arm (o : Opening) (c extra : Nat) : Option Slip := do
  let t ← Late.advance 4 o.slip
  Late.advance extra (join t (c,c))

def divisible (p : Nat) (s : Slip) : Prop :=
  s.1 % p = 0 ∧ s.2 % p = 0

theorem move_divisible {p : Nat} {s t : Slip} (h : move s = some t) :
    divisible p t ↔ divisible p s := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [move, hab] at h
    subst t
    simp [divisible, Nat.add_mod]
    intro hb
    simp [hb]
  · by_cases hba : b < a
    · simp [move, hab, hba] at h
      subst t
      simp [divisible, Nat.add_mod]
      intro ha
      simp [ha]
    · simp [move, hab, hba] at h

theorem advance_divisible {p n : Nat} {s t : Slip}
    (h : Late.advance n s = some t) : divisible p t ↔ divisible p s := by
  induction n generalizing s with
  | zero => simp [Late.advance] at h; subst t; rfl
  | succ n ih =>
    cases hm : move s with
    | none => simp [Late.advance, hm] at h
    | some u =>
      simp [Late.advance, hm] at h
      exact (ih h).trans (move_divisible hm)

theorem two_words {p : Nat} {s t : Slip} (h : move s = some t) :
    (word s % p = 0 ∧ word t % p = 0) ↔ divisible p s := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [move, hab] at h
    subst t
    simp only [word, divisible]
    constructor
    · rintro ⟨h₁,h₂⟩
      rw [Nat.add_mod (a+b) b, h₁] at h₂
      simp at h₂
      rw [Nat.add_mod a b, h₂] at h₁
      simp at h₁
      exact ⟨h₁,h₂⟩
    · rintro ⟨h₁,h₂⟩
      have hs : (a+b)%p = 0 := by rw [Nat.add_mod, h₁,h₂]; simp
      exact ⟨hs,by rw [Nat.add_mod,hs,h₂]; simp⟩
  · by_cases hba : b < a
    · simp [move, hab, hba] at h
      subst t
      simp only [word, divisible]
      constructor
      · rintro ⟨h₁,h₂⟩
        rw [Nat.add_mod a (a+b), h₁] at h₂
        simp at h₂
        rw [Nat.add_mod a b, h₂] at h₁
        simp at h₁
        exact ⟨h₂,h₁⟩
      · rintro ⟨h₁,h₂⟩
        have hs : (a+b)%p = 0 := by rw [Nat.add_mod,h₁,h₂]; simp
        exact ⟨hs,by rw [Nat.add_mod,h₁,hs]; simp⟩
    · simp [move, hab, hba] at h

theorem join_divisible {p : Nat} {s t : Slip} (h : divisible p s) :
    divisible p (join s t) ↔ divisible p t := by
  obtain ⟨h₁,h₂⟩ := h
  simp [divisible, join, Nat.add_mod, h₁,h₂]

theorem join_divisible_right {p : Nat} {s t : Slip} (h : divisible p t) :
    divisible p (join s t) ↔ divisible p s := by
  have he : join s t = join t s := by simp [join, Nat.add_comm]
  rw [he]
  exact join_divisible h

theorem arm_code (o : Opening) {c extra : Nat} {s : Slip}
    (hc : (c,extra) = (5,1) ∨ (c,extra) = (11,0)) (hs : arm o c extra = some s) :
    (divisible 2 s ↔ o.data = 33) ∧ (divisible 3 s ↔ o.data = 34) := by
  simp only [Prod.mk.injEq] at hc
  rcases hc with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> cases o <;> simp [arm, Late.advance, Opening.slip,
    move, join] at hs <;> subst s <;> simp [divisible, Opening.data]

theorem arms_code (left right : Opening) {a b x y : Slip} {n m : Nat}
    (ha : arm left 5 1 = some a) (hb : arm right 11 0 = some b)
    (hx : Late.advance n a = some x) (hy : Late.advance m b = some y) :
    (divisible 2 (join x y) ∨ divisible 3 (join x y)) ↔ left.data = right.data := by
  obtain ⟨ha₂,ha₃⟩ := arm_code left (Or.inl rfl) ha
  obtain ⟨hb₂,hb₃⟩ := arm_code right (Or.inr rfl) hb
  have hx₂ : divisible 2 x ↔ left.data = 33 := (advance_divisible hx).trans ha₂
  have hx₃ : divisible 3 x ↔ left.data = 34 := (advance_divisible hx).trans ha₃
  have hy₂ : divisible 2 y ↔ right.data = 33 := (advance_divisible hy).trans hb₂
  have hy₃ : divisible 3 y ↔ right.data = 34 := (advance_divisible hy).trans hb₃
  cases left <;> cases right <;> simp [Opening.data] at *
  all_goals first
    | exact Or.inl ((join_divisible hx₂).mpr hy₂)
    | exact Or.inr ((join_divisible hx₃).mpr hy₃)
    | simp [join_divisible hx₂, join_divisible_right hy₃, hy₂, hx₃]
    | simp [join_divisible_right hy₂, join_divisible hx₃, hx₂, hy₃]

theorem late_agreement (left right : Opening) {a b x y s t : Slip} {n m k : Nat}
    (ha : arm left 5 1 = some a) (hb : arm right 11 0 = some b)
    (hx : Late.advance n a = some x) (hy : Late.advance m b = some y)
    (hs : Late.advance k (join x y) = some s) (ht : move s = some t) :
    ((word s % 2 = 0 ∧ word t % 2 = 0) ∨
      (word s % 3 = 0 ∧ word t % 3 = 0)) ↔ left.data = right.data := by
  rw [two_words ht, two_words ht, advance_divisible hs, advance_divisible hs]
  exact arms_code left right ha hb hx hy

/-- One completed move with neither mark suffices. The move itself
    supplies evidence that a word was made. There is no timeout. -/
theorem unmarked (left right : Opening) {a b x y s t : Slip} {n m k : Nat}
    (ha : arm left 5 1 = some a) (hb : arm right 11 0 = some b)
    (hx : Late.advance n a = some x) (hy : Late.advance m b = some y)
    (hs : Late.advance k (join x y) = some s) (ht : move s = some t)
    (two : word s % 2 ≠ 0) (three : word s % 3 ≠ 0) :
    left.data ≠ right.data := by
  intro same
  rcases (late_agreement left right ha hb hx hy hs ht).mpr same with h | h
  · exact two h.1
  · exact three h.1

end Swirl.Quiet
