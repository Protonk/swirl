import Swirl.Spend
import Swirl.InHand

namespace Swirl.ReturnPost
open Spend (mass ok LegalRun JoinAllowed Fits)
open ThreeHands (held)

/- Prediction: the two delivered 195 successors each have total 305.
   Their next replacements spend both fresh 305 occurrences, and the
   two held results join at (500,500) precisely with opposite sides.
   A spare (500,300) buys another move, but if it is supplied early
   it may permit a bypass of the 500 table with the same final words. -/

def wordCredit (w : Nat) (s : Slip) : Nat := if mass s = w then 1 else 0

def wordStock (w : Nat) (xs : List Slip) : Nat :=
  (xs.map (wordCredit w)).sum

/-- Replacing an actual positive slip of total at least w cannot
    produce another slip of total w. -/
theorem word_move {w : Nat} {s t : Slip}
    (h : ok w s) (m : move s = some t) :
    ok w t ∧ wordCredit w t = 0 := by
  obtain ⟨pos,hlo⟩ := h
  obtain ⟨pt,⟨hl,hr⟩,hs⟩ := Nine.positive_move_increases pos m
  have gt : w < mass t := by
    unfold mass at *
    unfold Nine.SomeColumnLT at hs
    omega
  exact ⟨⟨pt, Nat.le_of_lt gt⟩, by simp [wordCredit, Nat.ne_of_gt gt]⟩

theorem word_join {w : Nat} {s t : Slip} (hw : 0 < w)
    (hs : ok w s) (ht : ok w t) :
    ok w (join s t) ∧ wordCredit w (join s t) = 0 := by
  have hg := (Spend.join_cost hw hs ht).1
  have add : mass (join s t) = mass s + mass t := by simp [mass, join]; omega
  have gt : w < mass (join s t) := by
    have a := hs.2
    have b := ht.2
    omega
  exact ⟨hg, by simp [wordCredit, Nat.ne_of_gt gt]⟩

/-- A fresh word w is paid for by replacing a distinct occurrence
    of total w. This is a consequence of the actual replacement run,
    not a premise about the number of reports. -/
theorem word_budget {w address n : Nat} {xs out : List Slip} {words : List Nat}
    (hw : 0 < w) (r : LegalRun address xs out n words)
    (hs : ∀ a ∈ xs, ok w a) :
    words.count w + wordStock w out ≤ wordStock w xs := by
  induction r with
  | stop => simp
  | @walk xs tail out n s t words pick free m later ih =>
    simp only [pick.mem_iff, List.forall_mem_cons] at hs
    obtain ⟨ht,zero⟩ := word_move hs.1 m
    specialize ih (by simpa only [List.forall_mem_cons] using And.intro ht hs.2)
    unfold wordStock at *
    rw [Spend.perm_sum (pick.map (wordCredit w))]
    simp only [List.map_cons, List.sum_cons] at *
    rw [List.count_cons]
    simp only [wordCredit, beq_iff_eq]
    omega
  | @meet xs tail out n s t words pick legal later ih =>
    simp only [pick.mem_iff, List.forall_mem_cons] at hs
    obtain ⟨ht,zero⟩ := word_join hw hs.1 hs.2.1
    specialize ih (by simpa only [List.forall_mem_cons] using And.intro ht hs.2.2)
    unfold wordStock at *
    rw [Spend.perm_sum (pick.map (wordCredit w))]
    simp only [List.map_cons, List.sum_cons] at *
    omega

/-- The side on which the last 195 was written. -/
abbrev returned := InHand.delivery

abbrev heldReturn := InHand.stopped

def delivery : List Slip := [returned false,returned true]

def table : Slip := (500,500)
def spare : Slip := (500,300)

theorem fresh_move (right : Bool) :
    Positive (returned right) ∧ ¬ held (returned right) ∧ mass (returned right) = 305 ∧
      move (returned right) = some (heldReturn right) ∧ held (heldReturn right) := by
  cases right <;> simp [InHand.delivery, InHand.stopped, Positive, mass, held, Live, move]

theorem table_iff (left right : Bool) :
    join (heldReturn left) (heldReturn right) = table ↔ left ≠ right := by
  cases left <;> cases right <;> decide

theorem same_side_stops (side : Bool) :
    held (join (heldReturn side) (heldReturn side)) ∧
    join (heldReturn side) (heldReturn side) ≠ table := by
  cases side <;> simp [InHand.stopped, table, join, held, Live]

theorem single_word_bound {address n : Nat} {out : List Slip} {words : List Nat}
    (side : Bool) (r : LegalRun address [returned side] out n words) :
    words.count 305 ≤ 1 := by
  cases side <;>
    have h := word_budget (w := 305) (by decide) r
      (by simp [InHand.delivery, ok, Positive, mass])
    <;> simp [wordStock, wordCredit, InHand.delivery, mass] at h <;> omega

