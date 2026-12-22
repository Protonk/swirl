import Swirl.Slip

namespace Swirl.Nine

/- Prediction, recorded before checking: the two orders of joining the
   three original slips both deliver (13,8), although the first joined
   pair differs. A move on the first join increases a column, so neither
   moved route can return to (13,8) on the same stock. An extra unit in
   the unused piece may conceal that difference. With positive total-seven
   pieces, a lone piece remains at total seven or gains at least four on
   its first move; a join has total at least fourteen. No call can be nine. -/

/-- A plan on a nonempty list of original slip occurrences. Joining
    concatenates the two lists of occurrences in its index. Using
    equal-valued slips twice requires two occurrences. -/
inductive Program : List Slip → Type where
  | piece (s : Slip) : Program [s]
  | join {xs ys : List Slip} : Program xs → Program ys → Program (xs ++ ys)
  | step {xs : List Slip} : Program xs → Program xs

/-- Delivery is just the resulting slip, or a failed move. -/
def Program.run : {xs : List Slip} → Program xs → Option Slip
  | _, .piece s => some s
  | _, .join p q => do
      let s ← p.run
      let t ← q.run
      return Swirl.join s t
  | _, .step p => p.run.bind Swirl.move

/-- A property of the investigator's plan, not part of the delivery. -/
def Program.hasMove : {xs : List Slip} → Program xs → Bool
  | _, .piece _ => false
  | _, .join p q => p.hasMove || q.hasMove
  | _, .step _ => true

def stock : List Slip → Slip
  | [] => (0,0)
  | s :: rest => Swirl.join s (stock rest)

def PositiveStock (xs : List Slip) : Prop := ∀ s ∈ xs, Positive s

def ColumnsLE (s t : Slip) : Prop := s.1 ≤ t.1 ∧ s.2 ≤ t.2

def SomeColumnLT (s t : Slip) : Prop := s.1 < t.1 ∨ s.2 < t.2

theorem stock_append (xs ys : List Slip) :
    stock (xs ++ ys) = Swirl.join (stock xs) (stock ys) := by
  induction xs with
  | nil => simp [stock, Swirl.join]
  | cons s xs ih => simp [stock, ih, Swirl.join, Nat.add_assoc]

theorem positive_move_increases {s t : Slip}
    (hp : Positive s) (hm : Swirl.move s = some t) :
    Positive t ∧ ColumnsLE s t ∧ SomeColumnLT s t := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [Swirl.move, hab] at hm
    subst t
    simp [Positive, ColumnsLE, SomeColumnLT] at hp ⊢
    omega
  · by_cases hba : b < a
    · simp [Swirl.move, hab, hba] at hm
      subst t
      simp [Positive, ColumnsLE, SomeColumnLT] at hp ⊢
      omega
    · simp [Swirl.move, hab, hba] at hm

/-- Successful deliveries preserve positivity and dominate the entire
    opening stock in both columns. A plan containing a move has a
    strict increase in some column. Pure joins preserve both exactly. -/
