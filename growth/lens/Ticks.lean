import Flow

namespace Swirl.Watch
open Toromi Toromi.SuccessorBudget Set
noncomputable section

def tick : ℝ := 1/2^62
def count : ℕ := 2^44
def elapsed (i : ℕ) : ℝ := i*tick
def tolerance : ℝ := 1/2^126

theorem last : elapsed count = span := by norm_num [elapsed,count,tick,span,tau]

/-- A bit at each visit. Either reply is legal in the overlap. -/
def Allowed (answer : ℕ → Bool) (b level : ℝ) : Prop :=
  ∀ i ≤ count, (answer i = true → level ≤ gain b (elapsed i)) ∧
    (answer i = false → gain b (elapsed i) ≤ level + tolerance)

/-- A sufficient input contract. Compare the lower endpoint to the target
    using rationals alone. Producing the enclosures is a separate task. -/
theorem from_bounds (lower : ℕ → ℚ) (target : ℚ) (b : ℝ)
    (bounds : ∀ i ≤ count, gain b (elapsed i) ∈ Icc (lower i : ℝ) (lower i + tolerance)) :
    Allowed (fun i => decide (target ≤ lower i)) b (target : ℝ) := by
  intro i hi
  obtain ⟨lo,up⟩ := bounds i hi
  constructor
  · intro yes
    have test := of_decide_eq_true yes
    exact (show (target : ℝ) ≤ lower i by exact_mod_cast test).trans lo
  · intro no
    have test : lower i ≤ target := le_of_not_ge (of_decide_eq_false no)
    exact up.trans (add_le_add (by exact_mod_cast test) le_rfl)

def Called (answer : ℕ → Bool) (t : ℝ) : Prop :=
  ∃ i ≤ count, t = elapsed i ∧ answer i = true ∧ ∀ j < i, answer j = false

private theorem schedule {b mass level : ℝ} (w : Window b mass)
    (m : level ∈ Icc mark (2*mark)) {a : ℕ → Bool} (ok : Allowed a b level) :
    ∃ t, Called a t ∧ t ∈ Icc 0 span ∧ level ≤ gain b t ∧
      gain b (t-tick) ≤ level+tolerance ∧ 0 ≤ t-tick := by
  have clear : level + tolerance < 9/4*mark := by
    have upper := m.2
    norm_num [mark,tolerance,span,tau] at upper ⊢
    linarith only [upper]
  have endBit : a count = true := by
    by_contra! off
    have z := (ok count le_rfl).2 (by simpa using off)
    rw [last] at z
    exact clear.not_ge (w.more.trans z)
  have existsBit : ∃ i, a i = true := ⟨count,endBit⟩
  let i := Nat.find existsBit
  have yes : a i = true := Nat.find_spec existsBit
  have earlier (j) (hj : j < i) : a j = false := by
    simpa using (Nat.find_min existsBit hj)
  have endAt : i ≤ count := Nat.find_min' existsBit endBit
  have paid := (ok i endAt).1 yes
  have positive : 0 < i := by
    by_contra! z
    have low := (mark_pos.trans_le m.1).trans_le paid
    simp [Nat.eq_zero_of_le_zero z,elapsed,gain] at low
  have bound : elapsed i ≤ span := by
    rw [←last]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast endAt) (by norm_num [tick])
  have before : elapsed i-tick = elapsed (i-1) := by
    unfold elapsed
    rw [Nat.cast_sub positive,Nat.cast_one]
    ring
  have pre : i-1 < i := by omega
  refine ⟨elapsed i,⟨i,endAt,rfl,yes,earlier⟩,⟨by unfold elapsed tick; positivity,bound⟩,paid,?_,?_⟩
  · rw [before]
    exact (ok _ (pre.le.trans endAt)).2 (earlier _ pre)
  · rw [before]
    unfold elapsed tick
    positivity

/-- How far can we go after the last 'no'? The step itself uses a new
    certificate from that date, even at mass 64. -/
private theorem one_mark {b mass : ℝ} (w : Window b mass) (m0 : 0 < mass)
    (cap : span ≤ 1/(64*(2*mass)^2)) (big : span ≤ b) (endAt : b+2*span ≤ tau)
    {a : ℕ → Bool} (ok : Allowed a b mark) :
    ∃ h, Called a h ∧ h ∈ Icc 0 span ∧ mark ≤ gain b h ∧ gain b h < mark+1/2^124 := by
  obtain ⟨h,call,hh,lo,before,pos⟩ := schedule w ⟨le_rfl,by linarith only [mark_pos]⟩ ok
  have tick0 : 0 ≤ tick := by norm_num [tick]
  have prev : h-tick ∈ Icc 0 span := ⟨pos,(sub_le_self _ tick0).trans hh.2⟩
  have stop : b+(h-tick)+span ≤ tau := by linarith only [prev.2,endAt]
  have sub := window (w.next _ prev) (by positivity) (by linarith only [pos,big]) stop cap
  have step := maximum_gain sub stop ⟨tick0,by norm_num [tick,span,tau]⟩
  have disc : Real.exp (-17*tick) ≤ 1 := Real.exp_le_one_iff.mpr (by norm_num [tick])
  have upper := mul_le_mul_of_nonneg_left before (Real.exp_pos (-17*tick)).le
  have age := mul_le_mul_of_nonneg_right disc (show 0 ≤ mark+tolerance by
    exact add_nonneg mark_pos.le (by norm_num [tolerance]))
  have pay := join b (h-tick) tick
  rw [sub_add_cancel] at pay
  have price : tolerance + tick*(tau^4/6) < 1/(2:ℝ)^124 := by norm_num [tolerance,tick,tau]
  exact ⟨h,call,hh,lo,by linarith only [step,upper,age,pay,price]⟩

