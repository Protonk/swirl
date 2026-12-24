import Swirl.Room

namespace Swirl.Side
open Room

/- Prediction. Same written side and different words guarantee a live
   join in either centre order. A continuing live visitor can miss
   at most three consecutive presentations. -/

def seats (same : Bool) (resident visitor : Nat) : Bool :=
  same && decide (resident ≠ visitor)

def writtenLeft (s : Slip) : Bool := decide (s.2 < s.1)

def accepts (r t : Slip) : Bool :=
  seats (writtenLeft r == writtenLeft t) (high r) (high t)

theorem safe {r t : Slip} (hr : GuestAt (high r) r)
    (ht : GuestAt (high t) t) (h : accepts r t = true) :
    Ready r t ∨ Ready t r := by
  have liveR := guestAt_live hr
  have liveT := guestAt_live ht
  have diff : high r ≠ high t := by
    simp [accepts,seats] at h
    exact h.2
  have joined : Live (join r t) := by
    rcases r with ⟨a,b⟩
    rcases t with ⟨c,d⟩
    simp only [Live] at liveR liveT ⊢
    simp [accepts,seats,writtenLeft] at h
    simp [join]
    by_cases hab : b < a <;> by_cases hcd : d < c <;>
      simp [hab,hcd] at h <;> omega
  by_cases less : high r < high t
  · exact Or.inl ⟨hr,ht,less,joined⟩
  · right
    have swapped : join t r = join r t := by
      simp [join,Nat.add_comm]
    exact ⟨ht,hr,by omega,by rw [swapped]; exact joined⟩

/-- Each unguarded move flips the side of the larger entry, raises
    that entry strictly and leaves a live paper. -/
theorem advance {s : Slip} (hs : Live s) :
    ∃ t, move s = some t ∧ Live t ∧
      writtenLeft t = !writtenLeft s ∧ high s < high t := by
  rcases s with ⟨a,b⟩
  simp only [Live] at hs
  by_cases lt : a < b
  · refine ⟨(a+b,b),by simp [move,lt],?_⟩
    simp [Live,writtenLeft,high,show ¬b<a by omega,
      show b < a+b by omega] <;> omega
  · have gt : b < a := by omega
    refine ⟨(a,a+b),by simp [move,lt,gt],?_⟩
    simp [Live,writtenLeft,high,gt,show ¬a+b<a by omega] <;> omega

/-- Four consecutive presentations contain two different words
    written on the required side. -/
theorem one_of_four {r a b c d : Slip}
    (ab : writtenLeft b = !writtenLeft a)
    (bc : writtenLeft c = !writtenLeft b)
    (cd : writtenLeft d = !writtenLeft c)
    (h1 : high a < high b) (h2 : high b < high c) (h3 : high c < high d) :
    accepts r a = true ∨ accepts r b = true ∨
      accepts r c = true ∨ accepts r d = true := by
  cases hR : writtenLeft r <;> cases hA : writtenLeft a <;>
    simp_all [accepts,seats] <;> omega

/-- Misses and deposits are actual moves. The natural number is
    only an investigator's account, never a desk input. -/
inductive Offers (r : Slip) : Slip → Slip → Nat → Prop where
  | seat {s t} : move s = some t → accepts r t = true → Offers r s t 1
  | miss {s t u n} : move s = some t → accepts r t = false →
      Offers r t u n → Offers r s u (n+1)

theorem progress (r s : Slip) (hs : Live s) :
    ∃ t n, Offers r s t n ∧ 1 ≤ n ∧ n ≤ 4 ∧
      GuestAt (high t) t ∧ accepts r t = true := by
  obtain ⟨a,ma,la,_,_⟩ := advance hs
  obtain ⟨b,mb,lb,ab,h1⟩ := advance la
  obtain ⟨c,mc,lc,bc,h2⟩ := advance lb
  obtain ⟨d,md,ld,cd,h3⟩ := advance lc
  have someHit := one_of_four (r:=r) ab bc cd h1 h2 h3
  cases ha : accepts r a
  · cases hb : accepts r b
    · cases hc : accepts r c
      · have hd : accepts r d = true := by
          simpa [ha,hb,hc] using someHit
        exact ⟨d,4,.miss ma ha (.miss mb hb (.miss mc hc (.seat md hd))),
          by decide,by decide,positive_move_guest lc.1 lc.2.1 md,hd⟩
      · exact ⟨c,3,.miss ma ha (.miss mb hb (.seat mc hc)),by decide,by decide,
          positive_move_guest lb.1 lb.2.1 mc,hc⟩
    · exact ⟨b,2,.miss ma ha (.seat mb hb),by decide,by decide,
        positive_move_guest la.1 la.2.1 mb,hb⟩
  · exact ⟨a,1,.seat ma ha,by decide,by decide,positive_move_guest hs.1 hs.2.1 ma,ha⟩

