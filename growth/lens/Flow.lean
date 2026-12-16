import Toromi.NextHandoff

/- One launch. A cosine starts the watch. Two people take turns watching
   the same sine. A third keeps the comparison from the start. -/
namespace Swirl.Watch
open Toromi Toromi.Sobolev Toromi.SuccessorProcedure Toromi.SuccessorBudget
open Toromi.CubicReference Toromi.SignedObservable Toromi.ThirdInput Set
noncomputable section

def span := tau / 8
def bell := (tau/2)^4 / 256
def mark := span^5 / 16

def First (f : ℝ → ℝ) (level t : ℝ) : Prop :=
  0 < t ∧ f t = level ∧ ∀ r ∈ Ico 0 t, f r < level

/-- Continuous comparison is a permission. No monotonicity assumption. -/
private theorem first_hit {f : ℝ → ℝ} {level d : ℝ} (d0 : 0 ≤ d)
    (c : ContinuousOn f (Icc 0 d)) (start : f 0 < level) (stop : level ≤ f d) :
    ∃ t, First f level t ∧ t ≤ d := by
  have compact : IsCompact (Icc 0 d ∩ f ⁻¹' {level}) :=
    isCompact_Icc.of_isClosed_subset
      (c.preimage_isClosed_of_isClosed isClosed_Icc isClosed_singleton) inter_subset_left
  obtain ⟨s, inside, eq⟩ := intermediate_value_Icc d0 c (show level ∈ Icc (f 0) (f d) from
    ⟨start.le,stop⟩)
  obtain ⟨t, ⟨ht, hit⟩, first⟩ := compact.exists_isLeast ⟨s,inside,eq⟩
  change f t = level at hit
  refine ⟨t, ⟨lt_of_le_of_ne ht.1 (fun h => start.ne (h.symm ▸ hit)),hit,?_⟩,ht.2⟩
  intro r hr
  by_contra! high
  have sub : Icc 0 r ⊆ Icc 0 d := Icc_subset_Icc_right (hr.2.le.trans ht.2)
  obtain ⟨x,hx,hf⟩ := intermediate_value_Icc hr.1 (c.mono sub)
    (show level ∈ Icc (f 0) (f r) from ⟨start.le,high⟩)
  exact hr.2.not_ge ((first (show x ∈ Icc 0 d ∩ f ⁻¹' {level} from ⟨sub hx,hf⟩)).trans hx.2)

private theorem mode_continuous (v : State) (key : Sobolev.Lattice) (test : CVec)
    {h : ℝ} (h0 : 0 ≤ h) (life : before (PeriodicIVP.flow.limit v) h) :
    ContinuousOn (fun r => quadrature test ((PeriodicIVP.flow.value v r).val key)) (Icc 0 h) := by
  let ev := (lp.evalCLM ℝ (fun _ : Sobolev.Lattice => CVec) 2 key).comp PeriodicL2.unweight
  have c := ((quadrature test).comp ev).continuous.comp_continuousOn
    (PeriodicIVP.flow.continuous3 v h h0 life)
  exact c.congr (fun t _ => congrArg (quadrature test)
    (PeriodicL2.unweight_modes (E := hilbert3 (PeriodicIVP.flow.value v t))
      (PeriodicIVP.flow.value v t).property.1.1 (fun _ => rfl) _).symm)

def cosine (t : ℝ) := CubicClock.measured (DoubledShear.u t)
def sine (t : ℝ) := NextReceiver.Y ((DoubledShear.u t).val NextReceiver.m)
def gain (b h : ℝ) := sine (b+h) - Real.exp (-17*h) * sine b

structure Ticket (t mass : ℝ) : Prop where
  date : 0 ≤ t
  old : CubicHandoff.Enclosure t mass (DoubledShear.u t)
  signed : NextHandoff.LowerReceipt t (DoubledShear.u t)
  ceiling : NextReceiver.weakPair (NextData.signedW true) (DoubledShear.u t).val ≤
    (NextData.beta true : ℝ)*t^4 + 642*t^5

theorem initial_ticket {b : ℝ} (hb : b ∈ Icc 0 endTime) : Ticket b 16 := by
  have orig := NextHandoff.original hb
  exact ⟨hb.1,orig.old,orig.receipt,sub_le_iff_le_add'.mp (abs_le.mp (orig.bands true)).2⟩

theorem start_watch :
    ∃ b, First cosine bell b ∧ span < b ∧ b ≤ tau/2 ∧ Ticket b 16 := by
  have h0 : 0 ≤ tau/2 := by norm_num [tau]
  have stop : tau/2 ≤ endTime := by norm_num [endTime,duration,tau]
  have c : ContinuousOn cosine (Icc 0 (tau/2)) :=
    mode_continuous SameSolution.original n direction h0 (CubicFlow.original_life stop)
  have low : cosine 0 < bell := by
    have u := (NextHandoff.original (t:=0) ⟨le_rfl,h0.trans stop⟩).old.signed.2
    exact u.trans_lt (by norm_num [bell,tau])
  have high : bell ≤ cosine (tau/2) := (NextHandoff.original ⟨h0,stop⟩).old.signed.1
  obtain ⟨b, hit, hb⟩ := first_hit h0 c low high
  have orig := initial_ticket ⟨hit.1.le,hb.trans stop⟩
  refine ⟨b,hit,?_,hb,orig⟩
  by_contra! early
  have max := pow_le_pow_left₀ hit.1.le early 4
  have high' : bell ≤ 3*b^4/32 := hit.2.1 ▸ orig.old.signed.2
  norm_num [span,bell,tau] at max high'
  linarith

theorem span_pos : 0 < span := by norm_num [span,tau]
theorem mark_pos : 0 < mark := by norm_num [mark,span,tau]

/-- The upper half of the extra comparison lets us price a stop. -/
private theorem speed_limit {b mass : ℝ} (p : Ticket b mass) (bt : b ≤ tau) :
    NextReceiver.rate (DoubledShear.u b).val ≤ tau^4/6 := by
  have ht : b ∈ Icc 0 endTime :=
    ⟨p.date,bt.trans (by norm_num [endTime,duration,tau])⟩
  have cmp := (abs_le.mp (NextReceiver.error _ ht p.signed.tube)).2
  have w := p.ceiling
  have read : NextReceiver.linear (DoubledShear.u b).val =
      NextReceiver.weakPair (NextData.signedW true) (DoubledShear.u b).val :=
    NextReceiver.signed_linear true _ (DoubledShear.u b).property.1 (DoubledShear.u b).property.2
  rw [←read, show (NextData.beta true : ℝ) = 1151/16128 by norm_num [NextData.beta]] at w
  have four := pow_le_pow_left₀ p.date bt 4
  have five := pow_le_pow_left₀ p.date bt 5
  norm_num [tau] at four five ⊢
  linarith only [four,five,cmp,w,(abs_le.mp (NextReceiver.f_error ht)).2]

/-- Pay for each restart. Keep its dates, both comparisons and the new mass
    ceiling. Identify the restarted state with the original state at every cut. -/
structure Window (b mass : ℝ) : Prop where
  alive : before (PeriodicIVP.flow.limit (DoubledShear.u b)) span
  same : ∀ r ∈ Icc 0 span,
    PeriodicIVP.flow.value (DoubledShear.u b) r = DoubledShear.u (b+r)
  next : ∀ r ∈ Icc 0 span, Ticket (b+r) (2*mass)
  cont : ContinuousOn (gain b) (Icc 0 span)
  more : 9/4*mark ≤ gain b span

theorem Window.enough {b mass : ℝ} (w : Window b mass) : 2*mark ≤ gain b span :=
  le_trans (by linarith only [mark_pos]) w.more

theorem window {b mass : ℝ} (p : Ticket b mass) (m0 : 0 < mass)
    (long : span ≤ b) (stop : b+span ≤ tau) (cap : span ≤ 1/(64*mass^2)) : Window b mass := by
  have h0 := span_pos.le
  have bound := stop.trans (show tau ≤ endTime by norm_num [endTime,duration,tau])
  obtain ⟨alive,out⟩ := NextHandoff.advance p.old p.signed p.date m0 h0 bound cap
  have same (r) (hr : r ∈ Icc 0 span) :=
    CubicHandoff.same_history p.date hr.1 ((add_le_add le_rfl hr.2).trans bound)
      (fun i hi => hr.2.trans_lt (alive i hi))
  refine ⟨alive,same,?_,?_,?_⟩
  · intro r hr
    have upper := (NextReceiver.advance_comparison _ true p.date hr.1
      ((add_le_add le_rfl hr.2).trans bound)
      (fun i hi => hr.2.trans_lt (alive i hi)) p.signed.tube).2 p.ceiling
    have old := (out r hr).1
    have extra := (out r hr).2.receipt
    rw [same r hr] at old extra upper
    exact ⟨add_nonneg p.date hr.1,old,extra,upper⟩
  · have cs : ContinuousOn (fun r => sine (b+r)) (Icc 0 span) := by
      apply (mode_continuous _ NextReceiver.m NextReceiver.test h0 alive).congr
      intro r hr
      dsimp only
      rw [same r hr]
      rfl
    exact cs.sub (show Continuous (fun r : ℝ => Real.exp (-17*r)*sine b) by fun_prop).continuousOn
  · have pay := (out span ⟨h0,le_rfl⟩).2.heat_relative
    rw [same span ⟨h0, le_rfl⟩] at pay
    refine le_trans ?_ pay
    obtain ⟨x,hx,hb⟩ := exists_nonneg_add_of_le long
    rw [←hb]
    unfold mark
    apply sub_nonneg.mp
    ring_nf
    positivity
open MeasureTheory

/-- The full nonlinear input has a ceiling. Integrate with the opposite
    test direction to bound the gain in terms of elapsed time. -/
theorem maximum_gain {b mass h : ℝ} (w : Window b mass) (stop : b+span ≤ tau)
    (hs : h ∈ Icc 0 span) : gain b h ≤ h * (tau^4/6) := by
  let v := DoubledShear.u b
  let limit := tau^4/6
  have life : before (PeriodicIVP.flow.limit v) h := fun i hi => hs.2.trans_lt (w.alive i hi)
  have neg (z : CVec) : quadrature (-NextReceiver.test) z = -NextReceiver.Y z := by
    change (inner ℂ (-NextReceiver.test) z).re = -(inner ℂ NextReceiver.test z).re
    simp
  have c : Continuous (fun r : ℝ => Real.exp (-(h-r)*17) * -limit) := by fun_prop
  have cmp := duhamel_lower v NextReceiver.m (-NextReceiver.test) (start := 0)
    (by norm_num) hs.1 (by simpa using life) (fun _ => -limit)
    (by simpa only [NextReceiver.frequency] using c.intervalIntegrable 0 h) (fun r hr => by
      have short : r ∈ Icc 0 span := ⟨hr.1,hr.2.trans hs.2⟩
      simp only [zero_add,neg,v,w.same r short,neg_le_neg_iff]
      exact speed_limit (w.next r short) ((add_le_add le_rfl short.2).trans stop))
  simp only [neg,zero_add,PeriodicIVP.flow.initial,NextReceiver.frequency, v,
    w.same h hs,show -h*17 = -17*h by ring] at cmp
  have lo : (∫ _ : ℝ in (0:ℝ)..h, -limit) ≤
      ∫ r in (0:ℝ)..h, Real.exp (-(h-r)*17) * -limit := by
    apply intervalIntegral.integral_mono_on hs.1 intervalIntegrable_const (c.intervalIntegrable ..)
    intro r hr
    have u : Real.exp (-(h-r)*17) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith only [hr.2])
    simpa using mul_le_mul_of_nonpos_right u (show -limit ≤ 0 by dsimp [limit]; simp; positivity)
  rw [intervalIntegral.integral_const,sub_zero,smul_eq_mul] at lo
  change gain b h ≤ h * limit
  unfold gain sine
  linarith only [lo.trans cmp]

theorem cost {b mass h : ℝ} (w : Window b mass) (stop : b+span ≤ tau)
    (hs : h ∈ Icc 0 span) (heard : mark ≤ gain b h) : 6 / (2:ℝ)^34 ≤ h := by
  have price := heard.trans (maximum_gain w stop hs)
  norm_num [mark,span,tau] at price ⊢
  linarith

/-- Move the earlier gain to the later date before adding. -/
theorem join (b h k : ℝ) :
    gain b (h+k) = Real.exp (-17*k) * gain b h + gain (b+h) k := by
  unfold gain
  rw [←add_assoc,show -17*(h+k) = -17*k + -17*h by ring,Real.exp_add]
  ring

theorem read_second {b h k : ℝ} (one : gain b h = mark) (two : gain (b+h) k = mark) :
    -Real.log ((gain b (h+k) - mark) / mark) / 17 = k := by
  rw [join,one,two,add_sub_cancel_right,mul_div_cancel_right₀ _ mark_pos.ne',Real.log_exp]
  ring

theorem fade {k : ℝ} (paid : 6 / (2:ℝ)^34 ≤ k) :
    Real.exp (-17*k) < 1 - 1/(2:ℝ)^28 := by
  rw [neg_mul,Real.exp_neg,inv_lt_comm₀ (Real.exp_pos _) (by norm_num)]
  refine lt_of_lt_of_le ?_ (Real.add_one_le_exp _)
  norm_num at paid ⊢
  linarith only [paid]

private theorem shortfall {b h k : ℝ} (a : First (gain b) mark h)
    (c : First (gain (b+h)) mark k) (paid : 6 / (2:ℝ)^34 ≤ k) :
    gain b (h+k) + 1 / (2:ℝ)^122 < 2*mark := by
  rw [join,a.2.1,c.2.1]
  have lt := mul_lt_mul_of_pos_right (fade paid) mark_pos
  norm_num [mark,span,tau] at lt ⊢
  linarith only [lt]

/-- The missed amount at the handoff would not by itself rule out an
    earlier payment in full. Check all earlier dates as well. -/
private theorem order {b h k d : ℝ} (a : First (gain b) mark h)
    (c : First (gain (b+h)) mark k) (full : First (gain b) (2*mark) d)
    (short : gain b (h+k) + 1 / (2:ℝ)^122 < 2*mark) : h+k < d := by
  by_contra! early
  rcases eq_or_lt_of_le early with e|lt
  · rw [←e,full.2.1] at short
    norm_num at short
  rcases lt_or_ge d h with hd|hd
  · linarith only [a.2.2 d ⟨full.1.le,hd⟩,full.2.1,mark_pos]
  have late := c.2.2 (d-h) ⟨sub_nonneg.mpr hd,by linarith only [lt]⟩
  have total := join b h (d-h)
  rw [add_sub_cancel,a.2.1,full.2.1] at total
  have disc : Real.exp (-17*(d-h)) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith only [hd])
  linarith only [late,total,mul_le_mul_of_nonneg_right disc mark_pos.le]

/-- A single history. No new start is prepared at the first sine mark.
    Even the second worker receives a certificate she can pass on. -/
theorem two_turns :
    ∃ b h k d, First cosine bell b ∧ b ∈ Ioc span (tau/2) ∧
      First (gain b) mark h ∧ First (gain (b+h)) mark k ∧ First (gain b) (2*mark) d ∧
      h+k < d ∧ d ≤ span ∧
      gain b (h+k) + 1 / (2:ℝ)^122 < 2*mark ∧
      PeriodicIVP.flow.value (PeriodicIVP.flow.value (DoubledShear.u b) h) k =
        DoubledShear.u (b+h+k) ∧ Ticket (b+h+k) 64 := by
  obtain ⟨b,start,long,hb,p⟩ := start_watch
  have zero (t) : gain t 0 = 0 := by simp [gain]
  have t0 : 0 < tau := by norm_num [tau]
  have stop : b+span ≤ tau := by unfold span; linarith only [hb,t0]
  have w := window p (by norm_num) long.le stop (by norm_num [span,tau])
  obtain ⟨h,a,hh⟩ := first_hit span_pos.le w.cont ((zero b).trans_lt mark_pos)
    (le_trans (by linarith only [mark_pos] : mark ≤ 2*mark) w.enough)
  obtain ⟨d,full,hd⟩ := first_hit span_pos.le w.cont
    ((zero b).trans_lt (by linarith only [mark_pos])) w.enough
  have eh : h ∈ Icc 0 span := ⟨a.1.le,hh⟩
  have p' := w.next h eh
  have stop' : b+h+span ≤ tau := by
    unfold span at hh ⊢
    linarith only [hb,hh,t0]
  have w' := window p' (by norm_num) (by linarith only [long,a.1]) stop'
    (by norm_num [span,tau])
  obtain ⟨k,c,hk⟩ := first_hit span_pos.le w'.cont ((zero (b+h)).trans_lt mark_pos)
    (le_trans (by linarith only [mark_pos] : mark ≤ 2*mark) w'.enough)
  have ek : k ∈ Icc 0 span := ⟨c.1.le,hk⟩
  have gap := shortfall a c (cost w' stop' ek c.2.1.ge)
  refine ⟨b,h,k,d,start,⟨long,hb⟩,a,c,full,order a c full gap,hd,gap,?_,?_⟩
  · rw [w.same h eh,w'.same k ek]
  · simpa only [show 2*(2*(16:ℝ)) = 64 by norm_num] using w'.next k ek

#print axioms two_turns
#print axioms read_second
end
end Swirl.Watch
