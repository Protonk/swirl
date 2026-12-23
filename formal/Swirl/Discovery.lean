import Swirl.ThreeHands
import Swirl.Carry
import Swirl.Occasion

namespace Swirl.Discovery
open ThreeHands

/- Prediction: a companion matching its offer creates a quiet result.
Every other choice should allow a move. Three choices therefore cannot
be served by a constant hand, but any two offers can share a reading
and spend the third companion. Crossed choices give mirror deliveries. -/

inductive Offer where
  | a | e | j
  deriving DecidableEq, Repr

def slip : Offer → Slip
  | .a => (21,34)
  | .e => (30,55)
  | .j => (51,89)

open Carry (mirror)
open Occasion (word)
def spend (o c : Offer) : Slip := join (slip o) (mirror (slip c))

/-- A free ordinary move is permitted only outside the hold guard. -/
def permitted (s : Slip) : Prop := ¬ held s ∧ ∃ t, move s = some t

theorem offers_held (o : Offer) : held (slip o) := by
  cases o <;> simp [slip,held,Live]

theorem productive (o c : Offer) :
    permitted (spend o c) ↔ o ≠ c := by
  cases o <;> cases c <;>
    simp [permitted, spend, slip, mirror, join, held, Live, move]

theorem no_constant (c : Offer) : ¬ ∀ o, permitted (spend o c) := by
  intro h
  exact (productive c c).mp (h c) rfl

/-- Each reading is of the physical slip, with no offer names. -/
def lowOdd (s : Slip) : Bool := min s.1 s.2 % 2 == 1
def highOdd (s : Slip) : Bool := max s.1 s.2 % 2 == 1
def unlikeParity (s : Slip) : Bool := lowOdd s != highOdd s

def byLow (b : Bool) : Offer := if b then .e else .a
def byHigh (b : Bool) : Offer := if b then .a else .j
def byUnlike (b : Bool) : Offer := if b then .j else .a

theorem pooled :
    lowOdd (slip .a) = lowOdd (slip .j) ∧
    highOdd (slip .e) = highOdd (slip .j) ∧
    unlikeParity (slip .a) = unlikeParity (slip .e) := by decide

theorem all_three_installations (o : Offer) :
    permitted (spend o (byLow (lowOdd (slip o)))) ∧
    permitted (spend o (byHigh (highOdd (slip o)))) ∧
    permitted (spend o (byUnlike (unlikeParity (slip o)))) := by
  simp only [productive]
  cases o <;> decide

theorem crossed_mirror (o c : Offer) :
    spend o c = mirror (spend c o) := by
  simp [spend, Carry.mirror, join, Nat.add_comm]

theorem crossed_word (o c : Offer) :
    word (spend o c) = word (spend c o) := by
  rw [crossed_mirror o c]
  simp [word,Carry.mirror,Nat.add_comm]

theorem actual_calls :
    move (spend .a .e) = some (76,140) ∧
    move (spend .e .a) = some (140,76) ∧
    move (spend .a .j) = some (110,195) ∧
    move (spend .j .a) = some (195,110) ∧
    move (spend .e .j) = some (119,225) ∧
    move (spend .j .e) = some (225,119) := by decide

/-- The third reserve can be assembled from the same two slips. -/
theorem reserves :
    held (34,21) ∧ held (55,30) ∧
    join (34,21) (55,30) = (89,51) ∧ held (89,51) := by
  simp [held, Live, join]

/-- Spending the first reserve without a reading succeeds once a
    quiet result may instead accept the second reserve. -/
theorem delayed_reserve :
    spend .a .a = (55,55) ∧ GuestAt 55 (55,30) ∧
    join (spend .a .a) (55,30) = (110,85) ∧
    permitted (110,85) ∧ word (110,85) = 195 ∧
    move (110,85) = some (110,195) ∧
    permitted (spend .e .a) ∧ permitted (spend .j .a) := by
  simp [spend, slip, Carry.mirror, join, GuestAt, permitted, held, Live, word, move]

/-- For a binary reading, a productive rule must exchange the selected
    companion on some pair whose readings differ. -/
