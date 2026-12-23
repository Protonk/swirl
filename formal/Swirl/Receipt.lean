import Swirl.ThreeHands

namespace Swirl.Receipt

/- Prediction: retaining the actual successor slip in the pending first
   receipt makes spending that receipt necessary for the second move.
   Arbitrary interleavings preserve an accepted prefix of each hand's
   two marks. Three fresh zeros then rule out either J without a fourth
   arrival; removing the retention permits a false early verdict. -/

def mark (s : Slip) : Bool := (s.1 + s.2) % 2 == 1

/-- The ordinary move of the hold-on-threes game, returning its mark. -/
def ordinary (s : Slip) : Option (Bool × Slip) :=
  if min s.1 s.2 % 3 = 0 then none
  else (move s).map fun t => (mark s, t)

/-- A pending receipt holds the actual resulting slip. Until the first
    occurrence is taken, its successor cannot make the second move.
    At the last use the resulting slip is still retained. -/
inductive Hand where
  | readyFirst (slip : Slip)
  | firstPending (mark : Bool) (slip : Slip)
  | readySecond (slip : Slip)
  | secondPending (mark : Bool) (slip : Slip)
  | finished (slip : Slip)
  deriving DecidableEq, Repr

def Hand.produce : Hand → Option Hand
  | .readyFirst s => (ordinary s).map fun (b,t) => .firstPending b t
  | .readySecond s => (ordinary s).map fun (b,t) => .secondPending b t
  | _ => none

/-- Spending an occurrence emits only its bit. The first use restores
    the still-covered successor to its own hand. No spent mark remains. -/
def Hand.useReceipt : Hand → Option (Bool × Hand)
  | .firstPending b s => some (b,.readySecond s)
  | .secondPending b s => some (b,.finished s)
  | _ => none

/-- Used occurrences, available only to the investigator's account. -/
def Hand.used : Hand → Nat
  | .readyFirst _ | .firstPending _ _ => 0
  | .readySecond _ | .secondPending _ _ => 1
  | .finished _ => 2

theorem used_le_two (h : Hand) : h.used ≤ 2 := by
  cases h <;> simp [Hand.used]

/-- The local steps use the actual executable operations. Production
    is silent at the receiving mailbox. -/
inductive LocalStep : Hand → Option Bool → Hand → Prop where
  | produce {before after : Hand}
      (h : before.produce = some after) : LocalStep before none after
  | useReceipt {before after : Hand} {b : Bool}
      (h : before.useReceipt = some (b,after)) : LocalStep before (some b) after

abbrev World := Hand × Hand

/-- Either contact may act when locally enabled. The reader gets only
    the optional mark, never the branch name or the hidden state. -/
inductive Step : World → Option Bool → World → Prop where
  | left {before after other : Hand} {o : Option Bool}
      (h : LocalStep before o after) : Step (before,other) o (after,other)
  | right {before after other : Hand} {o : Option Bool}
      (h : LocalStep before o after) : Step (other,before) o (other,after)

/-- Arbitrary finite prefixes, with no fairness or arrival promise. -/
inductive Runs (start : World) : World → List Bool → Prop where
  | initial : Runs start start []
  | next {before after : World} {tape : List Bool} {o : Option Bool}
      (past : Runs start before tape) (step : Step before o after) :
      Runs start after (tape ++ o.toList)

/-- A proof-side account of two actual successful moves. These
    preparations and their receipts are never supplied to the reader. -/
structure Route where
  opening : Slip
  middle : Slip
  final : Slip
  first : Bool
  second : Bool
  first_ok : ordinary opening = some (first,middle)
  second_ok : ordinary middle = some (second,final)

inductive Matches (r : Route) : Hand → Prop where
  | readyFirst : Matches r (.readyFirst r.opening)
  | firstPending : Matches r (.firstPending r.first r.middle)
  | readySecond : Matches r (.readySecond r.middle)
  | secondPending : Matches r (.secondPending r.second r.final)
  | finished : Matches r (.finished r.final)

