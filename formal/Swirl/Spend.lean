import Swirl.ThreeHands
import Swirl.Nine

namespace Swirl.Spend

/- Prediction before testing: one credit for a total-e slip and two
   credits for the exact table (e,e) accounts for all orders. Making
   the table transfers two credits to one slip; using it spends them.
   The four held slips should permit either zero or one use with the
   same delivered stock and call, while an extra A,P permits two. -/

def mass (s : Slip) : Nat := s.1 + s.2

def ok (e : Nat) (s : Slip) : Prop := Positive s ∧ e ≤ mass s

/-- A table costs two credits to make. A slip of total e carries one
    of those credits. The accounting is on the actual current slips. -/
def credit (e : Nat) (s : Slip) : Nat :=
  if s = (e,e) then 2 else if mass s = e then 1 else 0

/-- Count the event of joining with (e,e), even if the guard is erased
    and the other operand is itself a table. -/
def use (e : Nat) (s t : Slip) : Nat :=
  if s = (e,e) ∨ t = (e,e) then 1 else 0

def cost (e : Nat) (xs : List Slip) : Nat := (xs.map (credit e)).sum

/-- A successful positive move increases the total strictly and
    cannot write two equal entries. -/
theorem walk_cost {e : Nat} {s t : Slip} (h : ok e s)
    (m : move s = some t) : ok e t ∧ credit e t = 0 := by
  obtain ⟨p,hb⟩ := h
  have w := guestAt_live (positive_move_at p.1 p.2 m)
  have hne : t ≠ (e,e) := by
    intro he
    subst t
    exact w.2.2 rfl
  have inc := Nine.positive_move_increases p m
  have gt : e < mass t := by
    unfold mass at *
    obtain ⟨_, ⟨u,v⟩, lt⟩ := inc
    unfold Nine.SomeColumnLT at lt
    omega
  exact ⟨⟨inc.1, Nat.le_of_lt gt⟩, by simp [credit, hne, Nat.ne_of_gt gt]⟩

/-- Any table newly made by a join needs two total-e inputs. A join
    with a table spends its credits and cannot make another table of
    the same address. Every other join is also nonincreasing in credit. -/
theorem join_cost {e : Nat} {s t : Slip} (he : 0 < e)
    (hs : ok e s) (ht : ok e t) :
    ok e (join s t) ∧ 2*use e s t + credit e (join s t) ≤ credit e s + credit e t := by
  obtain ⟨⟨a,b⟩,u⟩ := hs
  obtain ⟨⟨c,d⟩,v⟩ := ht
  have add : mass (join s t) = mass s + mass t := by simp [mass,join]; omega
  have gt : mass (join s t) ≠ e := by omega
  constructor
  · exact ⟨⟨Nat.add_pos_left a _,Nat.add_pos_left b _⟩, by omega⟩
  by_cases h : join s t = (e,e)
  · have total : mass (join s t) = e + e := by rw [h]; rfl
    have f : mass s = e := by omega
    have g : mass t = e := by omega
    have ns : s ≠ (e,e) := by intro hh; rw [hh] at f; unfold mass at f; simp at f; omega
    have nt : t ≠ (e,e) := by intro hh; rw [hh] at g; unfold mass at g; simp at g; omega
    simp [credit,use,ns,nt,h,f,g]
  · have none : credit e (join s t) = 0 := by simp [credit,h,gt]
    rw [none]
    by_cases p : s = (e,e) <;> by_cases q : t = (e,e) <;>
      simp [credit, use, p, q] <;> omega

/-- Finite runs choose occurrences by permutation and replace their
    selected inputs with one result. This relaxed rule erases the hold
    and table-fitting guards but includes every legal order. There is
    no copying, splitting, external supply or distinguished scheduler.
    The use count belongs only to the investigator's account. -/
inductive Run (e : Nat) : List Slip → List Slip → Nat → Prop
  | stop (xs) : Run e xs xs 0
  | walk {xs tail out n s t} (pick : xs.Perm (s :: tail)) (m : move s = some t)
      (later : Run e (t :: tail) out n) : Run e xs out n
  | meet {xs tail out n s t} (pick : xs.Perm (s :: t :: tail))
      (later : Run e (join s t :: tail) out n) :
      Run e xs out (use e s t + n)

