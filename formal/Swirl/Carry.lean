import Swirl.Slip

namespace Swirl.Carry

/- Prediction before checking: reflecting both inputs reflects a join;
reflecting a move reflects its delivery and preserves its word or failure.
A mirror bit propagated toward the leaves should remove each inserted
reflection while retaining every occurrence and the fixed operation tree. -/

def mirror (s : Slip) : Slip := (s.2,s.1)

def turn (b : Bool) (s : Slip) : Slip := if b then mirror s else s

theorem mirror_move (s : Slip) :
    move (mirror s) = (move s).map mirror := by
  rcases s with ⟨a,b⟩
  by_cases h : a < b
  · have k : ¬ b < a := by omega
    simp [move, mirror, h, k, Nat.add_comm]
  · by_cases k : b < a
    · simp [move, mirror, h, k, Nat.add_comm]
    · simp [move, mirror, h, k]

inductive Tree where
  | leaf (s : Slip)
  | step (p : Tree)
  | join (p q : Tree)
  | swap (p : Tree)

/-- A failed move leaves the slip in hand and records none. Each child
    is evaluated once, in fixed left-to-right order. -/
def attempt (s : Slip) : Slip × List (Option Nat) :=
  match move s with
  | none => (s,[none])
  | some t => (t,[some (s.1+s.2)])

abbrev Delivery := Slip × List (Option Nat)

def reflect (b : Bool) (d : Delivery) : Delivery := (turn b d.1,d.2)

def step (d : Delivery) : Delivery :=
  let a := attempt d.1
  (a.1,d.2 ++ a.2)

def combine (d e : Delivery) : Delivery :=
  (Swirl.join d.1 e.1,d.2 ++ e.2)

def Tree.run : Tree → Delivery
  | .leaf s => (s,[])
  | .step p => Carry.step p.run
  | .join p q => combine p.run q.run
  | .swap p => reflect true p.run

def Tree.prepare (b : Bool) : Tree → Tree
  | .leaf s => .leaf (turn b s)
  | .step p => .step (p.prepare b)
  | .join p q => .join (p.prepare b) (q.prepare b)
  | .swap p => p.prepare (!b)

theorem attempt_turn (b : Bool) (s : Slip) :
    attempt (turn b s) = reflect b (attempt s) := by
  cases b
  · rfl
  · simp only [turn, if_true]
    unfold attempt
    rw [mirror_move]
    cases h : move s <;> simp [reflect, turn, mirror, Nat.add_comm]

theorem step_reflect (b : Bool) (d : Delivery) :
    step (reflect b d) = reflect b (step d) := by
  simp [step, reflect, attempt_turn, reflect]

theorem combine_reflect (b : Bool) (d e : Delivery) :
    combine (reflect b d) (reflect b e) = reflect b (combine d e) := by
  cases b <;> rfl

theorem reflect_swap (b : Bool) (d : Delivery) :
    reflect (!b) d = reflect b (reflect true d) := by
  cases b <;> rfl

theorem Tree.prepare_run (p : Tree) (b : Bool) :
    (p.prepare b).run = reflect b p.run := by
  induction p generalizing b with
  | leaf s => rfl
  | step p ih => simp [Tree.prepare, Tree.run, ih, step_reflect]
  | join p q ihp ihq => simp [Tree.prepare, Tree.run, ihp, ihq, combine_reflect]
  | swap p ih => simp [Tree.prepare, Tree.run, ih, reflect_swap]

/-- The prepared plan has exactly the old non-swap tree and only
    independent reversals of its original leaf occurrences. -/
inductive Prepared : Tree → Tree → Prop
  | leaf (s : Slip) (b : Bool) :
      Prepared (.leaf s) (.leaf (turn b s))
  | step {p q : Tree} : Prepared p q → Prepared (.step p) (.step q)
  | join {p q r t : Tree} :
      Prepared p r → Prepared q t → Prepared (.join p q) (.join r t)
  | swap {p q : Tree} : Prepared p q → Prepared (.swap p) q

theorem Tree.prepared (p : Tree) (b : Bool) : Prepared p (p.prepare b) := by
  induction p generalizing b with
  | leaf s => exact Prepared.leaf s b
  | step p ih => exact Prepared.step (ih b)
  | join p q ihp ihq => exact Prepared.join (ihp b) (ihq b)
  | swap p ih => exact Prepared.swap (ih (!b))

/-- No input orientation is shared between distinct leaf occurrences.
    The equality includes every attempted word in order and final slip. -/
theorem eliminate_swaps (p : Tree) :
    ∃ q : Tree, Prepared p q ∧ q.run = p.run := by
  refine ⟨p.prepare false, p.prepared false, ?_⟩
  rw [Tree.prepare_run]
  cases h : p.run
  rfl

end Swirl.Carry