def bit (b : Bool) : Nat := if b then 1 else 0

def ones : List Bool → Nat
  | [] => 0
  | b :: rest => bit b + ones rest

theorem ones_append (a b : List Bool) : ones (a ++ b) = ones a + ones b := by
  induction a with
  | nil => simp [ones]
  | cons x a ih => simp [ones, ih, Nat.add_assoc]

def Route.usedOnes (r : Route) : Hand → Nat
  | .readyFirst _ | .firstPending _ _ => 0
  | .readySecond _ | .secondPending _ _ => bit r.first
  | .finished _ => bit r.first + bit r.second

theorem used_ones_bound (r : Route) (h : Hand) :
    r.usedOnes h ≤ bit r.first + bit r.second := by
  cases h <;> simp [Route.usedOnes]

theorem first_used (r : Route) (h : Hand) (hu : 0 < h.used) :
    bit r.first ≤ r.usedOnes h := by
  cases h <;> simp_all [Hand.used, Route.usedOnes]

theorem both_used (r : Route) (h : Hand) (hu : h.used = 2) :
    r.usedOnes h = bit r.first + bit r.second := by
  cases h <;> simp_all [Hand.used, Route.usedOnes]

/-- Every local step extends the accepted prefix by exactly its actual
    consumed occurrence. A silent production adds no accepted mark. -/
theorem local_account (r : Route) {before after : Hand} {o : Option Bool}
    (hm : Matches r before) (hs : LocalStep before o after) :
    Matches r after ∧ after.used = before.used + o.toList.length ∧
      r.usedOnes after = r.usedOnes before + ones o.toList := by
  cases hm <;> cases hs <;>
    simp [Hand.produce, Hand.useReceipt, r.first_ok, r.second_ok] at *
  all_goals
    try cases ‹_ ∧ _›
    subst_vars
    constructor
    · first | exact Matches.firstPending | exact Matches.readySecond |
        exact Matches.secondPending | exact Matches.finished
    · simp [Hand.used, Route.usedOnes, ones]

def start (l r : Route) : World := (.readyFirst l.opening, .readyFirst r.opening)

structure Account (l r : Route) (state : World) (tape : List Bool) : Prop where
  left : Matches l state.1
  right : Matches r state.2
  length_eq : tape.length = state.1.used + state.2.used
  ones_eq : ones tape = l.usedOnes state.1 + r.usedOnes state.2

/-- Even without any progress assumption, a received tape accounts
    for exactly the two prefixes actually spent at their local hands. -/
theorem account (l r : Route) {state : World} {tape : List Bool}
    (h : Runs (start l r) state tape) : Account l r state tape := by
  induction h with
  | initial => exact ⟨.readyFirst, .readyFirst, rfl, rfl⟩
  | next past hs ih =>
    cases hs with
    | left hlocal =>
      obtain ⟨hm, hl, ho⟩ := local_account l ih.left hlocal
      dsimp at hl ho
      refine ⟨hm, ih.right, ?_, ?_⟩
      · rw [List.length_append, ih.length_eq]
        dsimp
        omega
      · rw [ones_append, ih.ones_eq]
        dsimp
        omega
    | right hlocal =>
      obtain ⟨hm, hl, ho⟩ := local_account r ih.right hlocal
      dsimp at hl ho
      refine ⟨ih.left, hm, ?_, ?_⟩
      · rw [List.length_append, ih.length_eq]
        dsimp
        omega
      · rw [ones_append, ih.ones_eq]
        dsimp
        omega

theorem at_most_four (l r : Route) {state : World} {tape : List Bool}
    (h : Runs (start l r) state tape) : tape.length ≤ 4 := by
  have ha := (account l r h).length_eq
  have hl := used_le_two state.1
  have hr := used_le_two state.2
  omega

def tag (right : Bool) : Slip := if right then (12,6) else (60,6)
def arrival (j : Bool) : Slip := if j then (51,89) else (30,55)
def taggedPayment (right : Bool) : Slip := join (34,21) (tag right)
def paid (right j : Bool) : Slip := join (arrival j) (taggedPayment right)

