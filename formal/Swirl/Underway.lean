import Swirl.Cradle
import Swirl.Feeder

/- Prediction. The two actual outputs of a single contact can prepare
   both sides of another appointment. Their delivery order is free.
   Crossing the outputs of unrelated successes can break the promise. -/
namespace Swirl.Underway
open Room Vacancy Feeder Cradle

/-- A fixed wire sends the spent desk's joint paper to the traveller,
    and the worker's successor to join the bridge paper on the right.
    A full upstream desk is still waiting. No second stage can use it. -/
def connect (upstream : Result) (traveller bridge lead helper : Slip) : Option Result := do
  let ((none,some v),some u) := upstream | none
  let (some j,none) ← joinFull (full u bridge) | none
  let (_,some r,none) ← across (none,some j) | none
  run r (join v traveller) lead helper

/-- On a miss the other four papers stay where they are. On a hit
    the two upstream outputs have gone into the work downstream. -/
inductive Stock where
  | waiting (first : Result) (traveller bridge lead helper : Slip)
  | delivered (last : Result)

def play (one two visitor start seed lead helper : Slip) : Option Stock := do
  let t ← move start
  let b ← move seed
  let a ← move one
  let c ← move two
  let first ← OpenDesk.offer (full a c) visitor
  match first.1 with
  | (some _,some _) => return .waiting first t b lead helper
  | _ => return .delivered (← connect first t b lead helper)

def exitAt (k : Nat) (rev : Bool) : Result :=
  let r := resident k rev
  ((none,some (join r (lodged r))),some (centre k + centre k - high (lodged r),centre k))

theorem link {k : Nat} (hk : 3 < k) (rev : Bool) :
    connect ((none,some (joined k)),some (moved k rev)) (7,9) (3,2) (1,2) (1,2) =
      some (exitAt k rev) := by
  obtain ⟨j,w,step,_,hi,_⟩ := crossing hk rev
  have big : 12 ≤ high (resident k rev) := by rw [hi]; unfold centre; omega
  have result := complete big
  rw [hi] at result
  simp [connect,w,step,main_paper hk,result,exitAt]

theorem success {m n k : Nat} (hm : 1 < m) (hn : 1 < n) (hk : 3 < k)
    (rev : Bool) (h : matched m n k) :
    play (m,1) (n,1) (worker k rev) (7,2) (1,2) (1,2) (1,2) =
      some (.delivered (exitAt k rev)) := by
  simp [play,fixed_papers.1,fixed_papers.2,(paper_actual hm).1,(paper_actual hn).1,
    (offer_hit hk rev).mpr h,link hk rev]

theorem miss {m n k : Nat} (hm : 1 < m) (hn : 1 < n) (hk : 3 < k)
    (rev : Bool) (h : ¬ matched m n k) :
    play (m,1) (n,1) (worker k rev) (7,2) (1,2) (1,2) (1,2) =
      some (.waiting (full (paper m) (paper n),some (moved k rev)) (7,9) (3,2) (1,2) (1,2)) := by
  simp [play,fixed_papers.1,fixed_papers.2,(paper_actual hm).1,(paper_actual hn).1,
    offer_miss hk rev h]
  <;> rfl

/-- The final joined paper has a move, so the next vacancy is usable.
    No reset or turn count is required. -/
theorem another {k : Nat} (hk : 3 < k) (rev : Bool) :
    ∃ w r, across (exitAt k rev).1 = some (w,(some r,none)) ∧ GuestAt (high r) r := by
  obtain ⟨_,_,_,hr,hi,_⟩ := crossing hk rev
  exact OpenDesk.cross (ready_again (by rw [hi]; unfold centre; omega) hr)


/-- Any traveller prepared by a different scale fails. Equality of
    the scales suffices even if the first meetings were different. -/
theorem same_height {r : Slip} {d : Nat} (big : 12 ≤ high r) (hd : 12 ≤ d) :
    (∃ j t, run r (d-6,d-2) (1,2) (1,2) = some ((none,some j),some t)) ↔
      d = high r := by
  have small : high (lodged r) = 3 ∨ high (lodged r) = 5 := by
    cases h : Side.writtenLeft r <;> simp [lodged,h,high]
  have inputs : join (d-6,d-2) (sent r) = (d-high (lodged r),d) := by
    cases h : Side.writtenLeft r <;> simp [sent,lodged,h,join,high] <;> omega
  constructor
  · rintro ⟨j,t,h⟩
    have step : OpenDesk.offer (full r (lodged r)) (d-high (lodged r),d) =
        some ((none,some j),some t) := by
      rw [← inputs]
      unfold run at h
      rw [paid big] at h
      exact h
    have knocks : Knock.knocks (high r) (high (lodged r)) (d-high (lodged r),d) = true := by
      cases k : Knock.knocks (high r) (high (lodged r)) (d-high (lodged r),d)
      · cases m : move (d-high (lodged r),d) <;> simp [OpenDesk.offer,full,m,k] at step
      · rfl
    have kept : high (d-high (lodged r),d) = d := by simp [high]
    simp only [Knock.knocks,kept,Knock.matchesPair,decide_eq_true_eq] at knocks
    omega
  · rintro rfl
    exact ⟨_,_,complete big⟩

end Swirl.Underway
