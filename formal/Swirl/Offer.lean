import Swirl.Interleave

namespace Swirl.Offer
open Occasion

/- Prediction: 13 is unmarked, the next two calls are marked, and
   53 or 55 is the first unmarked call following a marked call.
   A local contact request at that completed move should recover
   the old fitted arm without a count of moves. -/

inductive Place where
  | travelling (slip : Slip) (previousMarked : Bool)
  | offered (slip : Slip)
  deriving DecidableEq, Repr

def marked (w : Nat) : Bool := w % 2 == 0 || w % 3 == 0

def begin (s : Slip) : Place := .travelling s false

/-- The current move must succeed before its word enters the detector.
    A pending offer has no solo-move rewrite. -/
def step : Place → Option (Nat × Place)
  | .offered _ => none
  | .travelling s previous => do
    let t ← move s
    let w := word s
    let m := marked w
    return (w, if previous && !m then .offered t else .travelling t m)

/-- Supply the actual quiet operand only at the pending offer.
    The extra solo work is whatever the given approach permits. -/
def accept : Place → Slip → Option Slip
  | .offered s, q => some (join s q)
  | .travelling _ _, _ => none

theorem waiting_blocks (s : Slip) : step (.offered s) = none := rfl

/-- The investigator may inspect a finite execution. Fuel is not
    part of Place, the detector, or the contact rule. -/
def inspect : Nat → Place → List Nat × Place
  | 0, p => ([],p)
  | n+1, p => match step p with
    | none => ([],p)
    | some (w,q) =>
      let (ws,r) := inspect n q
      (w::ws,r)

def admitted (o : Opening) : Slip :=
  match o with
  | .a => (53,33)
  | .ar => (33,53)
  | .b => (55,34)
  | .br => (34,55)

def speech (o : Opening) : List Nat :=
  match o with
  | .a | .ar => [13,20,33,53]
  | .b | .br => [13,21,34,55]

theorem admission (o : Opening) :
    inspect 4 (begin o.slip) = (speech o,.offered (admitted o)) := by
  cases o <;> decide

theorem actual_four (o : Opening) :
    Late.advance 4 o.slip = some (admitted o) := by
  cases o <;> decide

/-- The complete speech includes the actual third call. The next
    unmarked call has completed before contact is accepted. -/
theorem heard_data (o : Opening) :
    (inspect 4 (begin o.slip)).1[2]? = some o.data := by
  cases o <;> decide

theorem no_early_offer (o : Opening) :
    ∀ n < 4, ∃ s b, (inspect n (begin o.slip)).2 = .travelling s b := by
  intro n hn
  have h : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by omega
  rcases h with rfl | rfl | rfl | rfl <;> cases o <;> exact ⟨_,_,rfl⟩

/-- The old fitted arm is exactly the genuine local admission,
    followed by spending its quiet operand and its agreed solo work. -/
theorem fitted_arm (o : Opening) (c extra : Nat) :
    ((accept (.offered (admitted o)) (c,c)).bind (Late.advance extra)) =
      Quiet.arm o c extra := by
  simp [accept, Quiet.arm, actual_four]

def output (p : Place) (c extra : Nat) : Option Slip :=
  (accept p (c,c)).bind (Late.advance extra)

theorem admitted_arm (o : Opening) (c extra : Nat) :
    output (inspect 4 (begin o.slip)).2 c extra = Quiet.arm o c extra := by
  rw [admission]
  exact fitted_arm o c extra

/-- Both actual approaches admit by the local detector, then have
    live continuations for all independent finite delays. -/
theorem available (left right : Opening) (i j k : Nat) :
    ∃ a b x y s t u,
      output (.offered (admitted left)) 5 1 = some a ∧
      output (.offered (admitted right)) 11 0 = some b ∧
      Late.advance i a = some x ∧ Late.advance j b = some y ∧
      Late.advance k (join x y) = some s ∧ move s = some t ∧ move t = some u := by
  simpa [output, fitted_arm] using Quiet.available left right i j k

theorem late_agreement (left right : Opening) {a b x y s t : Slip} {i j k : Nat}
    (ha : output (.offered (admitted left)) 5 1 = some a)
    (hb : output (.offered (admitted right)) 11 0 = some b)
    (hx : Late.advance i a = some x) (hy : Late.advance j b = some y)
    (hs : Late.advance k (join x y) = some s) (ht : move s = some t) :
    ((word s % 2 = 0 ∧ word t % 2 = 0) ∨
      (word s % 3 = 0 ∧ word t % 3 = 0)) ↔ left.data = right.data := by
  rw [output, fitted_arm] at ha hb
  exact Quiet.late_agreement left right ha hb hx hy hs ht

/-- Current marks alone cannot select the offer: the first call and
    the later qualifying call are both unmarked. -/
theorem current_only (o : Opening) :
    marked (word o.slip) = marked (speech o)[3]! ∧
      marked (speech o)[3]! = false := by
  cases o <;> decide

end Swirl.Offer
