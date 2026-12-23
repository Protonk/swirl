import Swirl.Meeting
import Swirl.FiveAhead

namespace Swirl.Hand
open Meeting

/- Two separate uses of a free slip. The list stores occurrences.
   Every occurrence is eligible, irrespective of its position. -/
inductive Use where
  | walk (s : Slip)
  | sit (s : Slip)
  deriving Repr, DecidableEq

def accepts (e : Nat) (s : Slip) : Bool :=
  max s.1 s.2 == e && admissible e (min s.1 s.2)

theorem accepts_iff (e : Nat) (s : Slip) : accepts e s ↔ GuestAt e s := by
  simp [accepts, guestAt_iff_address_admissible]

/-- The operands left over after taking one occurrence of s. -/
def takeOne (f : Field) (s : Slip) : Option (List Slip) :=
  if s ∈ f.queue then some (f.queue.erase s) else none

def act (f : Field) : Use → Option Field
  | .walk s => do
    let rest ← takeOne f s
    let t ← move s
    return {f with queue := rest ++ [t]}
  | .sit s => do
    let rest ← takeOne f s
    let e ← f.table
    if accepts e s then
      match f.seated with
      | none => some ⟨some e, some s, rest⟩
      | some g =>
        let out := complete .glider e g s
        some {out with queue := rest ++ out.queue}
    else none

/-- Only the examiner strings choices together. -/
def play (f : Field) (choices : List Use) : Option Field :=
  choices.foldlM act f

theorem independent {s t : Slip} {f : Field}
    (present : s ∈ f.queue) (m : move s = some t) :
    act f (.walk s) = some {f with queue := f.queue.erase s ++ [t]} := by
  simp [act, takeOne, present, m]

theorem both_uses {s : Slip} {e : Nat} {g : Option Slip} {rest : List Slip}
    (h : GuestAt e s) :
    let f : Field := ⟨some e, g, s :: rest⟩
    (act f (.sit s)).isSome ∧ (act f (.walk s)).isSome := by
  obtain ⟨_,t,ht⟩ := (live_iff_positive_movable s).mp (guestAt_live h)
  cases g <;> simp [act, takeOne, (accepts_iff e s).mpr h, ht]

def opening (v : Slip) : Field := ⟨some 3, none, [(1,2),(2,1),v]⟩

def makeThirteen : List Use :=
  [.walk (1,2), .sit (3,2), .walk (2,1), .sit (2,3),
   .walk (2,1), .walk (2,3), .sit (5,3), .walk (1,2), .walk (3,2), .sit (3,5),
   .walk (3,2), .walk (3,5), .sit (8,5), .walk (2,3), .walk (5,3), .sit (5,8)]

def visitor : List Use := [.walk (1,6), .walk (7,6)]
def partner : List Use := [.walk (3,5), .walk (8,5), .sit (8,13)]

/-- The visitor can already be holding 13 when the table is made. -/
theorem before_the_table :
    play (opening (1,6)) (visitor ++ makeThirteen ++ [.sit (7,13)] ++ partner) =
      some ⟨none,none,[(5,3),(28,39)]⟩ := by decide

theorem after_the_partner :
    play (opening (1,6)) (makeThirteen ++ partner ++ visitor ++ [.sit (7,13)]) =
      some ⟨none,none,[(5,3),(28,39)]⟩ := by decide

theorem one_more_addition :
    play (opening (1,6)) (visitor ++ [.walk (7,13)] ++ makeThirteen ++ partner) =
      some ⟨some 13,some (8,13),[(20,13),(5,3)]⟩ ∧
    ¬ GuestAt 13 (20,13) := by
  constructor
  · decide
  · simp [guestAt_iff_address_admissible]

/-- Three deliveries for a reader who will receive just one slip. -/
def makeFiftyFive : List Use := makeThirteen ++
  [.walk (5,3), .walk (5,8), .sit (13,8), .walk (3,5), .walk (8,5), .sit (8,13),
   .walk (8,5), .walk (8,13), .sit (21,13), .walk (5,8), .walk (13,8), .sit (13,21),
   .walk (13,8), .walk (13,21), .sit (34,21), .walk (8,13), .walk (21,13), .sit (21,34)]

def early : List Use := [.walk (1,27), .walk (28,27)]

def kept : List Use := early ++ makeFiftyFive ++
  [.walk (21,13), .walk (21,34), .sit (28,55), .sit (55,34)]

def passed : List Use := early ++ [.walk (28,55)] ++ makeFiftyFive ++
  [.walk (21,13), .walk (21,34), .sit (55,34), .walk (13,21), .walk (34,21), .sit (34,55)]

def other : List Use := kept ++ [.walk (13,21), .walk (34,21), .walk (34,55)]

theorem dispatch :
    play (opening (1,27)) kept = some ⟨none,none,[(13,21),(138,144)]⟩ ∧
    play (opening (1,27)) passed = some ⟨some 89,none,[(83,55),(34,21),(21,34)]⟩ ∧
    play (opening (1,27)) other = some ⟨none,none,[(138,144),(89,55)]⟩ := by decide

theorem indistinguishable (n : Nat) :
    ∃ a b, Late.advance n (83,55) = some a ∧ Late.advance n (89,55) = some b ∧
      Live a ∧ Live b ∧ Occasion.word a % 2 = Occasion.word b % 2 ∧
      Occasion.word a % 3 = Occasion.word b % 3 := by
  obtain ⟨a,b,ha,hb,la,lb,h⟩ :=
    FiveAhead.forever (x := (83,55)) (y := (89,55))
      (by simp [FiveAhead.alike]) (by simp [Live]) (by simp [Live]) n
  exact ⟨a,b,ha,hb,la,lb,(FiveAhead.next_word h).2⟩

end Swirl.Hand