theorem perm_sum {xs ys : List Nat} (h : xs.Perm ys) : xs.sum = ys.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp [Nat.add_left_comm]
  | trans _ _ ih jk => exact ih.trans jk

/-- Each use of the address accounts for two of the opening credits,
    in addition to any credits remaining at the cut. All input totals
    are at least e and all entries are positive. -/
theorem budget {e n : Nat} {xs out : List Slip} (he : 0 < e) (r : Run e xs out n)
    (hs : ∀ a ∈ xs, ok e a) : 2*n + cost e out ≤ cost e xs := by
  induction r with
  | stop => simp
  | @walk xs tail out n s t pick m later ih =>
      simp only [pick.mem_iff, List.forall_mem_cons] at hs
      obtain ⟨ht,zero⟩ := walk_cost hs.1 m
      specialize ih (by simpa only [List.forall_mem_cons] using And.intro ht hs.2)
      unfold cost at *
      rw [perm_sum (pick.map (credit e))]
      simp only [List.map_cons, List.sum_cons] at *
      omega
  | @meet xs tail out n s t pick later ih =>
      simp only [pick.mem_iff, List.forall_mem_cons] at hs
      obtain ⟨ht,hc⟩ := join_cost he hs.1 hs.2.1
      specialize ih (by simpa only [List.forall_mem_cons] using And.intro ht hs.2.2)
      unfold cost at *
      rw [perm_sum (pick.map (credit e))]
      simp only [List.map_cons, List.sum_cons] at *
      omega

theorem uses_le {e n : Nat} {xs out : List Slip} (he : 0 < e)
    (r : Run e xs out n) (hs : ∀ a ∈ xs, ok e a) :
    n ≤ cost e xs / 2 := by
  have h := budget he r hs
  omega

def A : Slip := (21,34)
def P : Slip := (34,21)
def E : Slip := (30,55)
def Q : Slip := (55,30)

def opening : List Slip := [A,P,E,Q]

theorem once {n : Nat} {out : List Slip} (r : Run 55 opening out n) : n ≤ 1 := by
  have h := budget (by decide) r (by simp [opening, A, P, E, Q, ok, Positive, mass])
  have h1 : cost 55 opening = 2 := by decide
  omega

theorem twice_cap {n : Nat} {out : List Slip}
    (r : Run 55 (opening ++ [A,P]) out n) : n ≤ 2 := by
  have h := budget (by decide) r (by simp [opening, A, P, E, Q, ok, Positive, mass])
  have h1 : cost 55 (opening ++ [A,P]) = 4 := by decide
  omega

open ThreeHands (held)

/-- The table and guest fit under the held-table rule. -/
def Fits (table guest : Slip) : Prop :=
  table.1 = table.2 ∧ held guest ∧ GuestAt table.1 guest

theorem fits_iff (table guest : Slip) :
    Fits table guest ↔ table.1 = table.2 ∧ held guest ∧
      max guest.1 guest.2 = table.1 ∧
      admissible table.1 (min guest.1 guest.2) = true := by
  simp [Fits, guestAt_iff_address_admissible]

-- Use the variant admitting every pair of held operands.
def JoinAllowed (s t : Slip) : Prop :=
  (held s ∧ held t) ∨ Fits s t ∨ Fits t s

/-- Keep both the legal guards and the words of successful ordinary
    moves. Joins issue no word. Like Run, the rule selects occurrences
    by permutation so that equal-valued originals remain separate. -/
inductive LegalRun (e : Nat) : List Slip → List Slip → Nat → List Nat → Prop
  | stop (xs) : LegalRun e xs xs 0 []
  | walk {xs tail out n s t words}
      (pick : xs.Perm (s :: tail)) (free : ¬ held s) (m : move s = some t)
      (later : LegalRun e (t :: tail) out n words) :
      LegalRun e xs out n (mass s :: words)
  | meet {xs tail out n s t words}
      (pick : xs.Perm (s :: t :: tail)) (legal : JoinAllowed s t)
      (later : LegalRun e (join s t :: tail) out n words) :
      LegalRun e xs out (use e s t + n) words