/-- An earlier full payment could not have fallen below two marks.
    Charge the intervening production against the decay of two marks only. -/
private theorem stays_paid {b r s : ℝ} (w : Window b 16) (hb : b ∈ Icc span (tau/2))
    (hr : r ∈ Icc 0 span) (paid : 2*mark ≤ gain b r) (rs : r ≤ s) (stop : s ≤ 2*span) :
    2*mark ≤ gain b s := by
  let x := s-r
  have x0 : 0 ≤ x := sub_nonneg.mpr rs
  have x2 : x ≤ 2*span := (sub_le_self _ hr.1).trans stop
  have p := w.next r hr
  have date : b+r+x ≤ CubicReference.endTime := by
    unfold CubicReference.endTime
    have up := hb.2
    have t := hr.2
    norm_num [span,duration,tau] at x2 up t ⊢
    linarith only [x2,up,t]
  have cap : x ≤ 1/(64*(2*(16:ℝ))^2) := x2.trans (by norm_num [span,tau])
  obtain ⟨life,result⟩ := NextHandoff.advance p.old p.signed p.date (by norm_num) x0 date cap
  have bonus := (result x ⟨x0,le_rfl⟩).2.heat_relative
  rw [CubicHandoff.same_history p.date x0 date life] at bonus
  have level : span ≤ b+r := by linarith only [hr.1,hb.1]
  have produced : 34*mark*x ≤ gain (b+r) x := by
    refine le_trans ?_ bonus
    obtain ⟨u,hu,e⟩ := exists_nonneg_add_of_le level
    rw [←e]
    norm_num [span,tau,mark]
    apply sub_nonneg.mp
    ring_nf
    positivity
  have pay := join b r x
  rw [show r+x = s by unfold x; ring] at pay
  have localPay := mul_le_mul_of_nonneg_left paid (Real.exp_pos (-17*x)).le
  have credit := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (-17*x)) mark_pos.le
  linarith only [produced,pay,localPay,credit]

/-- Eve keeps her copy. Dido starts her comparison on the first yes
    Alice hears. The two participants may make different calls throughout
    the tolerance band. No reading from a future date is needed. -/
theorem sampled {b : ℝ} (hb : b ∈ Icc span (tau/2))
    (alice eve : ℕ → Bool) (dido : ℝ → ℕ → Bool)
    (ao : Allowed alice b mark) (eo : Allowed eve b (2*mark))
    (reply : ∀ h, Called alice h → Allowed (dido h) (b+h) mark) :
    ∃ h k d, Called alice h ∧ Called (dido h) k ∧ Called eve d ∧
      h+k < d ∧ d ≤ span ∧ gain b (h+k) + 1/2^123 < 2*mark ∧
      PeriodicIVP.flow.value (PeriodicIVP.flow.value (DoubledShear.u b) h) k =
        DoubledShear.u (b+h+k) ∧ Ticket (b+h+k) 64 := by
  have small : b+3*span ≤ tau := by
    have up := hb.2
    norm_num [tau,span] at up ⊢
    linarith
  have p : Ticket b 16 := initial_ticket
    ⟨span_pos.le.trans hb.1,hb.2.trans (by norm_num [CubicReference.endTime,duration,tau])⟩
  have w := window p (by norm_num) hb.1 (by linarith only [span_pos,small])
    (by norm_num [span,tau])
  obtain ⟨h,ah,hh,_,high⟩ := one_mark w (by norm_num) (by norm_num [span,tau]) hb.1
    (by linarith only [span_pos,small]) ao
  have big : span ≤ b+h := by linarith only [hb.1,hh.1]
  have stop : b+h+span ≤ tau := by linarith only [span_pos,small,hh.2]
  have w' := window (w.next _ hh) (by norm_num) big stop (by norm_num [span,tau])
  obtain ⟨k,dk,hk,low',high'⟩ := one_mark w' (by norm_num) (by norm_num [span,tau]) big
    (by linarith only [small,hh.2]) (reply h ah)
  obtain ⟨d,ed,hd,full,_⟩ := schedule w ⟨by linarith only [mark_pos],le_rfl⟩ eo
  have gap : gain b (h+k) + 1/2^123 < 2*mark := by
    have disc := fade (cost w' stop hk low')
    have bound := mul_lt_mul_of_pos_left high (Real.exp_pos (-17*k))
    have lt := mul_lt_mul_of_pos_right disc
      (show 0 < mark+1/2^124 by have := mark_pos; positivity)
    rw [join]
    norm_num [mark,span,tau] at bound lt high' ⊢
    linarith only [bound,lt,high']
  refine ⟨h,k,d,ah,dk,ed,?_,hd.2,gap,?_,?_⟩
  · by_contra! early
    have over := stays_paid w hb hd full early (by linarith only [hh.2,hk.2])
    linarith only [over,gap]
  · rw [w.same h hh,w'.same k hk]
  · simpa only [show 2*(2*(16:ℝ)) = 64 by norm_num] using w'.next k hk

#print axioms from_bounds
#print axioms sampled
end
end Swirl.Watch