open ThreeHands (held)

/-- The opening joins belong to the existing unrestricted held-join
    rule. The two distinct tags are allocated to their hands beforehand. -/
theorem legal_payment (right j : Bool) :
    held (34,21) ∧ held (tag right) ∧ held (taggedPayment right) ∧ held (arrival j) := by
  cases right <;> cases j <;> simp [tag, arrival, taggedPayment, held, Live, join]

def middle (right j : Bool) : Slip :=
  match right, j with
  | false, false => (124,206)
  | false, true => (145,261)
  | true, false => (158,82)
  | true, true => (213,116)

def finalSlip (right j : Bool) : Slip :=
  match right, j with
  | false, false => (330,206)
  | false, true => (406,261)
  | true, false => (158,240)
  | true, true => (213,329)

/-- Both commissioned moves really are ordinary legal moves. The
    left codes are 00 and 10, the right codes 00 and 11. -/
def paidRoute (right j : Bool) : Route where
  opening := paid right j
  middle := middle right j
  final := finalSlip right j
  first := j
  second := right && j
  first_ok := by cases right <;> cases j <;> decide
  second_ok := by cases right <;> cases j <;> decide

def opening (leftJ rightJ : Bool) : World :=
  start (paidRoute false leftJ) (paidRoute true rightJ)

theorem bit_le_one (b : Bool) : bit b ≤ 1 := by cases b <;> decide

theorem remaining_capacity (r : Route) (h : Hand) :
    bit r.first + bit r.second ≤ r.usedOnes h + (2-h.used) := by
  have h1 := bit_le_one r.first
  have h2 := bit_le_one r.second
  cases h <;> simp [Route.usedOnes, Hand.used] <;> omega

/-- Any shorter received prefix exists as a cut in the actual run.
    In particular one mark is never two events at once. -/
theorem prefix_run {initial state : World} {tape : List Bool}
    (h : Runs initial state tape) (n : Nat) :
    ∃ before, Runs initial before (tape.take n) := by
  induction h with
  | initial => exact ⟨initial, by simpa using (Runs.initial : Runs initial initial [])⟩
  | @next before after tape o past hs ih =>
    by_cases hn : n ≤ tape.length
    · rw [List.take_append_of_le_length hn]
      exact ih
    · have hlen : o.toList.length ≤ 1 := by cases o <;> simp
      rw [List.take_of_length_le (by rw [List.length_append]; omega)]
      exact ⟨after, Runs.next past hs⟩

/-- The remaining capacity bounds the total number of ones, including
    when one or both hands have not yet made their first move. -/
theorem count_bounds {leftJ rightJ : Bool} {state : World} {tape : List Bool}
    (h : Runs (opening leftJ rightJ) state tape) :
    ones tape ≤ bit leftJ + 2 * bit rightJ ∧
      bit leftJ + 2 * bit rightJ ≤ ones tape + (4-tape.length) := by
  have ha := account (paidRoute false leftJ) (paidRoute true rightJ) h
  have hlen := ha.length_eq
  have hones := ha.ones_eq
  have hl := used_ones_bound (paidRoute false leftJ) state.1
  have hr := used_ones_bound (paidRoute true rightJ) state.2
  have cl := remaining_capacity (paidRoute false leftJ) state.1
  have cr := remaining_capacity (paidRoute true rightJ) state.2
  have ul := used_le_two state.1
  have ur := used_le_two state.2
  change (paidRoute false leftJ).usedOnes state.1 ≤ bit leftJ + bit false at hl
  change (paidRoute true rightJ).usedOnes state.2 ≤ bit rightJ + bit rightJ at hr
  change bit leftJ + bit false ≤ (paidRoute false leftJ).usedOnes state.1 + (2-state.1.used) at cl
  change bit rightJ + bit rightJ ≤ (paidRoute true rightJ).usedOnes state.2 + (2-state.2.used) at cr
  have bz : bit false = 0 := rfl
  simp only [bz, Nat.add_zero] at hl cl
  omega

