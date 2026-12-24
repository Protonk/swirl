import Swirl.OpenDesk

/- Prediction. If the refused slip can displace a second waiting
   slip, the paper that stays and the paper that reaches the traveller
   will fit one another. Both routes do two actual offers. -/
namespace Swirl.Cradle
open Room Vacancy

/-- Two exits, to the desk and to the traveller. A full desk releases
    the waiting helper. A returned paper takes the helper's place and
    pushes the original towards the traveller. No timeout. -/
def exchange (first : Result) (helper : Slip) : Option (Slip × Option Slip) :=
  match first with
  | ((some _,some _),none) => some (helper,none)
  | ((some _,none),some t) => some (t,some helper)
  | _ => none

/-- Exactly one paper reaches the traveller, by displacement or by
    return from the second offer. Both outlets firing would be a jam. -/
def deliver (r lead helper : Slip) : Option (Places × Slip) := do
  let first ← OpenDesk.offer (some r,none) lead
  let (next,early) ← exchange first helper
  let (p,late) ← OpenDesk.offer first.1 next
  match early, late with
  | some t,none | none,some t => return (p,t)
  | _,_ => none

/-- Only a full desk admits the joined paper. Keep the successor
    and both places even on a miss. -/
def run (r traveller lead helper : Slip) : Option Result := do
  let (p,h) ← deliver r lead helper
  match p with
  | (some _,some _) => OpenDesk.offer p (join traveller h)
  | _ => none

theorem first_stays {r : Slip} (big : 12 ≤ high r) (left : Side.writtenLeft r = true) :
    OpenDesk.offer (some r,none) (1,2) = some (full r (3,2),none) ∧
    OpenDesk.offer (full r (3,2)) (1,2) = some (full r (3,2),some (3,2)) := by
  have yes : Side.accepts r (3,2) = true := by
    simp [Side.accepts,Side.seats,left,show Side.writtenLeft (3,2) = true by decide,
      show high (3,2) = 3 by decide]; omega
  have no : Knock.knocks (high r) (high (3,2)) (1,2) = false := by
    simp [Knock.knocks,Knock.matchesPair,Grip.image,high]
  simp [OpenDesk.offer,full,show move (1,2) = some (3,2) by decide,yes,no]

theorem first_returns {r : Slip} (big : 12 ≤ high r) (right : Side.writtenLeft r = false) :
    OpenDesk.offer (some r,none) (1,2) = some ((some r,none),some (3,2)) ∧
    OpenDesk.offer (some r,none) (3,2) = some (full r (3,5),none) := by
  have no : Side.accepts r (3,2) = false := by
    simp [Side.accepts,Side.seats,right,show Side.writtenLeft (3,2) = true by decide]
  have yes : Side.accepts r (3,5) = true := by
    simp [Side.accepts,Side.seats,right,show Side.writtenLeft (3,5) = false by decide,
      show high (3,5) = 5 by decide]; omega
  simp [OpenDesk.offer,full,show move (1,2) = some (3,2) by decide,
    show move (3,2) = some (3,5) by decide,no,yes]

/-- These functions describe the results, never the routing decision. -/
def lodged (r : Slip) : Slip := if Side.writtenLeft r then (3,2) else (3,5)
def sent (r : Slip) : Slip := if Side.writtenLeft r then (3,2) else (1,2)

theorem paid {r : Slip} (big : 12 ≤ high r) :
    deliver r (1,2) (1,2) = some (full r (lodged r),sent r) := by
  cases side : Side.writtenLeft r
  · obtain ⟨a,b⟩ := first_returns big side
    simp [deliver,a,exchange,b,lodged,sent,side]
  · obtain ⟨a,b⟩ := first_stays big side
    unfold full at b
    simp [deliver,a,exchange,full,b,lodged,sent,side]

/-- Any compatible traveller will knock at the current two marks.
    The formula with subtraction is a hypothesis of the proof only. -/
theorem contact {r b s : Slip} (small : 0 < high b) (lt : high b < high r)
    (input : s = (high r-high b,high r)) :
    OpenDesk.offer (full r b) s = some
      ((none,some (join r b)),some (high r+high r-high b,high r)) := by
  have ps : Positive (high r-high b,high r) := by simp [Positive]; omega
  rw [input]
  exact OpenDesk.fire.mpr ((Knock.either_grip ps).mpr (.inr (Grip.possible small lt)))

theorem ready_again {r : Slip} (big : 12 ≤ high r) (hr : GuestAt (high r) r) :
    OpenDesk.ready r (lodged r) := by
  cases side : Side.writtenLeft r
  · exact OpenDesk.sound hr (s:=(3,2)) (by simp [Positive]) (by
      simpa [lodged,side] using (first_returns big side).2)
  · exact OpenDesk.sound hr (s:=(1,2)) (by simp [Positive]) (by
      simpa [lodged,side] using (first_stays big side).1)

theorem complete {r : Slip} (big : 12 ≤ high r) :
    run r (high r-6,high r-2) (1,2) (1,2) =
    some ((none,some (join r (lodged r))),some (high r+high r-high (lodged r),high r)) := by
  have size : high (lodged r) = 3 ∨ high (lodged r) = 5 := by
    cases e : Side.writtenLeft r <;> simp [lodged,e,high]
  have inputs : join (high r-6,high r-2) (sent r) = (high r-high (lodged r),high r) := by
    cases e : Side.writtenLeft r <;> simp [sent,lodged,e,join,high] <;>
      unfold high at big <;> omega
  unfold run
  rw [paid big]
  exact contact (by omega) (by omega) inputs

end Swirl.Cradle
