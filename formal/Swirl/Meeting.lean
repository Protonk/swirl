import Swirl.Slip
import Std

namespace Swirl.Meeting

inductive Cut where
  | uncut
  | thirteen
  | glider
  deriving DecidableEq, Repr

structure Field where
  table : Option Nat
  seated : Option Slip
  queue : List Slip
  deriving DecidableEq, Repr

def thirteenGate (e y : Nat) : Bool :=
  decide (0 < y+y-e ∧ y+y-e < e-y)

def thirteenPieces (e y : Nat) : List Slip :=
  [(e-y, y+y-e), (y, e-y), (y, e)]

def gliderPieces (e y : Nat) : List Slip :=
  [(y, e-y), (e-y, y)]

/-- Material immediately before the second guest is processed. -/
def incoming (e : Nat) (first second : Slip) : Slip :=
  join (e,e) (join first second)

def sumFree : List Slip → Slip
  | [] => (0,0)
  | s :: rest => join s (sumFree rest)

/-- Keep both columns, including the table and any seated guest. -/
def columns (f : Field) : Slip :=
  join (match f.table with | none => (0,0) | some e => (e,e))
    (join (f.seated.getD (0,0)) (sumFree f.queue))

/-- Both guests have called the installed table e. The cut is a choice
    made after adding the two guest columns. -/
def complete (cut : Cut) (e : Nat) (first second : Slip) : Field :=
  let guests := join first second
  if guests.1 = guests.2 then
    let y := min second.1 second.2
    match cut with
    | .uncut => ⟨some (guests.1 + e), none, []⟩
    | .thirteen =>
      if thirteenGate e y then ⟨some e, none, thirteenPieces e y⟩
      else ⟨some (guests.1 + e), none, []⟩
    | .glider => ⟨some guests.1, none, gliderPieces e y⟩
  else ⟨none, none, [join guests (e,e)]⟩

def opposite (cut : Cut) (e y : Nat) : Field :=
  complete cut e (e,y) (y,e)

/-- The literal joined slip cannot make another smaller-to-sum move. -/
theorem balanced_join_quiet (first second : Slip)
    (h : (join first second).1 = (join first second).2) :
    move (join first second) = none := by
  simp [move, h]

/-- Equal guest columns at a common table force opposite orientations
    with the same unchanged entry. -/
theorem balanced_guests {e : Nat} {first second : Slip}
    (hf : GuestAt e first) (hs : GuestAt e second)
    (h : (join first second).1 = (join first second).2) :
    ∃ y : Nat, y < e ∧ e < y+y ∧
      ((first = (e,y) ∧ second = (y,e)) ∨
       (first = (y,e) ∧ second = (e,y))) := by
  obtain ⟨x, hxe, hex, rfl | rfl⟩ := hf <;>
    obtain ⟨y, hye, hey, rfl | rfl⟩ := hs <;> simp [join] at h
  · omega
  · refine ⟨x, hxe, hex, Or.inl ⟨rfl, ?_⟩⟩
    congr 1 <;> omega
  · refine ⟨x, hxe, hex, Or.inr ⟨rfl, ?_⟩⟩
    congr 1 <;> omega
  · omega

/-- No-cut conservation does not need legal arrival hypotheses. -/
theorem uncut_conserves (e : Nat) (first second : Slip) :
    columns (complete .uncut e first second) = incoming e first second := by
  by_cases h : first.1 + second.1 = first.2 + second.2 <;>
    simp [complete, join, h, columns, incoming, sumFree] <;> omega

/-- The unequal branch is the same for all three choices. -/
theorem unequal_conserves (cut : Cut) (e : Nat) (first second : Slip)
    (h : (join first second).1 ≠ (join first second).2) :
    columns (complete cut e first second) = incoming e first second := by
  simp [join] at h
  simp [complete, join, h, columns, incoming, sumFree] <;> omega

/-- Reversing the order of opposite guests changes neither the selected
    continuation nor its queue. -/
theorem opposite_order (cut : Cut) (e y : Nat) (hy : y ≤ e) :
    complete cut e (y,e) (e,y) = opposite cut e y := by
  simp [opposite, complete, join, Nat.add_comm, Nat.min_eq_left hy,
    Nat.min_eq_right hy]

/-- Each legal opposite-guest cut conserves both columns. -/
theorem opposite_conserves (cut : Cut) (e y : Nat) (hy : y ≤ e) :
    columns (opposite cut e y) = incoming e (e,y) (y,e) := by
  cases cut <;>
    simp [opposite, complete, join, Nat.add_comm, Nat.min_eq_left hy,
      columns, incoming, sumFree, gliderPieces, thirteenPieces, thirteenGate]
  · split <;> simp [sumFree, join] <;> omega
  · omega

