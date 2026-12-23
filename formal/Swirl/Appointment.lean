import Swirl.Interleave
import Swirl.Carry
import Swirl.FiveAhead

namespace Swirl.Appointment
open Meeting Late Quiet

/- Prediction: mirror openings have the same growing absolute gap
   at each solo depth. Distinct depths cannot balance. At equal
   depths their columns are reversed, so their free join balances.
   Actual Glider meetings require the common address in addition. -/

theorem gap_rises (n : Nat) :
    (gaps (2,3) n).1 < (gaps (2,3) (n+1)).1 := by
  have h : below (2,3) (grow (2,3)) := by simp [below, grow]
  have hn := gaps_below h n
  rw [gaps_next] at hn
  exact hn.1

theorem gap_monotone {n m : Nat} (h : n ≤ m) :
    (gaps (2,3) n).1 ≤ (gaps (2,3) m).1 := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step m _ ih => exact Nat.le_trans ih (Nat.le_of_lt (gap_rises m))

theorem gap_injective {n m : Nat}
    (h : (gaps (2,3) n).1 = (gaps (2,3) m).1) : n = m := by
  by_cases hn : n = m
  · exact hn
  · exfalso
    by_cases hlt : n < m
    · have hk := gap_monotone (show n+1 ≤ m by omega)
      have hr := gap_rises n
      omega
    · have hk := gap_monotone (show m+1 ≤ n by omega)
      have hr := gap_rises m
      omega

theorem advance_mirror {s t : Slip} {n : Nat}
    (h : advance n s = some t) :
    advance n (Carry.mirror s) = some (Carry.mirror t) := by
  induction n generalizing s with
  | zero => simp [advance] at h; subst t; rfl
  | succ n ih =>
    cases hm : move s with
    | none => simp [advance, hm] at h
    | some u =>
      simp [advance, hm] at h
      simp [advance, Carry.mirror_move, hm, ih h]

theorem free_balance {n m : Nat} {s t : Slip}
    (hs : advance n (3,5) = some s) (ht : advance m (5,3) = some t) :
    (join s t).1 = (join s t).2 ↔ n = m := by
  constructor
  · intro hb
    have ha := profile_advance hs
    have hc := profile_advance ht
    have h₁ : profile (3,5) = (2,3) := rfl
    have h₂ : profile (5,3) = (2,3) := rfl
    rw [h₁] at ha
    rw [h₂] at hc
    apply gap_injective
    rw [← ha, ← hc]
    unfold profile join at *
    omega
  · intro he
    subst m
    have hu := advance_mirror hs
    change advance n (5,3) = some (Carry.mirror s) at hu
    rw [ht] at hu
    cases hu
    simp [join, Carry.mirror, Nat.add_comm]

theorem actual_eight :
    move (3,5) = some (8,5) ∧ move (5,3) = some (5,8) ∧
    GuestAt 8 (8,5) ∧ GuestAt 8 (5,8) := by
  simp [move, guestAt_iff_address_admissible, admissible]

theorem cut_eight :
    complete .glider 8 (8,5) (5,8) =
      ⟨some 13, none, [(5,3),(3,5)]⟩ := by decide

theorem uncut_eight :
    complete .uncut 8 (8,5) (5,8) =
      ⟨some 21, none, []⟩ := by decide

/-- Independent actual moves pay the next common address. The 8 calls
    encounter no table in this installation after the cut. -/
theorem next_arrivals :
    advance 2 (5,3) = some (13,8) ∧
    advance 2 (3,5) = some (8,13) ∧
    GuestAt 13 (13,8) ∧ GuestAt 13 (8,13) := by
  simp [advance, move, guestAt_iff_address_admissible, admissible]

theorem next_cut :
    complete .glider 13 (13,8) (8,13) =
      ⟨some 21, none, [(8,5),(5,8)]⟩ := by decide

/-- The first free call on each arm is a+b. If no meeting
    intercepts it, the next call is 2a+b. Both arrivals are legal. -/
theorem glider_approach {a b : Nat} (hb : 0 < b) (hab : b < a) :
    move (a,b) = some (a,a+b) ∧ move (b,a) = some (a+b,a) ∧
    move (a,a+b) = some (2*a+b,a+b) ∧
    move (a+b,a) = some (a+b,2*a+b) ∧
    GuestAt (2*a+b) (2*a+b,a+b) ∧ GuestAt (2*a+b) (a+b,2*a+b) := by
  have h₁ : ¬ a < b := by omega
  have h₂ : a < a+b := by omega
  have h₃ : ¬ a+b < a := by omega
  have he : a+(a+b) = 2*a+b := by omega
  have hy : a+b < 2*a+b := by omega
  have hz : 2*a+b < (a+b)+(a+b) := by omega
  refine ⟨?_, ?_, ?_, ?_, ⟨a+b,hy,hz,Or.inl rfl⟩,
    ⟨a+b,hy,hz,Or.inr rfl⟩⟩
  all_goals simp [move, hab, h₁, h₂, h₃, he, Nat.add_comm b a] <;> omega

