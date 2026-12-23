import Swirl.TwoWords

/- Prediction: for any positive home, the repetition of the gap certifies
precisely what was received opposite the retained entry on the traveller.
No matched opening, signed angle, column label, or orientation is needed. -/
namespace Swirl.Reflection
open TwoWords

theorem receipt {a b p q x y z : Nat} (ha : 0 < a) (h : a < b)
    (hp : 0 < p) (hq : 0 < q)
    (hr : record (p,q) (a,b) false = some (x,y,z)) :
    (evenGaps x y z = true ↔ q = a) ∧
    (evenGaps x y z = true → y = x+x+p) := by
  simp (disch := omega) [record, deliver, move, h, join, Carry.turn, words] at hr
  split at hr <;> simp [evenGaps] at * <;> omega

/-- All possible positive matching receipts in a frame where the
first entry moves and transport preserves the pair. -/
theorem classify {a b p q x y z : Nat} (ha : 0 < a) (h : a < b)
    (hp : 0 < p) (hq : 0 < q) :
    (record (p,q) (a,b) false = some (x,y,z) ∧ evenGaps x y z = true) ↔
    (x = a+b ∧ y = x+x+p ∧ z = y+x+p ∧ q = a) := by
  simp (disch := omega) [record, deliver, move, h, join, Carry.turn, words, evenGaps]
  split <;> simp <;> omega

theorem sameDelivery {a b p q x y z : Nat} (ha : 0 < a) (h : a < b)
    (hp : 0 < p) (hq : 0 < q) (hr : record (p,q) (a,b) false = some (x,y,z))
    (hm : evenGaps x y z = true) :
    deliver (p,q) (a,b) false = some (y-x,x) := by
  obtain ⟨hx,hy,_,hq'⟩ := (classify ha h hp hq).mp ⟨hr,hm⟩
  simp [deliver, move, h, join, Carry.turn]
  omega

theorem receivedEither {s t : Slip} (hs : Live s) (ht : Positive t)
    (c : Bool) (x y z : Nat) (hr : record t s c = some (x,y,z)) :
    evenGaps x y z = true ↔
      (if s.1 < s.2 then (Carry.turn c t).2 = s.1
       else (Carry.turn c t).1 = s.2) := by
  rcases s with ⟨a,b⟩
  rcases t with ⟨p,q⟩
  simp only [Live,Positive] at hs ht
  by_cases h : a < b
  · cases c <;> simp (disch := omega) [record,deliver,move,h,join,Carry.turn,Carry.mirror,words] at hr <;>
      split at hr <;> simp [evenGaps,h,Carry.turn,Carry.mirror] at * <;> omega
  · have hba : b < a := by omega
    cases c <;> simp (disch := omega) [record,deliver,move,h,hba,join,Carry.turn,Carry.mirror,words] at hr <;>
      split at hr <;> simp [evenGaps,h,Carry.turn,Carry.mirror] at * <;> omega

/-- A successful equal-gap contact also determines the unordered
    actual delivery. This needs the genuine record premise. -/
theorem delivered_pair {s t : Slip} (hs : Live s) (ht : Positive t)
    (c : Bool) {x y z : Nat} (hr : record t s c = some (x,y,z))
    (hm : evenGaps x y z = true) :
    ∃ u v : Nat, deliver t s c = some (u,v) ∧
      min u v = x ∧ max u v = y-x ∧ x < y-x := by
  have matchCol := (receivedEither hs ht c x y z hr).mp hm
  rcases s with ⟨a,b⟩
  rcases t with ⟨p,q⟩
  simp only [Live,Positive] at hs ht
  by_cases h : a < b
  · cases c <;>
      simp [h,Carry.turn,Carry.mirror] at matchCol <;>
      simp (disch := omega) [record,deliver,move,h,join,Carry.turn,Carry.mirror,words,matchCol] at hr ⊢ <;>
      split at hr <;> simp at hr
    all_goals
      refine ⟨_,_,⟨rfl,rfl⟩,?_⟩
      simp
      omega
  · have hba : b < a := by omega
    cases c <;>
      simp [h,Carry.turn,Carry.mirror] at matchCol <;>
      simp (disch := omega) [record,deliver,move,h,hba,join,Carry.turn,Carry.mirror,words,matchCol] at hr ⊢ <;>
      split at hr <;> simp at hr
    all_goals
      refine ⟨_,_,⟨rfl,rfl⟩,?_⟩
      simp [Nat.add_comm]
      omega

/-- Actual custody of a returned successor is additional to the
    three words. Its two columns are the last two calls, up to exchange. -/
theorem delivered_successor {s t : Slip} (hs : Live s) (ht : Positive t)
    (c : Bool) {x y z : Nat} (hr : record t s c = some (x,y,z))
    (hm : evenGaps x y z = true) :
    ∃ d m n : Slip, deliver t s c = some d ∧ move d = some m ∧
      move m = some n ∧ (n = (y,z) ∨ n = (z,y)) := by
  obtain ⟨u,v,hd,hlo,hhi,hlt⟩ := delivered_pair hs ht c hr hm
  have gap : x+z = y+y := by simpa [evenGaps] using hm
  have hx : x = s.1+s.2 := by
    simp [record,hd] at hr
    cases e : Penny.listen (u,v) <;> simp [e] at hr
    omega
  have hpos : 0 < x := by
    unfold Live at hs
    omega
  by_cases h : u < v
  · rw [Nat.min_eq_left (by omega)] at hlo
    rw [Nat.max_eq_right (by omega)] at hhi
    have sum : u+v = y := by omega
    have next : y+v = z := by omega
    refine ⟨(u,v),(y,v),(y,z),hd,?_,?_,Or.inl rfl⟩
    · simp [move,h,sum]
    · have hn : v < y := by omega
      simp [move,show ¬ y < v by omega,hn,next]
  · have huv : v < u := by
      by_cases le : u ≤ v
      · have eq : u=v := by omega
        subst v
        simp at hlo hhi
        omega
      · omega
    rw [Nat.min_eq_right (by omega)] at hlo
    rw [Nat.max_eq_left (by omega)] at hhi
    have sum : u+v = y := by omega
    have next : u+y = z := by omega
    refine ⟨(u,v),(u,y),(z,y),hd,?_,?_,Or.inr rfl⟩
    · simp [move,h,huv,sum]
    · have hn : u < y := by omega
      simp [move,hn,next]