theorem complete_conserves (cut : Cut) (e : Nat) (first second : Slip)
    (hf : GuestAt e first) (hs : GuestAt e second) :
    columns (complete cut e first second) = incoming e first second := by
  by_cases h : (join first second).1 = (join first second).2
  · obtain ⟨y, hy, _, ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩⟩ := balanced_guests hf hs h
    · exact opposite_conserves cut e y (Nat.le_of_lt hy)
    · rw [opposite_order cut e y (Nat.le_of_lt hy), opposite_conserves cut e y (Nat.le_of_lt hy)]
      simp [incoming, join, Nat.add_comm]
  · exact unequal_conserves cut e first second h

/-- A tail of waiting callers contributes its own two columns unchanged. -/
theorem sumFree_append (before after : List Slip) :
    sumFree (before ++ after) = join (sumFree before) (sumFree after) := by
  induction before with
  | nil => simp [sumFree, join]
  | cons s rest ih => simp [sumFree, ih, join, Nat.add_assoc]

theorem columns_prepend_queue (f : Field) (rest : List Slip) :
    columns { f with queue := rest ++ f.queue } = join (columns f) (sumFree rest) := by
  simp [columns, sumFree_append, join]
  omega

theorem complete_with_queue_conserves (cut : Cut) (e : Nat) (first second : Slip)
    (rest : List Slip) (hf : GuestAt e first) (hs : GuestAt e second) :
    columns { complete cut e first second with queue := rest ++ (complete cut e first second).queue }
      = join (incoming e first second) (sumFree rest) := by
  rw [columns_prepend_queue, complete_conserves cut e first second hf hs]

/-- The gate selects the left-heavy orientation of the first Thirteen
    release. Positivity of its right entry already follows from arrival. -/
theorem thirteen_gate_iff (e y : Nat) (hy : y < e) (he : e < y+y) :
    thirteenGate e y = true ↔ y+y+y < e+e := by
  simp [thirteenGate]
  omega

theorem thirteen_fallback (e y : Nat) (hy : y ≤ e)
    (h : thirteenGate e y = false) :
    opposite .thirteen e y = opposite .uncut e y := by
  simp [opposite, complete, join, Nat.add_comm, Nat.min_eq_left hy, h]

/-- With the gate open, each Thirteen release is live. -/
theorem thirteen_pieces_live (e y : Nat) (hy : y < e) (h : thirteenGate e y = true) :
    ∀ s ∈ thirteenPieces e y, Live s := by
  simp [thirteenGate] at h
  simp [thirteenPieces, Live]
  omega

theorem glider_pieces_live (e y : Nat) (hy : y < e) (h : e < y+y) :
    ∀ s ∈ gliderPieces e y, Live s := by
  simp [gliderPieces, Live]
  omega

def opening (turned : Bool := false) : Field :=
  ⟨some 13, none, [(5,3), if turned then (5,3) else (3,5)]⟩

/-- One caller at a time. A release is appended to the rear of the queue. -/
def call (cut : Cut) (field : Field) : Option (Nat × Field) := do
  let slip :: rest := field.queue | none
  let guest ← move slip
  let word := slip.1 + slip.2
  if field.table = some word then
    match field.seated with
    | none => some (word, ⟨field.table, some guest, rest⟩)
    | some first =>
      let next := complete cut word first guest
      some (word, { next with queue := rest ++ next.queue })
  else some (word, { field with queue := rest ++ [guest] })

/-- At most n calls, stopping when no caller can make a move. -/
def trace (cut : Cut) : Nat → Field → List (Nat × Field)
  | 0, _ => []
  | n+1, field =>
    match call cut field with
    | none => []
    | some (word, next) => (word, next) :: trace cut n next

def words (cut : Cut) (n : Nat) (field : Field) : List Nat :=
  (trace cut n field).map Prod.fst

example : words .uncut 5 (opening false) = [8,8,13,13] := by decide
example : words .thirteen 5 (opening false) = [8,8,13,13,8] := by decide
example : words .glider 5 (opening false) = [8,8,13,13,13] := by decide

example : opposite .uncut 13 8 = ⟨some 34, none, []⟩ := by decide
example : opposite .thirteen 13 8 = ⟨some 13, none, [(5,3),(8,5),(8,13)]⟩ := by decide
example : opposite .glider 13 8 = ⟨some 21, none, [(8,5),(5,8)]⟩ := by decide

example : words .uncut 5 (opening true) = [8,8,13,13,68] := by decide
example : words .thirteen 5 (opening true) = [8,8,13,13,68] := by decide
example : words .glider 5 (opening true) = [8,8,13,13,68] := by decide

-- A legal opposite pair can lie exactly on the rejected Thirteen cut.
example : opposite .thirteen 9 6 = opposite .uncut 9 6 := by decide
example : opposite .glider 9 6 = ⟨some 15, none, [(6,3),(3,6)]⟩ := by decide

-- Reordering the releases preserves the columns and changes the next word.
example : columns (opposite .thirteen 13 8) =
    columns ⟨some 13, none, [(8,13),(5,3),(8,5)]⟩ := by decide
example : words .thirteen 1 ⟨some 13, none, [(8,13),(5,3),(8,5)]⟩ = [21] := by decide

end Swirl.Meeting