theorem stock_account {xs : List Slip} (p : Program xs) {out : Slip}
    (hp : PositiveStock xs) (hr : p.run = some out) :
    Positive out ∧ ColumnsLE (stock xs) out ∧
      (p.hasMove = true → SomeColumnLT (stock xs) out) ∧
      (p.hasMove = false → stock xs = out) := by
  induction p generalizing out with
  | piece s =>
    simp [Program.run] at hr
    subst out
    have h := hp s (by simp)
    simp [stock, Swirl.join, Program.hasMove, ColumnsLE, h]
  | @join xs ys p q ihp ihq =>
    have hpx : PositiveStock xs := fun s hs => hp s (List.mem_append_left ys hs)
    have hpy : PositiveStock ys := fun s hs => hp s (List.mem_append_right xs hs)
    cases hpRun : p.run with
    | none => simp [Program.run, hpRun] at hr
    | some a =>
      cases hqRun : q.run with
      | none => simp [Program.run, hpRun, hqRun] at hr
      | some b =>
        simp [Program.run, hpRun, hqRun] at hr
        subst out
        obtain ⟨ha, hla, hsa, hea⟩ := ihp hpx hpRun
        obtain ⟨hb, hlb, hsb, heb⟩ := ihq hpy hqRun
        rw [stock_append]
        refine ⟨?_, ?_, ?_, ?_⟩
        · unfold Positive Swirl.join at *
          omega
        · unfold ColumnsLE Swirl.join at *
          omega
        · simp [Program.hasMove]
          intro hm
          rcases hm with hm | hm
          · have hs := hsa hm
            unfold ColumnsLE SomeColumnLT Swirl.join at *
            omega
          · have hs := hsb hm
            unfold ColumnsLE SomeColumnLT Swirl.join at *
            omega
        · simp [Program.hasMove]
          intro hpm hqm
          rw [hea hpm, heb hqm]
  | @step xs p ih =>
    cases hpRun : p.run with
    | none => simp [Program.run, hpRun] at hr
    | some a =>
      simp [Program.run, hpRun] at hr
      obtain ⟨ha, hla, _, _⟩ := ih hp hpRun
      obtain ⟨ho, hlo, hso⟩ := positive_move_increases ha hr
      refine ⟨ho, ?_, ?_, ?_⟩
      · unfold ColumnsLE at *
        omega
      · intro _
        unfold ColumnsLE SomeColumnLT at *
        omega
      · simp [Program.hasMove]

theorem no_loss {xs : List Slip} (p : Program xs) {out : Slip}
    (hp : PositiveStock xs) (hr : p.run = some out) :
    ColumnsLE (stock xs) out := (stock_account p hp hr).2.1

theorem move_makes_strict {xs : List Slip} (p : Program xs) {out : Slip}
    (hp : PositiveStock xs) (hr : p.run = some out) (hm : p.hasMove = true) :
    SomeColumnLT (stock xs) out := (stock_account p hp hr).2.2.1 hm

theorem pure_joins_preserve {xs : List Slip} (p : Program xs) {out : Slip}
    (hp : PositiveStock xs) (hr : p.run = some out) (hm : p.hasMove = false) :
    stock xs = out := (stock_account p hp hr).2.2.2 hm

/-- The sum after a successful move increases by the retained entry. -/
theorem move_total {s t : Slip} (hm : Swirl.move s = some t) :
    t.1 + t.2 = s.1 + s.2 + max s.1 s.2 := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [Swirl.move, hab] at hm
    subst t
    simp [Nat.max_eq_right (Nat.le_of_lt hab)]
  · by_cases hba : b < a
    · simp [Swirl.move, hab, hba] at hm
      subst t
      simp [Nat.max_eq_left (Nat.le_of_lt hba)] <;> omega
    · simp [Swirl.move, hab, hba] at hm

def SevenStock (xs : List Slip) : Prop :=
  ∀ s ∈ xs, Positive s ∧ s.1 + s.2 = 7

/-- A positive total-seven opening piece cannot reach totals 8, 9 or
    10. This gap holds after every successful subplan. -/
theorem seven_gap {xs : List Slip} (p : Program xs) {out : Slip}
    (hp : SevenStock xs) (hr : p.run = some out) :
    out.1 + out.2 = 7 ∨ 11 ≤ out.1 + out.2 := by
  induction p generalizing out with
  | piece s =>
    simp [Program.run] at hr
    subst out
    exact Or.inl (hp s (by simp)).2
  | @join xs ys p q ihp ihq =>
    have hpx : SevenStock xs := fun s hs => hp s (List.mem_append_left ys hs)
    have hpy : SevenStock ys := fun s hs => hp s (List.mem_append_right xs hs)
    cases hpRun : p.run with
    | none => simp [Program.run, hpRun] at hr
    | some a =>
      cases hqRun : q.run with
      | none => simp [Program.run, hpRun, hqRun] at hr
      | some b =>
        simp [Program.run, hpRun, hqRun] at hr
        subst out
        have ha := ihp hpx hpRun
        have hb := ihq hpy hqRun
        right
        simp [Swirl.join]
        omega
  | @step xs p ih =>
    cases hpRun : p.run with
    | none => simp [Program.run, hpRun] at hr
    | some a =>
      simp [Program.run, hpRun] at hr
      have ha := ih hp hpRun
      have hleft := Nat.le_max_left a.1 a.2
      have hright := Nat.le_max_right a.1 a.2
      right
      rw [move_total hr]
      omega