theorem delivery_word_bound {address n : Nat} {out : List Slip} {words : List Nat}
    (r : LegalRun address delivery out n words) :
    words.count 305 + wordStock 305 out ≤ 2 := by
  have h := word_budget (w := 305) (by decide) r
    (by simp [delivery, InHand.delivery, ok, Positive, mass])
  exact h

/-- The earlier, still-free slip that can actually write 195. -/
def precursor (right : Bool) : Slip := if right then (110,85) else (85,110)

inductive Stage where
  | before195
  | before305
  | stopped
  deriving DecidableEq, Repr

def stageSlip (side : Bool) : Stage → Slip
  | .before195 => precursor side
  | .before305 => returned side
  | .stopped => heldReturn side

def remainingWords : Stage → List Nat
  | .before195 => [195,305]
  | .before305 => [305]
  | .stopped => []

theorem stage_held (side : Bool) (p : Stage) :
    held (stageSlip side p) ↔ p = .stopped := by
  cases side <;> cases p <;>
    simp [stageSlip, precursor, InHand.delivery, InHand.stopped, held, Live]

theorem stage_unequal (side : Bool) (p : Stage) :
    (stageSlip side p).1 ≠ (stageSlip side p).2 := by
  cases side <;> cases p <;> decide

theorem stage_join_allowed (l r : Bool) (p q : Stage) :
    JoinAllowed (stageSlip l p) (stageSlip r q) ↔
      p = .stopped ∧ q = .stopped := by
  unfold JoinAllowed Fits
  simp [stage_held, stage_unequal]

/-- Each actual replacement pays exactly the next word on its arm. -/
theorem stage_move {side : Bool} {p : Stage} {t : Slip}
    (free : ¬ held (stageSlip side p)) (hm : move (stageSlip side p) = some t) :
    ∃ q, t = stageSlip side q ∧ mass (stageSlip side p) :: remainingWords q =
      remainingWords p := by
  cases p with
  | before195 =>
    refine ⟨.before305, ?_, ?_⟩
    · cases side <;> simp [stageSlip, precursor, move, InHand.delivery] at hm ⊢ <;> exact hm.symm
    · cases side <;> decide
  | before305 =>
    refine ⟨.stopped, ?_, ?_⟩
    · have h := (fresh_move side).2.2.2.1
      change move (returned side) = some t at hm
      exact Option.some.inj (hm.symm.trans h)
    · cases side <;> decide
  | stopped => exact False.elim (free ((stage_held side .stopped).mpr rfl))

theorem use_held_zero {address : Nat} {s t : Slip} (hs : held s) (ht : held t) :
    Spend.use address s t = 0 := by
  have hn : s ≠ (address,address) := by
    intro h
    exact hs.1.2.2 (by simp [h])
  have hm : t ≠ (address,address) := by
    intro h
    exact ht.1.2.2 (by simp [h])
  simp [Spend.use, hn, hm]

theorem joined_stops (l r : Bool) :
    held (join (heldReturn l) (heldReturn r)) ∨
      move (join (heldReturn l) (heldReturn r)) = none := by
  cases l <;> cases r <;> simp [InHand.stopped, held, Live, join, move]

private theorem singleton_perm {α : Type} {x : α} {xs : List α}
    (h : [x].Perm xs) : xs = [x] := by
  cases xs with
  | nil => have hl := h.length_eq; simp at hl
  | cons y ys =>
    have hl := h.length_eq
    simp at hl
    have hn : ys = [] := by simpa using hl
    subst ys
    have hmem : y ∈ [x] := h.mem_iff.mpr (by simp)
    simpa using hmem

/-- Selection from two occurrences leaves precisely the other one. -/
private theorem pick_pair {a b selected : Slip} {tail : List Slip}
    (h : [a,b].Perm (selected :: tail)) :
    (selected = a ∧ tail = [b]) ∨ (selected = b ∧ tail = [a]) := by
  have hm : selected = a ∨ selected = b := by
    have hm' : selected ∈ [a,b] := h.mem_iff.mpr (by simp)
    simpa using hm'
  rcases hm with ha | hb
  · subst selected
    exact Or.inl ⟨rfl,singleton_perm h.cons_inv⟩
  · subst selected
    have hs : [b,a].Perm (b :: tail) := (List.Perm.swap a b []).trans h
    exact Or.inr ⟨rfl,singleton_perm hs.cons_inv⟩

/-- A single held or quiet result cannot take another step in a closed
    one-slip stock. -/
theorem stopped_singleton {address n : Nat} {s : Slip} {out : List Slip}
    {words : List Nat} (blocked : held s ∨ move s = none)
    (r : LegalRun address [s] out n words) :
    out = [s] ∧ n = 0 ∧ words = [] := by
  cases r with
  | stop => simp
  | @walk xs tail out n selected t words pick free m later =>
    have hs : selected = s := by
      have hm : selected ∈ [s] := pick.mem_iff.mpr (by simp)
      simpa using hm
    subst selected
    rcases blocked with hh | hnone
    · contradiction
    · simp [hnone] at m
  | meet pick legal later =>
    have hl := pick.length_eq
    simp at hl