/-- Three fresh zeros require a first receipt from each hand, for
    any two routes. Their second marks and choice of tags are irrelevant. -/
theorem zero_firsts (l r : Route) {state : World} {tape : List Bool}
    (h : Runs (start l r) state tape)
    (h3 : 3 ≤ tape.length) (hz : ones tape = 0) :
    l.first = false ∧ r.first = false := by
  have ha := account l r h
  have hlen := ha.length_eq
  have hones := ha.ones_eq
  have ul := used_le_two state.1
  have ur := used_le_two state.2
  have hl := first_used l state.1 (by omega)
  have hr := first_used r state.2 (by omega)
  have bl : bit l.first = 0 := by omega
  have br : bit r.first = 0 := by omega
  exact ⟨by simpa [bit] using bl, by simpa [bit] using br⟩

/-- Either actual tag can be allocated to each hand, even twice the
    same one. Both J routes begin with one. This strengthens only the
    all-zero verdict; the weighted count reader still uses fixed tags. -/
theorem zero_count_any_tags {leftTag rightTag leftJ rightJ : Bool}
    {state : World} {tape : List Bool}
    (h : Runs (start (paidRoute leftTag leftJ) (paidRoute rightTag rightJ)) state tape)
    (h3 : 3 ≤ tape.length) (hz : ones tape = 0) :
    leftJ = false ∧ rightJ = false :=
  zero_firsts _ _ h h3 hz

theorem three_zeros_any_tags {leftTag rightTag leftJ rightJ : Bool} {state : World}
    (h : Runs (start (paidRoute leftTag leftJ) (paidRoute rightTag rightJ))
      state [false,false,false]) : leftJ = false ∧ rightJ = false :=
  zero_count_any_tags h (by decide) (by decide)

theorem zero_count {leftJ rightJ : Bool} {state : World} {tape : List Bool}
    (h : Runs (opening leftJ rightJ) state tape)
    (h3 : 3 ≤ tape.length) (hz : ones tape = 0) :
    leftJ = false ∧ rightJ = false :=
  zero_count_any_tags h h3 hz

theorem three_zeros {leftJ rightJ : Bool} {state : World}
    (h : Runs (opening leftJ rightJ) state [false,false,false]) :
    leftJ = false ∧ rightJ = false :=
  zero_count h (by decide) (by decide)

/-- A first zero rules out two J hands, even with an arbitrary later
    prefix. This needs the same one-use, local-order premises. -/
theorem first_zero {leftJ rightJ : Bool} {state : World} {rest : List Bool}
    (h : Runs (opening leftJ rightJ) state (false :: rest)) :
    ¬ (leftJ = true ∧ rightJ = true) := by
  rintro ⟨rfl,rfl⟩
  obtain ⟨before,hbefore⟩ := prefix_run h 1
  change Runs (opening true true) before [false] at hbefore
  have ha := account (paidRoute false true) (paidRoute true true) hbefore
  have hlen := ha.length_eq
  have hones := ha.ones_eq
  simp [ones, bit] at hlen hones
  by_cases hl : 0 < before.1.used
  · have hf := first_used (paidRoute false true) before.1 hl
    change 1 ≤ (paidRoute false true).usedOnes before.1 at hf
    omega
  · have hr : 0 < before.2.used := by omega
    have hf := first_used (paidRoute true true) before.2 hr
    change 1 ≤ (paidRoute true true).usedOnes before.2 at hf
    omega

/-- With four received marks the two one-use places at each hand have
    been spent. This is a conclusion from four occurrences, not a
    separately supplied completion signal. -/
theorem final_count {leftJ rightJ : Bool} {state : World} {tape : List Bool}
    (h : Runs (opening leftJ rightJ) state tape) (h4 : tape.length = 4) :
    ones tape = bit leftJ + 2 * bit rightJ := by
  have hb := count_bounds h
  omega

