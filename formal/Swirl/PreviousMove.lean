import Swirl.OpenDesk

namespace Swirl.PreviousMove
open Knock Room

/- Prediction. A successful hit has a unique sorted input. Asking that
   this input have a positive predecessor cuts the interval of possible
   mark pairs. A further predecessor imposes the other strict bound. -/

def Previous (x y : Nat) : Prop :=
  ∃ p s t : Slip, Positive p ∧ move p = some s ∧ Hit x y s t

def Twice (x y : Nat) : Prop :=
  ∃ p q s t : Slip, Positive p ∧ move p = some q ∧
    move q = some s ∧ Hit x y s t

theorem hit_input {x y : Nat} {s t : Slip} (lt : x < y)
    (ps : Positive s) (hit : Hit x y s t) :
    high s = y ∧ low s + x = y ∧ 0 < x := by
  rcases (either_grip ps).mp hit with g|g
  · exact (Grip.invitation ps).mp ⟨t,g⟩
  · have bad := (Grip.any_arrival ps g).1
    omega

private theorem prior_positive {p s : Slip} (ps : Positive p)
    (m : move p = some s) : Positive s :=
  ⟨(guestAt_live (positive_move_at ps.1 ps.2 m)).1,
   (guestAt_live (positive_move_at ps.1 ps.2 m)).2.1⟩

private theorem postmove_bound {p s : Slip} (ps : Positive p)
    (m : move p = some s) : high s < 2*low s := by
  have h := (guestAt_iff_address_admissible _ _).mp (positive_move_guest ps.1 ps.2 m)
  simp [admissible,high,low] at h ⊢
  omega

private theorem clean_hit {x y : Nat} (hx : 0 < x) (lt : x < y) :
    Hit x y (y-x,y) (y+y-x,y) := by
  have ps : Positive (y-x,y) := by simp [Positive]; omega
  exact (either_grip ps).mpr (Or.inl (Grip.possible hx lt))

theorem previous_iff {x y : Nat} (hx : 0 < x) (lt : x < y) :
    Previous x y ↔ 2*x < y := by
  constructor
  · rintro ⟨p,s,t,ps,m,hit⟩
    have bounds := postmove_bound ps m
    have shape := hit_input lt (prior_positive ps m) hit
    omega
  · intro h
    refine ⟨(y-x,x),(y-x,y),(y+y-x,y),?_,?_,clean_hit hx lt⟩
    · simp [Positive]; omega
    · simp [move,show ¬ y-x < x by omega,show x < y-x by omega]
      omega

private theorem move_shape {q s : Slip} (pq : Positive q)
    (m : move q = some s) : min s.1 s.2 = max q.1 q.2 ∧
      max s.1 s.2 = q.1+q.2 := by
  rcases q with ⟨a,b⟩
  simp only [Positive] at pq
  simp only [move] at m
  split at m
  · simp at m
    subst s
    simp
    omega
  · split at m
    · simp at m
      subst s
      simp
      omega
    · contradiction

/-- A second preceding ordinary move exists exactly between the next
    two strict boundaries. In particular 3*x ≤ y rules it out. -/
theorem twice_iff {x y : Nat} (hx : 0 < x) (lt : x < y) :
    Twice x y ↔ 2*x < y ∧ y < 3*x := by
  constructor
  · rintro ⟨p,q,s,t,pp,first,second,hit⟩
    have pq := prior_positive pp first
    have ps := prior_positive pq second
    have shape := hit_input lt ps hit
    have bounds := postmove_bound pq second
    have prior := postmove_bound pp first
    have shape2 := move_shape pq second
    rcases q with ⟨a,b⟩
    rcases s with ⟨c,d⟩
    simp [high,low] at shape bounds prior shape2
    omega
  · rintro ⟨lower,upper⟩
    refine ⟨(y-2*x,x),(y-x,x),(y-x,y),(y+y-x,y),?_,?_,?_,clean_hit hx lt⟩
    · simp [Positive]; omega
    · simp [move,show y-2*x < x by omega]
      omega
    · simp [move,show ¬y-x<x by omega,show x<y-x by omega]
      omega

theorem no_previous_76_89 : ¬ Previous 76 89 := by
  rw [previous_iff (by decide) (by decide)]
  decide

theorem previous_3_76 :
    Positive (73,3) ∧ move (73,3) = some (73,76) ∧
    Hit 3 76 (73,76) (149,76) := by
  refine ⟨by simp [Positive],by decide,?_⟩
  simp [Hit,knocks,matchesPair,high,Grip.image,move]

end Swirl.PreviousMove