theorem glider_continue {a b : Nat} (_hb : 0 < b) (_hab : b < a) :
    complete .glider (2*a+b) (2*a+b,a+b) (a+b,2*a+b) =
      ⟨some (3*a+2*b), none, [(a+b,a),(a,a+b)]⟩ ∧
    complete .glider (2*a+b) (a+b,2*a+b) (2*a+b,a+b) =
      ⟨some (3*a+2*b), none, [(a+b,a),(a,a+b)]⟩ := by
  have hy : a+b ≤ 2*a+b := by omega
  have he : 2*a+b-(a+b) = a := by omega
  have hq : 2*a+b+(a+b) = 3*a+2*b := by omega
  rw [opposite_order .glider _ _ hy]
  simp [opposite, complete, join, Nat.add_comm (a+b) (2*a+b),
    Nat.min_eq_left hy, gliderPieces, he, hq]

theorem opening_three :
    move (1,2) = some (3,2) ∧ move (2,1) = some (2,3) ∧
    complete .glider 3 (3,2) (2,3) = ⟨some 5, none, [(2,1),(1,2)]⟩ ∧
    complete .glider 3 (2,3) (3,2) = ⟨some 5, none, [(2,1),(1,2)]⟩ ∧
    advance 2 (2,1) = some (5,3) ∧ advance 2 (1,2) = some (3,5) ∧
    complete .glider 5 (5,3) (3,5) = ⟨some 8, none, [(3,2),(2,3)]⟩ ∧
    complete .glider 5 (3,5) (5,3) = ⟨some 8, none, [(3,2),(2,3)]⟩ := by decide

/-- The missed visitor's future call sequence lies between the
    consecutive appointment rows, if both continue by their solo
    Fibonacci equations. This is a numerical statement, not a
    guarantee that the appointments are actually installed. -/
theorem missed_between (n : Nat) :
    (gaps (13,21) n).1 < (gaps (20,33) n).1 ∧
    (gaps (20,33) n).1 < (gaps (13,21) (n+1)).1 := by
  have h : below (13,21) (20,33) := by simp [below]
  have k : below (20,33) (grow (13,21)) := by simp [below,grow]
  rw [← gaps_next]
  exact ⟨(gaps_below h n).1,(gaps_below k n).1⟩

/-- Passing the matching address leaves this solo arithmetic unchanged.
    The same free history may be available before the table exists, or
    after another pair has spent it. -/
theorem visitor_pass :
    advance 1 (1,6) = some (7,6) ∧
    advance 2 (1,6) = some (7,13) ∧
    advance 3 (1,6) = some (20,13) ∧
    advance 5 (1,6) = some (53,33) := by decide

theorem visitor_competition :
    GuestAt 13 (7,13) ∧ GuestAt 13 (8,13) ∧ GuestAt 13 (13,8) ∧
    complete .glider 13 (7,13) (8,13) = ⟨none,none,[(28,39)]⟩ ∧
    complete .glider 13 (8,13) (7,13) = ⟨none,none,[(28,39)]⟩ ∧
    complete .glider 13 (7,13) (13,8) = ⟨none,none,[(33,34)]⟩ ∧
    complete .glider 13 (13,8) (7,13) = ⟨none,none,[(33,34)]⟩ := by
  simp [guestAt_iff_address_admissible, admissible, complete, join]

theorem pass_alike : FiveAhead.alike (53,33) (5,3) ∧
    Live (53,33) ∧ Live (5,3) := by
  simp [FiveAhead.alike, Live]

theorem pass_forever (n : Nat) :
    ∃ a b, advance n (53,33) = some a ∧ advance n (5,3) = some b ∧
      Live a ∧ Live b ∧ FiveAhead.alike a b ∧
      Occasion.word a % 6 = Occasion.word b % 6 ∧ Occasion.word a % 2 = Occasion.word b % 2 ∧ Occasion.word a % 3 = Occasion.word b % 3 := by
  obtain ⟨a,b,ha,hb,la,lb,h⟩ :=
    FiveAhead.forever pass_alike.1 pass_alike.2.1 pass_alike.2.2 n
  exact ⟨a,b,ha,hb,la,lb,h,FiveAhead.next_word h⟩