theorem positive_marks {leftJ rightJ : Bool} {state : World} {tape : List Bool}
    (h : Runs (opening leftJ rightJ) state tape) :
    (1 ≤ ones tape → leftJ = true ∨ rightJ = true) ∧
    (2 ≤ ones tape → rightJ = true) ∧
    (3 ≤ ones tape → leftJ = true ∧ rightJ = true) := by
  have hb := (count_bounds h).1
  cases leftJ <;> cases rightJ <;> simp_all [bit] <;> omega

theorem matched_finished {r : Route} {h : Hand} (hm : Matches r h)
    (hu : h.used = 2) : h = .finished r.final := by
  cases hm <;> simp_all [Hand.used]

theorem four_spent {leftJ rightJ : Bool} {state : World} {tape : List Bool}
    (h : Runs (opening leftJ rightJ) state tape) (h4 : tape.length = 4) :
    state = (.finished (finalSlip false leftJ), .finished (finalSlip true rightJ)) := by
  have ha := account (paidRoute false leftJ) (paidRoute true rightJ) h
  have hl := used_le_two state.1
  have hr := used_le_two state.2
  have hlen := ha.length_eq
  exact Prod.ext
    (matched_finished ha.left (by omega))
    (matched_finished ha.right (by omega))

/-- Exactly what the listener retains. No sender names, pending-slip
    state or arrival dates are included. -/
structure Reader where
  count : Nat
  odd : Nat
  first : Option Bool
  deriving DecidableEq, Repr

def Reader.remember (r : Reader) (b : Bool) : Reader :=
  ⟨r.count+1, r.odd+bit b, if r.count=0 then some b else r.first⟩

def summarize (tape : List Bool) : Reader :=
  ⟨tape.length, ones tape, tape.head?⟩

theorem remember_actual (tape : List Bool) (b : Bool) :
    summarize (tape ++ [b]) = (summarize tape).remember b := by
  cases tape <;> simp [summarize, Reader.remember, ones_append, ones, Nat.add_assoc]

/-- Candidate rule using only those three saved readings. -/
def Reader.possible (r : Reader) (leftJ rightJ : Bool) : Bool :=
  decide (r.odd ≤ bit leftJ+2*bit rightJ ∧
    bit leftJ+2*bit rightJ ≤ r.odd+(4-r.count) ∧
    ¬ (r.first = some false ∧ leftJ=true ∧ rightJ=true) ∧
    ¬ (3 ≤ r.count ∧ r.odd=0 ∧ (leftJ=true ∨ rightJ=true)))

/-- No local schedule or successful partial run can make the reader
    eliminate the actual assignment. -/
theorem reader_sound {leftJ rightJ : Bool} {state : World} {tape : List Bool}
    (h : Runs (opening leftJ rightJ) state tape) :
    (summarize tape).possible leftJ rightJ = true := by
  have hc := count_bounds h
  unfold Reader.possible
  apply decide_eq_true
  dsimp [summarize]
  refine ⟨hc.1, hc.2, ?_, ?_⟩
  · rintro ⟨hh,hl,hr⟩
    cases tape with
    | nil => simp at hh
    | cons b rest =>
      simp at hh
      subst b
      exact first_zero h ⟨hl,hr⟩
  · rintro ⟨h3,hz,hh⟩
    obtain ⟨hl,hr⟩ := zero_count h h3 hz
    simp_all

/-- The third zero alone supplies a local early decision. -/
theorem decide_three_zeros (l r : Bool) :
    (Reader.mk 3 0 (some false)).possible l r = true ↔
      l = false ∧ r = false := by
  cases l <;> cases r <;> decide