/-- The bound is sharp even with a resident that is an actual
    postmove paper: the second offer writes the resident's own word. -/
theorem needs_four :
    Offers (3,5) (1,2) (8,13) 4 := by
  exact .miss (t:=(3,2)) (by decide) (by decide)
    (.miss (t:=(3,5)) (by decide) (by decide)
      (.miss (t:=(8,5)) (by decide) (by decide)
        (.seat (by decide) (by decide))))

theorem progress_ready {r s : Slip} (hr : GuestAt (high r) r) (hs : Live s) :
    ∃ t n, Offers r s t n ∧ 1 ≤ n ∧ n ≤ 4 ∧ (Ready r t ∨ Ready t r) := by
  obtain ⟨t,n,p,lo,hi,ht,ok⟩ := progress r s hs
  exact ⟨t,n,p,lo,hi,safe hr ht ok⟩

theorem no_side_test :
    high (13,8) ≠ high (9,14) ∧ ¬ Live (join (13,8) (9,14)) := by simp [high,Live,join]

theorem no_distinct_test :
    writtenLeft (13,8) = writtenLeft (13,7) ∧ high (13,8) = high (13,7) := by decide

/-- For a gate whose complete input is the agreement bit and the
    equality bit, every other cell has a genuine postmove counterexample. -/
theorem minimal (policy : Bool → Bool → Bool)
    (sound : ∀ r t : Slip, GuestAt (high r) r → GuestAt (high t) t →
      policy (writtenLeft r == writtenLeft t) (decide (high r = high t)) = true →
        Ready r t ∨ Ready t r) :
    ∀ same equal : Bool, policy same equal = true → same && !equal = true := by
  have hr : GuestAt (high (13,8)) (13,8) :=
    positive_move_guest (s:=(5,8)) (by decide) (by decide) (by decide)
  have ht : GuestAt (high (9,14)) (9,14) :=
    positive_move_guest (s:=(9,5)) (by decide) (by decide) (by decide)
  have opposite : GuestAt (high (8,13)) (8,13) :=
    positive_move_guest (s:=(8,5)) (by decide) (by decide) (by decide)
  have equalSide : GuestAt (high (13,7)) (13,7) :=
    positive_move_guest (s:=(6,7)) (by decide) (by decide) (by decide)
  intro same equal h
  cases same <;> cases equal
  · have bad := sound (13,8) (9,14) hr ht (by simpa [writtenLeft,high] using h)
    simp [Ready,high,join,Live] at bad
  · have bad := sound (13,8) (8,13) hr opposite (by simpa [writtenLeft,high] using h)
    simp [Ready,high] at bad
  · decide
  · have bad := sound (13,8) (13,7) hr equalSide (by simpa [writtenLeft,high] using h)
    simp [Ready,high] at bad

/-- Between every-other-move observations a visitor returns to the
    very same written side; a missed side can remain missed. -/
inductive EvenMoves : Slip → Slip → Nat → Prop where
  | stop (s : Slip) : EvenMoves s s 0
  | more {s t u v n} : move s = some t → move t = some u →
      EvenMoves u v n → EvenMoves s v (n+1)

theorem move_flips {s t : Slip} (hs : Live s) (m : move s = some t) :
    Live t ∧ writtenLeft t = !writtenLeft s := by
  obtain ⟨u,mu,hu,side,_⟩ := advance hs
  rw [m] at mu
  simp at mu
  subst u
  exact ⟨hu,side⟩

theorem even_side {s t : Slip} {n : Nat} (hs : Live s)
    (run : EvenMoves s t n) : Live t ∧ writtenLeft t = writtenLeft s := by
  induction run with
  | stop => exact ⟨hs,rfl⟩
  | more m1 m2 _ ih =>
    have ⟨l1,h1⟩ := move_flips hs m1
    have ⟨l2,h2⟩ := move_flips l1 m2
    obtain ⟨live,side⟩ := ih l2
    exact ⟨live,by simp [side,h2,h1]⟩

theorem even_misses {r s t : Slip} {n : Nat} (hs : Live s)
    (bad : writtenLeft s ≠ writtenLeft r) (run : EvenMoves s t n) :
    accepts r t = false := by
  have side := (even_side hs run).2
  simp [accepts,seats,side]
  cases hR : writtenLeft r <;> cases hS : writtenLeft s <;>
    simp_all

theorem even_can_continue {s : Slip} (hs : Live s) (n : Nat) :
    ∃ t, EvenMoves s t n := by
  induction n generalizing s with
  | zero => exact ⟨s,.stop _⟩
  | succ n ih =>
    obtain ⟨a,ma,la,_,_⟩ := advance hs
    obtain ⟨b,mb,lb,_,_⟩ := advance la
    obtain ⟨t,run⟩ := ih lb
    exact ⟨t,.more ma mb run⟩

end Swirl.Side
