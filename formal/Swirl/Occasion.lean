import Swirl.Meeting

namespace Swirl.Occasion
open Meeting

/- Prediction before checking: the uncut completion is invariant under
   exchanging actual arrivals. One guest supplies a seat, not a free
   slip. At 179 all four guest forms are legal; every pair is unequal
   after joining, and the next word has even parity precisely when
   the private calls agree. The existence of two guests is a premise
   for completion, not a guarantee of their eventual arrival. -/

theorem uncut_swap (e : Nat) (a b : Slip) :
    complete .uncut e a b = complete .uncut e b a := by
  have h : join a b = join b a := by simp [join, Nat.add_comm]
  simp only [complete, h]

/-- The actual uncut rewrite at a meeting. A balanced result is a new
    quiet table; only an unequal result provides a free traveller. -/
inductive Outcome where
  | quiet (address : Nat)
  | free (slip : Slip)
  deriving DecidableEq, Repr

def finish (e : Nat) (a b : Slip) : Outcome :=
  let s := incoming e a b
  if s.1 = s.2 then .quiet s.1 else .free s

theorem finish_swap (e : Nat) (a b : Slip) :
    finish e a b = finish e b a := by
  simp [finish, incoming, join, Nat.add_comm]

/-- Agreement with the existing uncut material rewrite. The singleton
    list here is the existing representation of one free release. -/
theorem finish_meeting (e : Nat) (a b : Slip) :
    complete .uncut e a b =
      match finish e a b with
      | .quiet q => ⟨some q, none, []⟩
      | .free s => ⟨none, none, [s]⟩ := by
  by_cases h : a.1+b.1 = a.2+b.2 <;>
    simp [complete, finish, incoming, join, h, Nat.add_comm]

/-- No phase or clock is consulted. A spent place rejects further
    arrival attempts, preserving their material outside this rewrite. -/
inductive Place where
  | empty
  | waiting (guest : Slip)
  | spent (result : Outcome)
  deriving DecidableEq, Repr

def arrive (e : Nat) (p : Place) (guest : Slip) : Option Place :=
  match p with
  | .empty => some (.waiting guest)
  | .waiting a => some (.spent (finish e a guest))
  | .spent _ => none

def release : Place → Option Slip
  | .spent (.free s) => some s
  | _ => none

def meeting (e : Nat) (a b : Slip) : Option Slip := do
  let p ← arrive e .empty a
  let q ← arrive e p b
  release q

theorem first_waits (e : Nat) (a : Slip) :
    (arrive e .empty a).bind release = none := rfl

theorem spent_blocks (e : Nat) (out : Outcome) (a : Slip) :
    arrive e (.spent out) a = none := rfl

theorem meeting_swap (e : Nat) (a b : Slip) :
    meeting e a b = meeting e b a := by
  simp [meeting, arrive, finish_swap]

theorem quiet_blocks (e y : Nat) :
    meeting e (e,y) (y,e) = none := by
  simp [meeting, arrive, finish, incoming, join, release, Nat.add_comm]

theorem ready {e : Nat} {a b : Slip}
    (ha : GuestAt e a) (hb : GuestAt e b)
    (hne : (join a b).1 ≠ (join a b).2) :
    meeting e a b = some (incoming e a b) ∧ Live (incoming e a b) := by
  have hpa := guestAt_live ha
  have hpb := guestAt_live hb
  have h : (incoming e a b).1 ≠ (incoming e a b).2 := by
    unfold incoming join at *
    omega
  simp [meeting, arrive, finish, h, release]
  unfold incoming join Live at *
  omega

inductive Opening where
  | a | ar | b | br
  deriving DecidableEq, Repr

def Opening.slip : Opening → Slip
  | .a => (7,6)
  | .ar => (6,7)
  | .b => (8,5)
  | .br => (5,8)

def Opening.data : Opening → Nat
  | .a | .ar => 33
  | .b | .br => 34

def Opening.guest : Opening → Slip
  | .a => (179,99)
  | .ar => (93,179)
  | .b => (179,102)
  | .br => (90,179)

/-- Both fittings installed before the visitor moves. A helper is
    itself an ordinary unspent slip; only the actual address matches. -/
def fittings : List (Nat × Slip) := [(33,(27,6)),(34,(22,12))]

def word (s : Slip) : Nat := s.1+s.2

def lane (s : Slip) (helperArrivesFirst : Bool) : Option (Nat × Slip) := do
  let v₁ ← move s
  let v₂ ← move v₁
  let v₃ ← move v₂
  let e := word v₂
  let (_, helper) ← fittings.find? (fun fitting => fitting.1 == e)
  let h ← move helper
  let shared ← if helperArrivesFirst then meeting e h v₃ else meeting e v₃ h
  if word shared = 179 then
    let guest ← move shared
    return (e,guest)
  else none

theorem lane_order (s : Slip) : lane s true = lane s false := by
  unfold lane
  simp [meeting_swap]

theorem legal179 (o : Opening) : GuestAt 179 o.guest := by
  cases o <;> simp [Opening.guest, guestAt_iff_address_admissible, admissible]

theorem lane_delivery (o : Opening) (helperArrivesFirst : Bool) :
    lane o.slip helperArrivesFirst = some (o.data,o.guest) := by
  cases o <;> cases helperArrivesFirst <;> decide

def answer (left right : Opening) : Option Nat := do
  let s ← meeting 179 left.guest right.guest
  let _ ← move s
  return word s

theorem agreement179 (left right : Opening) :
    ∃ w, answer left right = some w ∧ (w % 2 = 0 ↔ left.data = right.data) := by
  cases left <;> cases right <;> exact ⟨_, rfl, by decide⟩

theorem answer_swap (left right : Opening) : answer left right = answer right left := by
  unfold answer
  rw [meeting_swap]

end Swirl.Occasion
