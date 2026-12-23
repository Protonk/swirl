import Swirl.Complement

namespace Swirl.Reach
open Receipt Spend ThreeHands MoreZero Swirl.Complement

/- Prediction before enumeration. Giving the unused spare to everyone
   can defeat the count of receipts. The last bit of 00010 should
   still require a common descendant of the working slip and visitor. -/

/-- Labels travel only in the experimenter's account. -/
structure Piece where
  slip : Slip
  work : Bool
  guest : Bool

abbrev Stock := List Piece

def opening (o : Bool) : Stock :=
  match complete o true with
  | none => []
  | some f => ⟨f.slip,true,false⟩ :: ⟨visitor true,false,true⟩ ::
      f.spare.toList.map (fun s => ⟨s,false,false⟩)

local instance (s : Slip) : Decidable (held s) := by unfold held Live; infer_instance
local instance (s t : Slip) : Decidable (Fits s t) :=
  decidable_of_iff _ (fits_iff s t).symm
local instance (s t : Slip) : Decidable (JoinAllowed s t) := by
  unfold JoinAllowed
  infer_instance

/-- Remove one occurrence in every possible way, retaining order.
    For joins, take the second occurrence only from the suffix. -/
def picks : Stock → List (Stock × Piece × Stock)
  | [] => []
  | p :: ps => ([],p,ps) :: (picks ps).map (fun (l,x,r) => (p::l,x,r))

def actions (xs : Stock) : List (Option Nat × Stock) :=
  (picks xs).flatMap fun (l,p,r) =>
    let call := (put p.slip).toList.map fun t =>
      (some (mass p.slip), l ++ {p with slip := t} :: r)
    let joins := (picks r).filterMap fun (m,q,n) =>
      if JoinAllowed p.slip q.slip then
        let t : Piece := ⟨join p.slip q.slip, p.work || q.work, p.guest || q.guest⟩
        some (none, l ++ m ++ n ++ [t])
      else none
    call ++ joins

/-- Include a short row at a dead end or an exhausted search. Each call
    supplies one word. Each silent join removes one occurrence, so four
    operations cover two more calls from at most three slips. -/
def census (xs : Stock) (words : List Nat) : Nat → List (List Nat × Bool)
  | 0 => [(words,xs.any fun p => p.work && p.guest)]
  | k+1 =>
    let steps := actions xs
    if words.length = 2 ∨ steps.isEmpty then [(words,xs.any fun p => p.work && p.guest)]
    else steps.flatMap fun (w,ys) => census ys (words ++ w.toList) k

def rows := census (opening true) [] 4 ++ census (opening false) [] 4

theorem seven : rows = [
    ([7411,12026],true), ([7411,12034],true),
    ([7411,15],false), ([7411,15],false),
    ([15,7411],false), ([15,23],false), ([7251,11780],true)] := by decide

/-- With pooled fresh marks in call order the fourth is always odd.
    The fifth is even exactly on rows with a common descendant. -/
theorem fifth {words : List Nat} {met : Bool} (h : (words,met) ∈ rows) :
    ∃ a b, words = [a,b] ∧ a % 2 = 1 ∧ (b % 2 = 0 ↔ met = true) := by
  rw [seven] at h
  simp at h
  rcases h with h|h|h|h|h|h <;> obtain ⟨rfl,rfl⟩ := h <;>
    exact ⟨_,_,rfl,by decide,by decide⟩

/-- Exhaust the branches up to the first common descendant or a dead
    end. Running out of depth with a possible step fails the check.
    The bound is for the proof alone. No count goes to the listener. -/
def apart (xs : Stock) : Nat → Bool
  | 0 => (xs.any fun p => p.work && p.guest) || (actions xs).isEmpty
  | k+1 => (xs.any fun p => p.work && p.guest) ||
      (actions xs).all (fun (w,ys) => w.all (fun n => n % 2 == 1 && [7411,15,23].contains n) && apart ys k)

/-- Before the meeting every possible call is odd, including calls
    after the first two calls. Earlier marks must stay excluded. -/
theorem odd_until_meeting (o : Bool) : apart (opening o) 5 = true := by
  cases o <;> decide

end Swirl.Reach
