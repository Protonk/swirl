import Swirl.OpenDesk

namespace Swirl.Feeder
open Room Vacancy Knock

/- Prediction. Three independent workers can meet at a grip. The
   contact selects their mark relations without giving anyone k.
   The two papers it actually returns then supply the two branches
   of the smaller desk. -/

def paper (m : Nat) : Slip := (m,m+1)
def worker (k : Nat) (rev : Bool) : Slip := if rev then (k,3) else (3,k)
def moved (k : Nat) (rev : Bool) : Slip := if rev then (k,k+3) else (k+3,k)
def joined (k : Nat) : Slip := (2*k-5,2*k-3)
def centre (k : Nat) : Nat := 2*k+8
def resident (k : Nat) (rev : Bool) : Slip :=
  if rev then (centre k,k+5) else (k+6,centre k)

def matched (m n k : Nat) : Prop :=
  (m+1 = k-3 ∧ n+1 = k) ∨ (n+1 = k-3 ∧ m+1 = k)

theorem paper_actual {m : Nat} (hm : 1 < m) :
    move (m,1) = some (paper m) ∧ GuestAt (high (paper m)) (paper m) := by
  have h : move (m,1) = some (paper m) :=
    by simp [move,paper,show ¬m<1 by omega,hm]
  exact ⟨h,positive_move_guest (by simp; omega) (by simp) h⟩

theorem worker_actual {k : Nat} (hk : 3 < k) (rev : Bool) :
    move (worker k rev) = some (moved k rev) := by
  cases rev <;> simp [worker,moved,move,hk,show ¬k<3 by omega,Nat.add_comm]

/-- No mark is chosen on arrival. The actual input chooses which
    contact it can work, if either. -/
theorem contact_iff {m n k : Nat} (hk : 3 < k) (rev : Bool) :
    knocks (high (paper m)) (high (paper n)) (worker k rev) = true ↔ matched m n k := by
  cases rev <;>
    simp [knocks,matchesPair,high,paper,worker,Grip.image,matched,
      Nat.max_eq_left (show 3 ≤ k by omega),Nat.max_eq_right (show 3 ≤ k by omega)] <;>
    omega

theorem joined_actual {m n k : Nat} (h : matched m n k) :
    join (paper m) (paper n) = joined k := by
  rcases h with h|h <;> simp [paper,joined,join] <;> omega

theorem hit_reveals {m n k : Nat} (hk : 3 < k) (rev : Bool) {t : Slip}
    (hit : Hit (high (paper m)) (high (paper n)) (worker k rev) t) :
    matched m n k ∧ join (paper m) (paper n) = joined k ∧ t = moved k rev := by
  have hm := (contact_iff hk rev).mp hit.2
  have step := hit.1
  rw [worker_actual hk rev] at step
  exact ⟨hm,joined_actual hm,(Option.some.inj step).symm⟩

/-- The two outputs of a successful executable offer have exactly
    the states used below. Any unmatched independent supply misses. -/
theorem offer_hit {m n k : Nat} (hk : 3 < k) (rev : Bool) :
    OpenDesk.offer (full (paper m) (paper n)) (worker k rev) =
      some ((none,some (joined k)),some (moved k rev)) ↔ matched m n k := by
  constructor
  · intro h
    have step := worker_actual hk rev
    cases c : knocks (high (paper m)) (high (paper n)) (worker k rev)
    · simp [OpenDesk.offer,full,step,c] at h
    · exact (contact_iff hk rev).mp c
  · intro h
    have c := (contact_iff hk rev).mpr h
    exact (OpenDesk.fire.mpr ⟨worker_actual hk rev,c⟩).trans
      (by rw [joined_actual h])

theorem offer_miss {m n k : Nat} (hk : 3 < k) (rev : Bool)
    (h : ¬ matched m n k) :
    OpenDesk.offer (full (paper m) (paper n)) (worker k rev) =
      some (full (paper m) (paper n),some (moved k rev)) := by
  have c : knocks (high (paper m)) (high (paper n)) (worker k rev) = false := by
    cases q : knocks (high (paper m)) (high (paper n)) (worker k rev)
    · rfl
    · exact False.elim (h ((contact_iff hk rev).mp q))
  simp [OpenDesk.offer,full,worker_actual hk rev,c]

theorem fixed_papers :
    move (7,2) = some (7,9) ∧ move (1,2) = some (3,2) := by decide

theorem main_paper {k : Nat} (hk : 3 < k) :
    join (joined k) (7,9) = (centre k-6,centre k-2) := by
  simp [join,joined,centre]
  omega

/-- Consume the moving paper and the actual little successor.
    Move the joined original from the right place to the left. -/
theorem crossing {k : Nat} (hk : 3 < k) (rev : Bool) :
    ∃ j : Slip,
      joinFull (full (moved k rev) (3,2)) = some (some j,none) ∧
      across (none,some j) = some (centre k,(some (resident k rev),none)) ∧
      GuestAt (high (resident k rev)) (resident k rev) ∧
      high (resident k rev) = centre k ∧ Side.writtenLeft (resident k rev) = rev := by
  have h : move (join (moved k rev) (3,2)) = some (resident k rev) := by
    cases rev <;> simp [move,join,moved,resident,centre,show ¬ k+3+3 < k+2 by omega] <;> omega
  have p : Positive (join (moved k rev) (3,2)) := by
    cases rev <;> simp [Positive,join,moved]
  refine ⟨_,rfl,?_,positive_move_guest p.1 p.2 h,?_,?_⟩
  · simp [across,transfer,h]
    cases rev <;> simp [join,moved,centre] <;> omega
  · cases rev <;> simp [high,resident,centre] <;> omega
  · cases rev <;> simp [Side.writtenLeft,resident,centre] <;> omega

example : centre 34 = 76 := by decide

end Swirl.Feeder