/-- Starting with two arms at any stage and no other material, a
    singleton delivery requires both arms to have reached their holds.
    Its spoken words are exactly the two unpaid lists, in some order.
    In particular every counted call was an actual replacement. -/
theorem closed_pair {address n : Nat} {xs out : List Slip} {words : List Nat}
    (run : LegalRun address xs out n words) {l r : Bool} {p q : Stage}
    (initial : xs = [stageSlip l p, stageSlip r q]) (single : out.length = 1) :
    out = [join (heldReturn l) (heldReturn r)] ∧ n = 0 ∧
      words.Perm (remainingWords p ++ remainingWords q) := by
  induction run generalizing l r p q with
  | stop xs => rw [initial] at single; simp at single
  | @walk xs tail out n s t words pick free step later ih =>
    subst xs
    rcases pick_pair pick with ⟨hs,ht⟩ | ⟨hs,ht⟩
    · subst s tail
      obtain ⟨next, he, hw⟩ := stage_move free step
      subst t
      obtain ⟨hout,hn,hperm⟩ := ih (l := l) (r := r) (p := next) (q := q) rfl single
      refine ⟨hout,hn,?_⟩
      have combined := List.Perm.cons (mass (stageSlip l p)) hperm
      rw [← List.cons_append, hw] at combined
      exact combined
    · subst s tail
      obtain ⟨next, he, hw⟩ := stage_move free step
      subst t
      obtain ⟨hout,hn,hperm⟩ := ih (l := r) (r := l) (p := next) (q := p) rfl single
      refine ⟨by simpa [join, Nat.add_comm] using hout, hn, ?_⟩
      have combined := List.Perm.cons (mass (stageSlip r q)) hperm
      rw [← List.cons_append, hw] at combined
      exact combined.trans List.perm_append_comm
  | @meet xs tail out n s t words pick legal later ih =>
    subst xs
    rcases pick_pair pick with ⟨hs,ht⟩ | ⟨hs,ht⟩
    · subst s
      simp at ht
      rcases ht with ⟨ht,he⟩
      subst t tail
      obtain ⟨hp,hq⟩ := (stage_join_allowed l r p q).mp legal
      subst p q
      obtain ⟨hout,hn,hw⟩ := stopped_singleton (joined_stops l r) later
      subst out n words
      have hu := use_held_zero (address := address) (fresh_move l).2.2.2.2
        (fresh_move r).2.2.2.2
      simp [stageSlip, remainingWords, hu]
    · subst s
      simp at ht
      rcases ht with ⟨ht,he⟩
      subst t tail
      obtain ⟨hq,hp⟩ := (stage_join_allowed r l q p).mp legal
      subst p q
      obtain ⟨hout,hn,hw⟩ := stopped_singleton (joined_stops r l) later
      subst out n words
      have hu := use_held_zero (address := address) (fresh_move r).2.2.2.2
        (fresh_move l).2.2.2.2
      simp [stageSlip, remainingWords, hu, join, Nat.add_comm]

/-- With just the two returned slips, a singleton delivery has both
    actual 305 calls, and the joined pair is quiet at 500 exactly for
    opposite original sides. -/
theorem closed_join {address n : Nat} {l r : Bool} {out : List Slip} {words : List Nat}
    (h : LegalRun address [returned l,returned r] out n words) (single : out.length = 1) :
    out = [join (heldReturn l) (heldReturn r)] ∧ n = 0 ∧ words = [305,305] := by
  obtain ⟨hout,hn,hw⟩ := closed_pair h (p := .before305) (q := .before305) rfl single
  change words.Perm [305,305] at hw
  have hwlen := hw.length_eq
  cases words with
  | nil => simp at hwlen
  | cons a rest =>
    have ha : a = 305 := by
      have hm : a ∈ [305,305] := hw.mem_iff.mp (by simp)
      simpa using hm
    subst a
    have hrest : rest = [305] := singleton_perm (List.Perm.cons_inv hw).symm
    exact ⟨hout,hn,by rw [hrest]⟩

/-- Start before either 195. The four necessary words may interleave,
    but both 195s and both 305s must actually have occurred before the
    singleton delivery. -/
theorem precursor_join {address n : Nat} {l r : Bool}
    {out : List Slip} {words : List Nat}
    (h : LegalRun address [precursor l,precursor r] out n words) (single : out.length = 1) :
    out = [join (heldReturn l) (heldReturn r)] ∧ n = 0 ∧
      words.Perm [195,305,195,305] := by
  exact closed_pair h (p := .before195) (q := .before195) rfl single

end Swirl.ReturnPost