theorem binary_cross (read : Offer → Bool) (choose : Bool → Offer)
    (h : ∀ o, permitted (spend o (choose (read o)))) :
    ∃ o c, read o ≠ read c ∧ choose (read o) = c ∧
      choose (read c) = o ∧ word (spend o (choose (read o))) =
        word (spend c (choose (read c))) := by
  have hn : ∀ o, o ≠ choose (read o) := fun o => (productive _ _).mp (h o)
  have hf : read (choose false) = true := by
    cases hr : read (choose false)
    · exact False.elim ((hn (choose false)) (by simp [hr]))
    · rfl
  have ht : read (choose true) = false := by
    cases hr : read (choose true)
    · rfl
    · exact False.elim ((hn (choose true)) (by simp [hr]))
  refine ⟨choose false, choose true, ?_, ?_, ?_, ?_⟩
  · simp [hf,ht]
  · simp [hf]
  · simp [ht]
  · rw [hf,ht]
    exact crossed_word _ _

/-- No nonconstant predicate of the reading descends to a predicate
    of the delivered word on every productive binary deal. -/
theorem reading_lost (read : Offer → Bool) (choose : Bool → Offer)
    (h : ∀ o, permitted (spend o (choose (read o))))
    (f : Bool → Prop) (g : Nat → Prop)
    (hf : ∀ o, f (read o) = g (word (spend o (choose (read o))))) :
    f false = f true := by
  obtain ⟨o,c,hne,_,_,hw⟩ := binary_cross read choose h
  have he : f (read o) = f (read c) := by rw [hf o, hf c, hw]
  cases ho : read o <;> cases hc : read c <;> simp_all

theorem word_spend (o c : Offer) :
    word (spend o c) = word (slip o) + word (slip c) := by
  simp [word, spend, join, Carry.mirror]
  omega

/-- Retaining the reading as well as the word restores the offer. -/
theorem reading_word_injective (read : Offer → Bool) (choose : Bool → Offer)
    {o c : Offer}
    (h : (read o, word (spend o (choose (read o)))) =
      (read c, word (spend c (choose (read c))))) : o = c := by
  have hr := congrArg Prod.fst h
  have hw := congrArg Prod.snd h
  simp only at hr hw
  rw [word_spend, word_spend, hr] at hw
  have hs : word (slip o) = word (slip c) := by omega
  cases o <;> cases c <;> simp_all [word,slip]

/-- The unspent reserve is part of the stock comparison. Spending the
    assembled mirrored J consumes both original reserves. -/
def preparedHigh (o : Offer) : Slip × Option Slip :=
  let c := byHigh (highOdd (slip o))
  (spend o c, if c = .a then some (55,30) else none)

/-- Local response after the first reserve has actually been spent.
    A balanced result accepts the remaining reserve only when it is
    a legal guest. A free live result leaves that reserve available. -/
def delayed (o : Offer) : Option (Slip × Option Slip) :=
  let s := spend o .a
  let reserve : Slip := (55,30)
  if s.1 = s.2 then
    if max reserve.1 reserve.2 == s.1 &&
        admissible s.1 (min reserve.1 reserve.2) then
      some (join s reserve,none)
    else none
  else if min s.1 s.2 % 3 != 0 then
    match move s with
    | some _ => some (s,some reserve)
    | none => none
  else none

theorem same_stock (o : Offer) :
    delayed o = some (preparedHigh o) := by
  cases o <;> decide

/-- Read the larger entry at intake and again on the slip returned by
    the ordinary move. Intermediate joins deliver no reading. -/
def receipts (o : Offer) : Option (Bool × Bool) := do
  let returned ← move (preparedHigh o).1
  return (highOdd (slip o), highOdd returned)

theorem two_answers :
    receipts .a = some (false,true) ∧
    receipts .e = some (true,false) ∧
    receipts .j = some (true,true) := by decide

theorem both_yes (o : Offer) :
    receipts o = some (true,true) ↔ o = .j := by
  cases o <;> decide

end Swirl.Discovery
