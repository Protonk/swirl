import Swirl.PreviousMove

namespace Swirl.OnRoad
open Room Knock PreviousMove

/- Prediction. The next available first mark is the old low entry.
   One more move replaces it by the old high entry. After the first
   move every later available first mark strictly increases. -/

def gap (s : Slip) : Nat := high s-low s

/-- A line of ordinary moves. Its length is only a proof-side account. -/
inductive Road : Slip → Nat → Slip → Prop where
  | stop (s : Slip) : Road s 0 s
  | walk {s t u n} : move s = some t → Road t n u → Road s (n+1) u

theorem move_marks {s t : Slip} (ps : Positive s) (m : move s = some t) :
    low t = high s ∧ high t = high s+low s ∧ gap t = low s := by
  rcases s with ⟨a,b⟩
  simp only [Positive] at ps
  simp only [move] at m
  split at m
  · simp at m
    subst t
    simp [high,low,gap]
    omega
  · split at m
    · simp at m
      subst t
      simp [high,low,gap]
      omega
    · contradiction

theorem opportunity {s t : Slip} (ps : Positive s) (m : move s = some t) :
    gap t = high s-gap s ∧ high t = 2*high s-gap s := by
  have h := move_marks ps m
  unfold gap at *
  unfold high low at *
  omega

theorem post_gap_lt {s : Slip} (hs : GuestAt (high s) s) :
    gap s < low s := by
  have h := (guestAt_iff_address_admissible _ _).mp hs
  simp [admissible,high,low,gap] at h ⊢
  have bounds := of_decide_eq_true h
  omega

theorem later {s t : Slip} {n : Nat} (hs : GuestAt (high s) s)
    (road : Road s n t) : GuestAt (high t) t ∧ gap s ≤ gap t := by
  induction road with
  | stop => exact ⟨hs,Nat.le_refl _⟩
  | walk m _ ih =>
    have live := guestAt_live hs
    have ht := positive_move_guest live.1 live.2.1 m
    obtain ⟨hu,le⟩ := ih ht
    have g := (move_marks ⟨live.1,live.2.1⟩ m).2.2
    have b := post_gap_lt hs
    exact ⟨hu,by omega⟩

theorem after_hit {x y : Nat} {s t : Slip} (lt : x < y)
    (ps : Positive s) (hit : Hit x y s t) :
    gap s = x ∧ low t = y ∧ gap t = y-x ∧ high t = 2*y-x := by
  have shape := hit_input lt ps hit
  have m := move_marks ps hit.1
  unfold gap at *
  omega

/-- If the next first mark is below the old high, only the very
    next move is a candidate, and its two marks are already fixed. -/
theorem next_only {x y x' y' n : Nat} {s t u v : Slip}
    (lt : x < y) (lt' : x' < y') (ps : Positive s)
    (hit : Hit x y s t) (road : Road t n u) (second : Hit x' y' u v)
    (small : x' < y) :
    n = 0 ∧ x' = y-x ∧ y' = 2*y-x := by
  have ht := positive_move_guest ps.1 ps.2 hit.1
  have shape := after_hit lt ps hit
  cases road with
  | stop =>
    have live := guestAt_live ht
    have h := hit_input lt' ⟨live.1,live.2.1⟩ second
    unfold gap at shape
    omega
  | walk m rest =>
    have live := guestAt_live ht
    have hn := positive_move_guest live.1 live.2.1 m
    obtain ⟨hu,grow⟩ := later hn rest
    have hLive := guestAt_live hu
    have h := hit_input lt' ⟨hLive.1,hLive.2.1⟩ second
    have g := (move_marks ⟨live.1,live.2.1⟩ m).2.2
    unfold gap at *
    omega

theorem no_second {x y x' y' B n : Nat} {s t u v : Slip}
    (lt : x < y) (lt' : x' < y') (ps : Positive s)
    (hit : Hit x y s t) (road : Road t n u)
    (room : x+B < y) (small : x' ≤ B) :
    ¬ Hit x' y' u v := by
  intro second
  have h := next_only lt lt' ps hit road second (by omega)
  omega

theorem small_no_second {x y x' y' n : Nat} {s t u v : Slip}
    (lt : x < y) (lt' : x' < y') (ps : Positive s)
    (hit : Hit x y s t) (road : Road t n u)
    (first : x = 3 ∨ x = 5) (height : 11 ≤ y)
    (small : x' = 3 ∨ x' = 5) :
    ¬ Hit x' y' u v :=
  no_second (B:=5) lt lt' ps hit road (by omega) (by omega)

theorem sharp_at_ten :
    Hit 5 10 (5,10) (15,10) ∧ Hit 5 15 (15,10) (15,25) := by
  simp [Hit,knocks,matchesPair,high,Grip.image,move]

theorem sharp_for_three :
    move (5,3) = some (5,8) ∧
    Hit 3 8 (5,8) (13,8) ∧ Hit 5 13 (13,8) (13,21) := by
  simp [Hit,knocks,matchesPair,high,Grip.image,move]

end Swirl.OnRoad