theorem complete_reader {leftJ rightJ l r : Bool} {state : World} {tape : List Bool}
    (h : Runs (opening leftJ rightJ) state tape) (h4 : tape.length = 4) :
    (summarize tape).possible l r = true ↔ (l,r) = (leftJ,rightJ) := by
  constructor
  · intro hr
    have hc := final_count h h4
    simp only [Reader.possible, summarize, decide_eq_true_eq, h4] at hr
    have he : bit l + 2*bit r = bit leftJ + 2*bit rightJ := by omega
    cases l <;> cases r <;> cases leftJ <;> cases rightJ <;> simp_all [bit]
  · intro he
    cases Prod.mk.inj he with
    | intro hl hr =>
      subst l
      subst r
      exact reader_sound h

/-- A real early cut for every independent tag allocation. The left E
    hand has spent both receipts and the right has spent its first. -/
theorem early_example_any_tags (leftTag rightTag : Bool) :
    Runs (start (paidRoute leftTag false) (paidRoute rightTag false))
      (.finished (finalSlip leftTag false), .readySecond (middle rightTag false))
      [false,false,false] := by
  let initial := start (paidRoute leftTag false) (paidRoute rightTag false)
  have hl1 := (paidRoute leftTag false).first_ok
  have hl2 := (paidRoute leftTag false).second_ok
  have hr1 := (paidRoute rightTag false).first_ok
  simp [paidRoute] at hl1 hl2 hr1
  have h1 : Runs initial
      (.firstPending false (middle leftTag false), .readyFirst (paid rightTag false)) [] :=
    .next .initial (.left (.produce (by simp [Hand.produce, paidRoute, hl1])))
  have h2 : Runs initial
      (.readySecond (middle leftTag false), .readyFirst (paid rightTag false)) [false] :=
    .next h1 (.left (.useReceipt rfl))
  have h3 : Runs initial
      (.secondPending false (finalSlip leftTag false), .readyFirst (paid rightTag false)) [false] :=
    .next h2 (.left (.produce (by simp [Hand.produce, hl2])))
  have h4 : Runs initial
      (.finished (finalSlip leftTag false), .readyFirst (paid rightTag false)) [false,false] :=
    .next h3 (.left (.useReceipt rfl))
  have h5 : Runs initial
      (.finished (finalSlip leftTag false), .firstPending false (middle rightTag false))
      [false,false] :=
    .next h4 (.right (.produce (by simp [Hand.produce, hr1])))
  exact .next h5 (.right (.useReceipt rfl))

theorem early_example :
    Runs (opening false false) (.finished (330,206), .readySecond (158,82))
      [false,false,false] :=
  early_example_any_tags false true

/-- The remaining move and contact may be taken, producing 0000 for
    any tag allocation. This is a possible continuation, not a deadline. -/
theorem ee_four_any_tags (leftTag rightTag : Bool) :
    Runs (start (paidRoute leftTag false) (paidRoute rightTag false))
      (.finished (finalSlip leftTag false), .finished (finalSlip rightTag false))
      [false,false,false,false] := by
  have hr := (paidRoute rightTag false).second_ok
  simp [paidRoute] at hr
  have h : Runs (start (paidRoute leftTag false) (paidRoute rightTag false))
      (.finished (finalSlip leftTag false), .secondPending false (finalSlip rightTag false))
      [false,false,false] :=
    .next (early_example_any_tags leftTag rightTag)
      (.right (.produce (by simp [Hand.produce, hr])))
  exact .next h (.right (.useReceipt rfl))

/-- The custody and use rules for a single actual occurrence. -/
theorem first_receipt_retains (b : Bool) (s : Slip) :
    (Hand.firstPending b s).produce = none ∧
    (Hand.firstPending b s).useReceipt = some (b,.readySecond s) ∧
    (Hand.readySecond s).useReceipt = none := by
  simp [Hand.produce, Hand.useReceipt]

/-- The retained final slip may still be used outside the two commissioned
    reports. Any further ordinary move supplies no new receipt here. -/
def Hand.furtherWork : Hand → Option Hand
  | .finished s => (ordinary s).map fun (_,t) => .finished t
  | _ => none

example : (Hand.finished (158,240)).furtherWork = some (.finished (398,240)) := by decide

