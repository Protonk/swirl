import Swirl.Reach

namespace Swirl.Inherited
open Receipt Reach

/-- An arithmetic path forgets the spoken words but preserves occurrences. -/
inductive Path : Stock → Stock → Prop where
  | stop (s) : Path s s
  | step {s t u w} : (w,t) ∈ actions s → Path t u → Path s u

/-- A leaf with an available action fails the check. -/
def noTable (s : Stock) : Nat → Bool
  | 0 => (s.all fun p => p.slip.1 != p.slip.2) && (actions s).isEmpty
  | n+1 => (s.all fun p => p.slip.1 != p.slip.2) &&
      (actions s).all (fun edge => noTable edge.2 n)

theorem checked (o : Bool) : noTable (opening o) 10 = true := by
  cases o <;> decide

theorem noTable_sound {n : Nat} {s t : Stock}
    (h : noTable s n = true) (p : Path s t) :
    (t.all fun x => x.slip.1 != x.slip.2) = true := by
  induction n generalizing s t with
  | zero =>
    simp only [noTable, Bool.and_eq_true] at h
    cases p with
    | stop => exact h.1
    | step edge rest =>
      have empty := List.isEmpty_iff.mp h.2
      rw [empty] at edge
      simp at edge
  | succ n ih =>
    simp only [noTable, Bool.and_eq_true] at h
    cases p with
    | stop => exact h.1
    | step edge rest =>
      exact ih (List.all_eq_true.mp h.2 _ edge) rest

theorem no_equal_table (o : Bool) {s : Stock} (p : Path (opening o) s) :
    (s.all fun x => x.slip.1 != x.slip.2) = true :=
  noTable_sound (checked o) p

def met (s : Stock) : Bool := s.any fun p => p.work && p.guest

/-- The old channel can emit a datum without any arithmetic step. Genuine
    actions may remain unheard. There is no delivery or completion promise. -/
inductive Wire : Stock → List Bool → Stock → Prop where
  | stop (s) : Wire s [] s
  | old {s t tape} (bit : Bool) : Wire s tape t → Wire s (bit :: tape) t
  | silent {s t u w tape} : (w,t) ∈ actions s → Wire t tape u → Wire s tape u
  | fresh {s t u word tape} : (some word,t) ∈ actions s → Wire t tape u →
      Wire s ((word % 2 == 1) :: tape) u

/-- Any finite received string is possible without even starting the work. -/
theorem old_only (s : Stock) (tape : List Bool) : Wire s tape s := by
  induction tape with
  | nil => exact .stop s
  | cons b rest ih => exact .old b ih

theorem none_initial (o : Bool) : met (opening o) = false := by
  cases o <;> decide

theorem no_positive_reader (o : Bool) (reader : List Bool → Bool)
    (sound : ∀ tape s, Wire (opening o) tape s →
      reader tape = true → met s = true) :
    ∀ tape, reader tape = false := by
  intro tape
  cases h : reader tape
  · rfl
  · have bad := sound tape (opening o) (old_only _ _) h
    rw [none_initial] at bad
    contradiction

/-- The repaired opening has a silent legal join. Delay every new call
    and deliver exactly the same old tape on either side of that join. -/
def joinedRepaired : Stock := [⟨(4529,2722),true,true⟩]

theorem repaired_edge : (none,joinedRepaired) ∈ actions (opening false) := by
  exact List.Mem.head _

theorem no_exact_reader :
    ¬ ∃ reader : List Bool → Bool, ∀ tape s, Wire (opening false) tape s →
        reader tape = met s := by
  rintro ⟨reader, correct⟩
  have before := correct [] (opening false) (.stop _)
  have after := correct [] joinedRepaired (.silent repaired_edge (.stop _))
  rw [none_initial] at before
  have yes : met joinedRepaired = true := by decide
  rw [yes] at after
  rw [before] at after
  contradiction

theorem indistinguishable (tape : List Bool) :
    Wire (opening false) tape (opening false) ∧
    Wire (opening false) tape joinedRepaired :=
  ⟨old_only _ _, .silent repaired_edge (old_only _ _)⟩

/-- A real holder adds a contact with the actual successor. A copied
    Boolean has no constructor producing this pending hand. -/
theorem contact_returns {s t : Slip} {b : Bool}
    (h : ordinary s = some (b,t)) :
    (Hand.readyFirst s).produce = some (.firstPending b t) ∧
    (Hand.firstPending b t).useReceipt = some (b,.readySecond t) ∧
    (Hand.readySecond t).useReceipt = none := by
  simp [Hand.produce, Hand.useReceipt, h]

/-- The held successor may be used after the contact; this is an arithmetic
    opportunity on the returned slip, not a second reading of the datum. -/
theorem direct_return :
    ordinary (7414,4612) = some (false,(7414,12026)) ∧
    ordinary (7414,12026) = some (false,(19440,12026)) := by decide

theorem repaired_return :
    ordinary (4529,7251) = some (false,(11780,7251)) ∧
    ordinary (11780,7251) = none := by decide

end Swirl.Inherited