/-- The next move on any delivered slip, if it exists, cannot call
    nine. This applies to the delivered child of every move in a plan. -/
theorem no_call_nine {xs : List Slip} (p : Program xs) {out : Slip}
    (hp : SevenStock xs) (hr : p.run = some out) :
    out.1 + out.2 ≠ 9 := by
  have h := seven_gap p hp hr
  omega

/-- A later operation supplied just the delivered slip cannot retrieve
    the earlier plan. The suffix can be any function of that slip,
    including a fixed continuation using further independent pieces. -/
theorem common_suffix {xs ys : List Slip} (p : Program xs) (q : Program ys)
    (h : p.run = q.run) (suffix : Slip → Option Slip) :
    p.run.bind suffix = q.run.bind suffix := by rw [h]

theorem failed_suffix {xs : List Slip} (p : Program xs)
    (h : p.run = none) (suffix : Slip → Option Slip) :
    p.run.bind suffix = none := by simp [h]

/-- Separate deliveries use distinct occurrences from xs ++ ys.
    The witness uses only its reserved list ys and its fixed program.
    Failure in one delivery does not change the other delivery. -/
def separate {xs ys : List Slip} (target : Program xs) (witness : Program ys) :
    Option Slip × Option Slip := (target.run, witness.run)

theorem separate_witness_independent {xs ys : List Slip}
    (p q : Program xs) (witness : Program ys) :
    (separate p witness).2 = (separate q witness).2 := rfl

theorem same_delivery_with_witness {xs xs' ys : List Slip}
    (p : Program xs) (q : Program xs') (witness : Program ys)
    (h : p.run = q.run) :
    separate p witness = separate q witness := by simp [separate, h]

def leftFirst : Program [(5,2),(4,3),(4,3)] :=
  .join (.join (.piece (5,2)) (.piece (4,3))) (.piece (4,3))

def rightFirst : Program [(5,2),(4,3),(4,3)] :=
  .join (.piece (5,2)) (.join (.piece (4,3)) (.piece (4,3)))

def leftMove : Program [(5,2),(4,3),(4,3)] :=
  .join (.step (.join (.piece (5,2)) (.piece (4,3)))) (.piece (4,3))

def rightMove : Program [(5,2),(4,3),(4,3)] :=
  .join (.piece (5,2)) (.step (.join (.piece (4,3)) (.piece (4,3))))

def rightSpoof : Program [(5,3),(4,3),(4,3)] :=
  .join (.piece (5,3)) (.step (.join (.piece (4,3)) (.piece (4,3))))

example : (Program.join (.piece (5,2)) (.piece (4,3))).run = some (9,5) := by decide
example : (Program.join (.piece (4,3)) (.piece (4,3))).run = some (8,6) := by decide
example : leftFirst.run = some (13,8) := by decide
example : rightFirst.run = some (13,8) := by decide

example : (Program.step (Program.join (.piece (5,2)) (.piece (4,3)))).run =
    some (9,14) := by decide
example : (Program.step (Program.join (.piece (4,3)) (.piece (4,3)))).run =
    some (8,14) := by decide
example : leftMove.run = some (13,17) := by decide
example : rightMove.run = some (13,16) := by decide
example : leftMove.run.bind Swirl.move = some (30,17) := by decide
example : rightMove.run.bind Swirl.move = some (29,16) := by decide
example : rightSpoof.run = leftMove.run := by decide

end Swirl.Nine