theorem LegalRun.relax {e n : Nat} {xs out : List Slip} {words : List Nat}
    (r : LegalRun e xs out n words) : Run e xs out n := by
  induction r with
  | stop xs => exact .stop xs
  | walk pick free m later ih => exact .walk pick m ih
  | meet pick legal later ih => exact .meet pick ih

theorem legal_once {n : Nat} {out : List Slip} {words : List Nat}
    (r : LegalRun 55 opening out n words) : n ≤ 1 :=
  once r.relax

/-- Make the table with A and P, spend it on Q, and say 195. -/
theorem use_path :
    LegalRun 55 opening [(110,195),E] 1 [195] := by
  have last : LegalRun 55 [(110,85),E] [(110,195),E] 0 [195] :=
    .walk (xs := [(110,85),E]) (s := (110,85)) (t := (110,195)) (tail := [E])
      (by decide) (by simp [held,Live]) (by decide) (.stop _)
  have seated : LegalRun 55 [(55,55),E,Q] [(110,195),E] 1 [195] :=
    .meet (s := (55,55)) (t := Q) (tail := [E])
      (by decide) (by simp [JoinAllowed, Fits, Q, held, Live, GuestAt]) last
  exact .meet (s := A) (t := P) (tail := [E,Q])
    (by decide) (by simp [JoinAllowed, A, P, held, Live]) seated

/-- Assemble P+Q before joining A. Exactly the same final stock and
    word are delivered, without using a table at 55. -/
theorem bypass_path :
    LegalRun 55 opening [(110,195),E] 0 [195] := by
  have last : LegalRun 55 [(110,85),E] [(110,195),E] 0 [195] :=
    .walk (xs := [(110,85),E]) (s := (110,85)) (t := (110,195)) (tail := [E])
      (by decide) (by simp [held,Live]) (by decide) (.stop _)
  have paid : LegalRun 55 [(89,51),A,E] [(110,195),E] 0 [195] :=
    .meet (s := (89,51)) (t := A) (tail := [E])
      (by decide) (by simp [JoinAllowed, A, held, Live]) last
  exact .meet (s := P) (t := Q) (tail := [A,E])
    (by decide) (by simp [JoinAllowed, P, Q, held, Live]) paid

/-- The full delivered stock and spoken words cannot determine whether
    the table was used. Both histories are legal on the same opening. -/
theorem no_use_decoder :
    ¬ ∃ read : List Slip → List Nat → Nat,
      ∀ n out words, LegalRun 55 opening out n words → read out words = n := by
  rintro ⟨read, correct⟩
  have yes := correct _ _ _ use_path
  have no := correct _ _ _ bypass_path
  omega

/-- The additional occurrences of A and P really permit the second
    use. Both calls cost actual successful ordinary moves. -/
theorem twice_path :
    LegalRun 55 (opening ++ [A,P]) [(195,110),(110,195)] 2 [195,195] := by
  have last : LegalRun 55 [(85,110),(110,195)] [(195,110),(110,195)] 0 [195] :=
    .walk (xs := [(85,110),(110,195)]) (s := (85,110)) (t := (195,110)) (tail := [(110,195)])
      (by decide) (by simp [held,Live]) (by decide) (.stop _)
  have secondSeat : LegalRun 55 [(55,55),E,(110,195)]
      [(195,110),(110,195)] 1 [195] :=
    .meet (s := (55,55)) (t := E) (tail := [(110,195)])
      (by decide) (by simp [JoinAllowed, Fits, E, held, Live, GuestAt]) last
  have secondTable : LegalRun 55 [(110,195),E,A,P]
      [(195,110),(110,195)] 1 [195] :=
    .meet (s := A) (t := P) (tail := [E,(110,195)])
      (by decide) (by simp [JoinAllowed, A, P, held, Live]) secondSeat
  have firstCall : LegalRun 55 [(110,85),E,A,P]
      [(195,110),(110,195)] 1 [195,195] :=
    .walk (xs := [(110,85),E,A,P]) (s := (110,85)) (t := (110,195)) (tail := [E,A,P])
      (by decide) (by simp [held,Live]) (by decide) secondTable
  have firstSeat : LegalRun 55 [(55,55),E,Q,A,P]
      [(195,110),(110,195)] 2 [195,195] :=
    .meet (s := (55,55)) (t := Q) (tail := [E,A,P])
      (by decide) (by simp [JoinAllowed, Fits, Q, held, Live, GuestAt]) firstCall
  exact .meet (s := A) (t := P) (tail := [E,Q,A,P])
    (by decide) (by simp [JoinAllowed, A, P, held, Live]) firstSeat