theorem repair_arrival :
    move (12,1) = some (12,13) ∧ GuestAt 13 (12,13) := by
  simp [move, GuestAt]

theorem repair_competition :
    complete .glider 13 (12,13) (8,13) = ⟨none,none,[(33,39)]⟩ ∧
    complete .glider 13 (8,13) (12,13) = ⟨none,none,[(33,39)]⟩ ∧
    complete .glider 13 (12,13) (13,8) = ⟨none,none,[(38,34)]⟩ ∧
    complete .glider 13 (13,8) (12,13) = ⟨none,none,[(38,34)]⟩ := by decide

def detectable (s : Slip) : Prop := divisible 2 s ∨ divisible 3 s

theorem repair_codes :
    detectable (33,39) ∧ detectable (38,34) ∧
    ¬ detectable (1,6) ∧ ¬ detectable (12,1) ∧
    ¬ detectable (28,39) ∧ ¬ detectable (33,34) ∧
    ¬ detectable (5,3) := by
  simp [detectable, divisible]

/-- Two actual words give the invariant, even at an unknown later
    time on the free road. No claim about a later contact is made. -/
theorem detect_later {s a b : Slip} {n : Nat}
    (ha : advance n s = some a) (hb : move a = some b) :
    ((Occasion.word a % 2 = 0 ∧ Occasion.word b % 2 = 0) ∨
      (Occasion.word a % 3 = 0 ∧ Occasion.word b % 3 = 0)) ↔ detectable s := by
  rw [two_words hb, two_words hb, advance_divisible ha, advance_divisible ha]
  rfl

theorem repair_live :
    Live (33,39) ∧ Live (38,34) ∧ Live (1,6) ∧ Live (12,1) ∧
    Live (28,39) ∧ Live (33,34) ∧ Live (5,3) := by
  simp [Live]

theorem old_collisions :
    FiveAhead.alike (33,34) (21,34) ∧ FiveAhead.alike (28,39) (610,987) := by
  simp [FiveAhead.alike]

theorem receipt55_arrival :
    move (1,27) = some (28,27) ∧ move (28,27) = some (28,55) ∧
    GuestAt 55 (28,55) ∧ GuestAt 55 (34,55) ∧ GuestAt 55 (55,34) := by
  simp [move, GuestAt]

theorem receipt55_competition :
    complete .glider 55 (28,55) (34,55) = ⟨none,none,[(117,165)]⟩ ∧
    complete .glider 55 (34,55) (28,55) = ⟨none,none,[(117,165)]⟩ ∧
    complete .glider 55 (28,55) (55,34) = ⟨none,none,[(138,144)]⟩ ∧
    complete .glider 55 (55,34) (28,55) = ⟨none,none,[(138,144)]⟩ := by decide

theorem receipt55_codes :
    Live (117,165) ∧ Live (138,144) ∧
    divisible 3 (117,165) ∧ divisible 3 (138,144) ∧
    Live (1,27) ∧ ¬ divisible 3 (1,27) := by
  simp [Live, divisible]

theorem receipt55_later {s a b c : Slip} {n : Nat}
    (ha : advance n s = some a) (hb : move a = some b)
    (_hc : move b = some c) :
    (Occasion.word a % 3 = 0 ∧ Occasion.word b % 3 = 0) ↔ divisible 3 s :=
  (two_words hb).trans (advance_divisible ha)

theorem missed55_between (n : Nat) :
    (gaps (55,89) n).1 < (gaps (83,138) n).1 ∧
    (gaps (83,138) n).1 < (gaps (55,89) (n+1)).1 := by
  have h : below (55,89) (83,138) := by simp [below]
  have k : below (83,138) (grow (55,89)) := by simp [below,grow]
  rw [← gaps_next]
  exact ⟨(gaps_below h n).1,(gaps_below k n).1⟩

theorem missed13_repair_between (n : Nat) :
    (gaps (21,34) n).1 < (gaps (25,38) n).1 ∧
    (gaps (25,38) n).1 < (gaps (21,34) (n+1)).1 := by
  have h : below (21,34) (25,38) := by simp [below]
  have k : below (25,38) (grow (21,34)) := by simp [below,grow]
  rw [← gaps_next]
  exact ⟨(gaps_below h n).1,(gaps_below k n).1⟩

end Swirl.Appointment