theorem signed_test (x y z : Nat) :
    evenGaps x y z = true ↔ (z : Int) = 2*(y : Int)-(x : Int) := by
  simp [evenGaps]
  omega

example : record (5,8) (5,8) false = some (13,34,52) := by decide
example : record (5,8) (5,8) true = some (13,34,55) := by decide
example : record (3,10) (10,12) false = some (22,47,72) := by decide
example : record (6,7) (10,12) false = some (22,47,75) := by decide
/-- Once we orient the traveller so the first column moves, all six
beginnings deliver the very same ordered pair. -/
theorem six {a b p q : Nat} (ha : 0 < a) (h : a < b)
    (hp : 0 < p) (hq : 0 < q) :
    record (p,q) (a,b) false = some (13,34,55) ↔
      1 ≤ a ∧ a ≤ 6 ∧ b = 13 - a ∧ p = 8 ∧ q = a ∧
      deliver (p,q) (a,b) false = some (21,13) := by
  have he : evenGaps 13 34 55 = true := by decide
  constructor
  · intro hr
    have h1 := (classify ha h hp hq).mp ⟨hr,he⟩
    have h2 := sameDelivery ha h hp hq hr he
    exact ⟨by omega, by omega, by omega, by omega, by omega, h2⟩
  · intro hc
    exact ((classify (x:=13) (y:=34) (z:=55) ha h hp hq).mpr (by omega)).1


/- Prediction. Reflection of accepted equally spaced calls cannot
   recover an independent point outside their affine lattice. -/

/-- Both the reflecting point and the reflected point must have
    already been supplied or constructed. All positions are signed. -/
inductive Closure (x y z : Int) : Int → Prop where
  | first : Closure x y z x
  | middle : Closure x y z y
  | last : Closure x y z z
  | reflect {a b : Int} : Closure x y z a → Closure x y z b →
      Closure x y z (2*b-a)

theorem lattice {x y z r : Int} (spacing : z = y+y-x)
    (h : Closure x y z r) : ∃ k : Int, r = x + k*(y-x) := by
  induction h with
  | first => exact ⟨0, by simp⟩
  | middle => exact ⟨1, by omega⟩
  | last => exact ⟨2, by omega⟩
  | reflect ha hb ia ib =>
    obtain ⟨i, rfl⟩ := ia
    obtain ⟨j, rfl⟩ := ib
    refine ⟨2*j-i, ?_⟩
    rw [Int.sub_mul, Int.mul_assoc]
    omega

theorem no_eight : ¬ Closure 13 34 55 8 := by
  intro h
  obtain ⟨k, hk⟩ := lattice (by decide) h
  omega

theorem no_eighty_nine : ¬ Closure 13 34 55 89 := by
  intro h
  obtain ⟨k, hk⟩ := lattice (by decide) h
  omega

/-- The other contribution is absent unless it coincides with the
    first call. Both calls and incoming contributions are positive. -/
theorem other_column {x p : Int} (hx : 0 < x) (hp : 0 < p) :
    Closure x (2*x+p) (3*x+2*p) p ↔ p = x := by
  constructor
  · intro h
    obtain ⟨k,hk⟩ := lattice (by omega) h
    have pos : 0 < x+p := by omega
    have eq : p = x+k*(x+p) := by simpa only [show 2*x+p-x = x+p by omega] using hk
    by_cases nonneg : 0 ≤ k
    · by_cases one : 1 ≤ k
      · have le := Int.mul_le_mul_of_nonneg_right one (Int.le_of_lt pos)
        omega
      · have : k=0 := by omega
        subst k
        simp at eq
        exact eq
    · have le := Int.mul_le_mul_of_nonneg_right (show k ≤ -1 by omega) (Int.le_of_lt pos)
      omega
  · rintro rfl
    exact .first

/-- Even the sum of the final two calls can never be constructed
    by point reflection on the three positive receipt marks. -/
theorem next_not_closure {x p : Int} (hx : 0 < x) (hp : 0 < p) :
    ¬ Closure x (2*x+p) (3*x+2*p) ((2*x+p)+(3*x+2*p)) := by
  intro h
  obtain ⟨k,hk⟩ := lattice (by omega) h
  have pos : 0 ≤ x+p := by omega
  have eq : 5*x+3*p = x+k*(x+p) := by
    rw [show 2*x+p-x = x+p by omega] at hk
    omega
  by_cases low : k ≤ 3
  · have le := Int.mul_le_mul_of_nonneg_right low pos
    omega
  · have le := Int.mul_le_mul_of_nonneg_right (show 4 ≤ k by omega) pos
    omega

/-- A zero reference is a genuine extra point. The first reflection
    yields the negative contribution; the second changes its sign. -/
theorem zero_reference (x p : Int) :
    2*0 - (2*x-(2*x+p)) = p := by omega

end Swirl.Reflection