/-- Bypass the second table by joining A to E, then P, and calling 195. -/
private theorem six_second_bypass :
    LegalRun 55 [(110,195),E,A,P] [(195,110),(110,195)] 0 [195] := by
  have last : LegalRun 55 [(85,110),(110,195)] [(195,110),(110,195)] 0 [195] :=
    .walk (xs := [(85,110),(110,195)]) (s := (85,110)) (t := (195,110))
      (tail := [(110,195)]) (by decide) (by simp [held,Live]) (by decide) (.stop _)
  have paid : LegalRun 55 [(51,89),(110,195),P] [(195,110),(110,195)] 0 [195] :=
    .meet (s := P) (t := (51,89)) (tail := [(110,195)])
      (by decide) (by simp [JoinAllowed, P, held, Live]) last
  exact .meet (s := A) (t := E) (tail := [(110,195),P])
    (by decide) (by simp [JoinAllowed, A, E, held, Live]) paid

/-- Bypass both tables on the six original occurrences. The complete
    delivered stock and words are identical to twice_path. -/
theorem six_bypass_path :
    LegalRun 55 (opening ++ [A,P]) [(195,110),(110,195)] 0 [195,195] := by
  have firstCall : LegalRun 55 [(110,85),E,A,P]
      [(195,110),(110,195)] 0 [195,195] :=
    .walk (xs := [(110,85),E,A,P]) (s := (110,85)) (t := (110,195))
      (tail := [E,A,P]) (by decide) (by simp [held,Live]) (by decide) six_second_bypass
  have firstPaid : LegalRun 55 [(89,51),A,E,A,P]
      [(195,110),(110,195)] 0 [195,195] :=
    .meet (s := A) (t := (89,51)) (tail := [E,A,P])
      (by decide) (by simp [JoinAllowed, A, held, Live]) firstCall
  exact .meet (s := P) (t := Q) (tail := [A,E,A,P])
    (by decide) (by simp [JoinAllowed, P, Q, held, Live]) firstPaid

/-- Make and spend the first table, then bypass the second. -/
theorem six_one_path :
    LegalRun 55 (opening ++ [A,P]) [(195,110),(110,195)] 1 [195,195] := by
  have firstCall : LegalRun 55 [(110,85),E,A,P]
      [(195,110),(110,195)] 0 [195,195] :=
    .walk (xs := [(110,85),E,A,P]) (s := (110,85)) (t := (110,195))
      (tail := [E,A,P]) (by decide) (by simp [held,Live]) (by decide) six_second_bypass
  have firstSeat : LegalRun 55 [(55,55),E,Q,A,P]
      [(195,110),(110,195)] 1 [195,195] :=
    .meet (s := (55,55)) (t := Q) (tail := [E,A,P])
      (by decide) (by simp [JoinAllowed, Fits, Q, held, Live, GuestAt]) firstCall
  exact .meet (s := A) (t := P) (tail := [E,Q,A,P])
    (by decide) (by simp [JoinAllowed, A, P, held, Live]) firstSeat

/-- On this particular full delivery and speech, every count permitted
    by the opening stock bound is realized by a legal history. -/
theorem six_counts (n : Nat) :
    LegalRun 55 (opening ++ [A,P]) [(195,110),(110,195)] n [195,195] ↔ n ≤ 2 := by
  constructor
  · intro r
    exact twice_cap r.relax
  · intro h
    have casesN : n = 0 ∨ n = 1 ∨ n = 2 := by omega
    rcases casesN with rfl | rfl | rfl
    · exact six_bypass_path
    · exact six_one_path
    · exact twice_path

end Swirl.Spend