def returnedHold (which : Bool) : Slip :=
  if which then (398,240) else (330,536)

/-- After the two paid E receipts one more legal move reaches a held
    operand, where further ordinary work stops. No arrival is forced. -/
theorem returned_E_hold (which : Bool) :
    (Hand.finished (finalSlip which false)).furtherWork =
        some (.finished (returnedHold which)) ∧
    held (returnedHold which) ∧
    (Hand.finished (returnedHold which)).furtherWork = none := by
  cases which <;>
    simp [returnedHold, finalSlip, Hand.furtherWork, ordinary, move, mark, held, Live]

/-- Both returned operands are held, so their unrestricted join is
    permitted. Its output is held exactly when the tags agreed. Each
    allocation already admits both 000 and 0000 by the preceding replays. -/
theorem held_join_iff (leftTag rightTag : Bool) :
    held (join (returnedHold leftTag) (returnedHold rightTag)) ↔ leftTag = rightTag := by
  cases leftTag <;> cases rightTag <;> simp [returnedHold, held, Live, join]

theorem held_join_values :
    join (returnedHold false) (returnedHold false) = (660,1072) ∧
    join (returnedHold true) (returnedHold true) = (796,480) ∧
    join (returnedHold false) (returnedHold true) = (728,776) := by decide

/-- Control: remove custody, keeping the slips, actual ordinary moves,
    two commissioned places and one-use pending occurrences. Now either
    pending mark may be taken, since the successor remained accessible. -/
structure LooseHand where
  slip : Slip
  remaining : Nat
  pending : List Bool
  deriving DecidableEq, Repr

def LooseHand.produce (h : LooseHand) : Option LooseHand := do
  if h.remaining = 0 then none else
    let (b,t) ← ordinary h.slip
    return ⟨t,h.remaining-1,h.pending ++ [b]⟩

def LooseHand.useAt (h : LooseHand) (i : Nat) : Option (Bool × LooseHand) := do
  let b ← h.pending[i]?
  return (b,{h with pending := h.pending.eraseIdx i})

/-- With no custody, JE really produces the same four marks. Only
    their use order changes, and the first three can all be zero. -/
def overtake : Option (List Bool × Slip × Slip) := do
  let l ← (LooseHand.mk (paid false true) 2 []).produce
  let l ← l.produce
  let r ← (LooseHand.mk (paid true false) 2 []).produce
  let r ← r.produce
  let (a,l) ← l.useAt 1
  let (b,r) ← r.useAt 0
  let (c,r) ← r.useAt 0
  let (d,l) ← l.useAt 0
  if l.pending.isEmpty && r.pending.isEmpty then
    some ([a,b,c,d],l.slip,r.slip)
  else none

theorem overtake_JE :
    overtake = some ([false,false,false,true],(406,261),(158,240)) := by decide

/-- A chosen finite replay, for the investigator only. -/
def commissioned (h : Hand) : Option (List Bool × Hand) := do
  let h ← h.produce
  let (a,h) ← h.useReceipt
  let h ← h.produce
  let (b,h) ← h.useReceipt
  return ([a,b],h)

def serialWords (leftJ rightJ : Bool) : Option (List Bool) := do
  let (l,_) ← commissioned (.readyFirst (paid false leftJ))
  let (r,_) ← commissioned (.readyFirst (paid true rightJ))
  return l ++ r

/-- Control: start with the three original held operands, and permit
    joining them between commissioned moves. Left J spends its tag,
    moves and spends the first receipt, then joins P to the returned
    held slip. Both marks are zero and all three operands were used.
    Right E has its usual 00. This is outside the paid-route premise. -/
