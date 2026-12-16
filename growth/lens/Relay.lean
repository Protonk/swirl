import Mathlib.Data.ZMod.Basic

/- One whole circuit, enumerated from the common traveller at the bell.
   Positions are for the proof. Only arrivals at the marks reach the hand. -/
namespace Swirl.Relay

structure Lap (X : Type) (L : ℕ) where
  road : Equiv.Perm X
  stop : ℕ → X
  pos : X → ℕ
  lt : ∀ x, pos x < L
  visit : ∀ x, stop (pos x) = x
  index : ∀ i, i < L → pos (stop i) = i
  step : ∀ i, i < L → road (stop i) = stop (i+1)
  close : stop L = stop 0

variable {X : Type} [DecidableEq X] {L d : ℕ} (r : Lap X L)

def Advances (paint : X → ZMod d) (f : X → X) : Prop :=
  ∀ x, paint (f x) = paint x + 1

/-- At the earlier exchange the two destinations were interchanged.
    At the later exchange the two inputs are interchanged. -/
def Common (u v : ℕ) (paint : X → ZMod d) : Prop :=
  Advances paint r.road ∧
  Advances paint (Equiv.swap (r.stop 0) (r.stop u) ∘ r.road) ∧
  Advances paint (r.road ∘ Equiv.swap (r.stop 0) (r.stop v))

private theorem swap_same {f : X → ZMod d} {a b : X} (h : f b = f a) (x : X) :
    f (Equiv.swap a b x) = f x := by
  by_cases ha : x = a
  · rw [ha, Equiv.swap_apply_left, h]
  by_cases hb : x = b
  · rw [hb, Equiv.swap_apply_right, h]
  rw [Equiv.swap_apply_of_ne_of_ne ha hb]

theorem marks (u v : ℕ) (f : X → ZMod d) :
    Common r u v f ↔ Advances f r.road ∧ f (r.stop u) = f (r.stop 0) ∧
      f (r.stop v) = f (r.stop 0) := by
  constructor
  · rintro ⟨run, old, new⟩
    refine ⟨run, ?_, ?_⟩
    · have h := (old (r.road.symm (r.stop 0))).trans (run _).symm
      rwa [Function.comp_apply, Equiv.apply_symm_apply, Equiv.swap_apply_left] at h
    · have h := new (r.stop 0)
      rw [Function.comp_apply, Equiv.swap_apply_left, run] at h
      exact add_right_cancel h
  · rintro ⟨run, old, new⟩
    refine ⟨run, fun x => ?_, fun x => ?_⟩
    · rw [Function.comp_apply, swap_same old, run]
    · rw [Function.comp_apply, run, swap_same new]

theorem sizes {u v : ℕ} (hu : u < L) (hv : v < L) :
    (∃ f : X → ZMod d, Common r u v f) ↔ d ∣ u ∧ d ∣ v ∧ d ∣ L := by
  constructor
  · rintro ⟨f, common⟩
    obtain ⟨run, old, new⟩ := (marks r u v f).mp common
    have walk (i : ℕ) (hi : i ≤ L) : f (r.stop i) = f (r.stop 0) + i := by
      induction i with
      | zero => simp
      | succ i ih =>
        rw [← r.step i (by omega), run, ih (by omega), Nat.cast_succ, add_assoc]
    have divides (i : ℕ) (hi : i ≤ L) (same : f (r.stop i) = f (r.stop 0)) : d ∣ i := by
      rw [walk i hi, add_eq_left, ZMod.natCast_eq_zero_iff] at same
      exact same
    exact ⟨divides u hu.le old, divides v hv.le new, divides L le_rfl (congrArg f r.close)⟩
  · rintro ⟨du, dv, dl⟩
    let f : X → ZMod d := fun x => r.pos x
    have read (i : ℕ) (hi : i ≤ L) : f (r.stop i) = i := by
      unfold f
      rcases hi.eq_or_lt with h | h
      · rw [h, r.close, r.index 0 (by omega), Nat.cast_zero,
            (ZMod.natCast_eq_zero_iff _ _).mpr dl]
      rw [r.index i h]
    refine ⟨f, (marks r u v f).mpr ⟨?_, ?_, ?_⟩⟩
    · intro x
      have h := r.step (r.pos x) (r.lt x)
      rw [r.visit] at h
      rw [h, read _ (r.lt x), Nat.cast_succ]
    · rw [read _ hu.le, read 0 (by omega), Nat.cast_zero, ZMod.natCast_eq_zero_iff]
      exact du
    · rw [read _ hv.le, read 0 (by omega), Nat.cast_zero, ZMod.natCast_eq_zero_iff]
      exact dv

/-- Count up to the first mark. Read only the face at the next two. -/
def receipt (a b c : ℕ) : ℕ :=
  let m := Nat.gcd a (b % a)
  Nat.gcd m (c % m)

private theorem fold (m n : ℕ) : Nat.gcd m (n % m) = Nat.gcd m n :=
  (Nat.gcd_comm _ _).trans (Nat.gcd_rec _ _).symm

/-- Either partner can be reached first. For any three positive gaps the
    sizes that work on all three maps are exactly the divisors of the receipt. -/
theorem certificate {a b c : ℕ} (s : Lap X (a+b+c)) (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) {u v : ℕ} (order : u = a ∧ v = a+b ∨ u = a+b ∧ v = a) :
    (∃ f : X → ZMod d, Common s u v f) ↔ d ∣ receipt a b c := by
  rw [sizes s (by omega) (by omega)]
  unfold receipt
  simp only [fold, Nat.dvd_gcd_iff]
  suffices h : (d ∣ a ∧ d ∣ a+b ∧ d ∣ a+b+c) ↔ (d ∣ a ∧ d ∣ b) ∧ d ∣ c by
    rcases order with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact h
    · rwa [and_left_comm]
  by_cases h : d ∣ a
  · rw [Nat.dvd_add_right h]
    by_cases k : d ∣ b
    · simp [h, k, Nat.dvd_add_right (Nat.dvd_add h k)]
    simp [k]
  simp [h]

#print axioms certificate
end Swirl.Relay
