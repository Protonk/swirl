import Swirl.PreviousMove

/- Prediction. The same opening can take any vacancy made by a
   successful crossing, in either orientation. Even the word equality
   test cannot matter to those two particular offers. -/
namespace Swirl.SmallHand
open Room OpenDesk PreviousMove

/-- The least two different calls are 3 and 4. Each paper carries
    at least 2, and the one with the larger call carries at least 3. -/
theorem floor {a b r : Slip} {w : Nat} (h : ready a b)
    (m : across (none,some (join a b)) = some (w,(some r,none))) :
    12 ≤ high r ∧ GuestAt (high r) r := by
  have bounds : GuestAt (high a) a ∧ GuestAt (high b) b ∧ high a ≠ high b := by
    rcases h with h|h
    · exact ⟨h.1,h.2.1,Nat.ne_of_lt h.2.2.1⟩
    · exact ⟨h.2.1,h.1,Ne.symm (Nat.ne_of_lt h.2.2.1)⟩
  have pos : Positive (join a b) := by
    have la := guestAt_live bounds.1
    have lb := guestAt_live bounds.2.1
    simp [Positive,join,Live] at la lb ⊢
    omega
  have step : move (join a b) = some r := by
    cases hm : move (join a b) <;> simp [across,Vacancy.transfer,hm] at m
    rw [m.2]
  have hi : high r = (join a b).1 + (join a b).2 :=
    guestAt_max (positive_move_at pos.1 pos.2 step)
  refine ⟨?_,positive_move_guest pos.1 pos.2 step⟩
  simp [guestAt_iff_address_admissible,admissible,high] at bounds
  rw [hi]
  simp only [join]
  omega

/-- In this restricted supply the first two calls are 3 and 5. -/
private theorem first_two {s : Slip} (hs : s = (1,2) ∨ s = (2,1)) :
    ∃ u v, move s = some u ∧ move u = some v ∧
      high u = 3 ∧ high v = 5 ∧ Live s := by
  rcases hs with rfl|rfl
  · exact ⟨(3,2),(3,5),by decide,by decide,rfl,rfl,by simp [Live]⟩
  · exact ⟨(2,3),(5,3),by decide,by decide,rfl,rfl,by simp [Live]⟩

theorem small {r s : Slip} (large : 12 ≤ high r) (hr : GuestAt (high r) r)
    (input : s = (1,2) ∨ s = (2,1)) :
    ∃ t n, Fill r s t n ∧ n ≤ 2 ∧ (high t = 3 ∨ high t = 5) ∧
      Previous (high t) (high r) ∧ ready r t := by
  obtain ⟨u,v,m,k,three,five,ls⟩ := first_two input
  obtain ⟨lu,_⟩ := Side.move_flips ls m
  have flip := (Side.move_flips lu k).2
  have path : ∃ t n, Side.Offers r s t n ∧ n ≤ 2 ∧ (high t = 3 ∨ high t = 5) ∧
      GuestAt (high t) t ∧ Side.accepts r t = true := by
    cases a : Side.accepts r u
    · have b : Side.accepts r v = true := by
        have h3 : high r ≠ 3 := by omega
        have h5 : high r ≠ 5 := by omega
        cases ru : Side.writtenLeft r <;> cases uu : Side.writtenLeft u <;>
          simp [Side.accepts,Side.seats,three,five,h3,h5,ru,flip,uu] at a ⊢
      exact ⟨_,2,.miss m a (.seat k b),by decide,.inr five,
        positive_move_guest lu.1 lu.2.1 k,b⟩
    · exact ⟨_,1,.seat m a,by decide,.inl three,positive_move_guest ls.1 ls.2.1 m,a⟩
  obtain ⟨t,n,run,b,mark,ht,yes⟩ := path
  exact ⟨t,n,land run,b,mark,(previous_iff (by omega) (by omega)).mpr (by omega),
    Side.safe hr ht yes⟩

end Swirl.SmallHand