theorem reordered_J :
    held (tag false) ∧ held (arrival true) ∧ held (34,21) ∧
    join (tag false) (arrival true) = (111,95) ∧
    ordinary (111,95) = some (false,(111,206)) ∧
    (Hand.readyFirst (111,95)).produce = some (.firstPending false (111,206)) ∧
    (Hand.firstPending false (111,206)).useReceipt = some (false,.readySecond (111,206)) ∧
    held (111,206) ∧
    join (111,206) (34,21) = (145,227) ∧
    ordinary (145,227) = some (false,(372,227)) ∧
    (Hand.readySecond (145,227)).produce = some (.secondPending false (372,227)) ∧
    (Hand.secondPending false (372,227)).useReceipt = some (false,.finished (372,227)) ∧
    commissioned (.readyFirst (paid true false)) = some ([false,false],.finished (158,240)) := by
  simp [tag, arrival, held, Live, join, ordinary, move, mark,
    Hand.produce, Hand.useReceipt, commissioned, paid, taggedPayment]

/-- Before any move, the first operand of a move on three single-use
    pieces must be the sum of a nonempty subset of them. The list even
    includes sums for which a held join would be illegal. -/
def initialSums (extra : Slip) (j : Bool) : List Slip :=
  let p : Slip := (34,21)
  let a := arrival j
  [p, extra, a, join p extra, join p a, join extra a, join (join p extra) a]

/-- Using (12,6) in each hand, every possible first move (allowing
    any preceding held joins of the three original occurrences) has
    mark E=0 or J=1. The second mark is not specified. -/
theorem small_tag_first_mark (j : Bool) {s t : Slip} {b : Bool}
    (hs : s ∈ initialSums (12,6) j) (hm : ordinary s = some (b,t)) :
    b = j := by
  cases j <;>
    simp only [initialSums, List.mem_cons, List.not_mem_nil, or_false] at hs <;>
    rcases hs with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp_all [ordinary, move, mark, join, arrival]

/-- Safety with local joins interposed. The investigator decomposes
    fresh accepted marks into the two ordered local prefixes, each of
    length at most two. A nonempty prefix must begin with the mark of
    its actual first move, whose operand came from the opening stock.
    The observer needs only the aggregate three zeros. -/
theorem small_tags_three_zeros {leftJ rightJ : Bool} {l r : List Bool}
    (hl : l.length ≤ 2) (hr : r.length ≤ 2)
    (h3 : 3 ≤ l.length + r.length) (hz : ones l + ones r = 0)
    (hfirstL : ∀ b, l.head? = some b →
      ∃ s t, s ∈ initialSums (12,6) leftJ ∧ ordinary s = some (b,t))
    (hfirstR : ∀ b, r.head? = some b →
      ∃ s t, s ∈ initialSums (12,6) rightJ ∧ ordinary s = some (b,t)) :
    leftJ = false ∧ rightJ = false := by
  cases l with
  | nil => simp at hl hr h3; omega
  | cons a l =>
    cases r with
    | nil => simp at hl hr h3; omega
    | cons b r =>
      obtain ⟨s,t,hs,hm⟩ := hfirstL a rfl
      obtain ⟨u,v,hu,hn⟩ := hfirstR b rfl
      have ha := small_tag_first_mark leftJ hs hm
      have hb := small_tag_first_mark rightJ hu hn
      simp only [ones] at hz
      have hza : bit a = 0 := by omega
      have hzb : bit b = 0 := by omega
      rw [← ha, ← hb]
      exact ⟨by simpa [bit] using hza, by simpa [bit] using hzb⟩

/-- This repair of the zero verdict does not reinstate the asymmetric
    count code. Either J hand can spend P first and send 11 with its
    (12,6) tag still unused. -/
theorem small_tag_unspent_J :
    ordinary (join (34,21) (arrival true)) = some (true,(195,110)) ∧
    ordinary (195,110) = some (true,(195,305)) := by decide

/-- Copying the first one from the genuine JE replay gives a four-mark
    prefix accepted as EJ, while a genuine zero remains undelivered.
    That extra copy is not an occurrence allowed by LocalStep. -/
theorem replay_counter :
    serialWords true false = some [true,false,false,false] ∧
    (summarize [true,true,false,false]).possible true false = false ∧
    (summarize [true,true,false,false]).possible false true = true := by decide

end Swirl.Receipt
