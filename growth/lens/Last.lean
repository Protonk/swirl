import Mathlib.Data.Nat.Basic

/- An occupied input may trade its exit with another occupied input.
   Slots include the waits. No bound on the number of slots or dates. -/
namespace Swirl.Street
variable {X : Type}

structure Post (X : Type) where
  used : ℕ → X → Prop
  road : ℕ → X → X
  trade : ℕ → X → X
  move : ∀ t x, used (t+1) (road t x) ↔ used t x
  exchange : ∀ t x, road (t+1) x = road t (trade t x)
  partners : ∀ t x, used t (trade t x) ↔ used t x
  quiet : ∀ t x, ¬used t x → trade t x = x

variable (p : Post X)

/-- The observer does not participate in defining last visits. -/
def Last (t : ℕ) (x : X) := p.used t x ∧ ∀ s, t < s → ¬p.used s x

theorem fixed {t : ℕ} {x : X} (last : Last p t x) {s : ℕ} (later : t+1 ≤ s) :
    p.road s x = p.road (t+1) x := by
  induction later with
  | refl => rfl
  | @step u hu ih =>
    rw [p.exchange, p.quiet u x (last.2 u hu), ih]

/-- The final exit is occupied on the next date even when the person
    who used x will leave by another exit. -/
theorem next {t : ℕ} {x : X} (last : Last p t x) :
    Last p (t+1) (p.road (t+1) x) := by
  constructor
  · rw [p.exchange,p.move,p.partners]
    exact last.1
  · intro s after
    obtain _|s := s
    · omega
    have later : t+1 ≤ s := by omega
    rw [← fixed p last later,p.move]
    exact last.2 s later

/-- Start one date after the final visitor and take each exit as it stands.
    On every arrival the last visit was one date ago. The exit taken now
    agrees with the exit at every later inspection of that slot. -/
theorem one_behind (t : ℕ) (x : ℕ → X) (start : Last p t (x 0))
    (walk : ∀ n, x (n+1) = p.road (t+n+1) (x n)) (n : ℕ) :
    Last p (t+n) (x n) ∧ ∀ s, t+n+1 ≤ s → p.road s (x n) = x (n+1) := by
  have trace (j : ℕ) : Last p (t+j) (x j) := by
    induction j with
    | zero => exact start
    | succ i ih =>
      rw [walk]
      exact next p ih
  exact ⟨trace n,fun _ h => (fixed p (trace n) h).trans (walk n).symm⟩

/- Start dates afresh at the bell. Every exit carries the label of
   the input it belonged to then. Each trade moves the label with it. -/
def ribbon : ℕ → X → X
  | 0 => id
  | t+1 => fun x => ribbon t (p.trade t x)

theorem labelled (t : ℕ) (x : X) : p.road t x = p.road 0 (ribbon p t x) := by
  induction t generalizing x with
  | zero => rfl
  | succ t ih =>
    rw [p.exchange, ih, ribbon]

/-- Each delivery takes the next step on the road at the bell. The
    passenger, the boarding input and the waiting time may all change.
    This theorem assumes the seats have been found. -/
theorem delivered (note lap seat : ℕ → X) (time : ℕ → ℕ)
    (choose : ∀ i, ribbon p (time i) (seat i) = note i)
    (ride : ∀ i, note (i+1) = p.road (time i) (seat i))
    (start : note 0 = lap 0)
    (mapStep : ∀ i, lap (i+1) = p.road 0 (lap i)) (n : ℕ) :
    note n = lap n := by
  induction n with
  | zero => exact start
  | succ i ih => rw [ride, labelled, choose, ih, mapStep]

#print axioms one_behind
#print axioms delivered
end Swirl.Street
