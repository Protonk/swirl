import Swirl.Meeting
import Swirl.Contact

namespace Swirl.Paper

structure Table where
  word : Nat
  guest : Option Slip := none
  deriving DecidableEq, Repr

structure Field where
  tables : List Table
  queue : List Slip
  deriving DecidableEq, Repr

/-- Find the oldest matching table, retaining both surrounding lists. -/
def locate (word : Nat) : List Table → Option (List Table × Table × List Table)
  | [] => none
  | t :: rest =>
    if t.word = word then some ([], t, rest)
    else (locate word rest).map fun (before, chosen, after) => (t :: before, chosen, after)

def call (f : Field) : Option (Nat × Bool × Field) := do
  let s :: rest := f.queue | none
  let guest ← move s
  let word := s.1 + s.2
  match locate word f.tables with
  | none => some (word, false, ⟨f.tables, rest ++ [guest]⟩)
  | some (before, t, after) =>
    match t.guest with
    | none => some (word, true, ⟨before ++ [⟨word, some guest⟩] ++ after, rest⟩)
    | some first =>
      let next := Meeting.complete .glider word first guest
      let tables := before ++ after ++ (next.table.toList.map fun n => ⟨n, none⟩)
      some (word, true, ⟨tables, rest ++ next.queue⟩)

def trace : Nat → Field → List (Nat × Bool × Field)
  | 0, _ => []
  | n+1, f =>
    match call f with
    | none => []
    | some (word, contact, next) => (word, contact, next) :: trace n next

def opening (swapped reverse : Bool) : Field :=
  ⟨(if swapped then [⟨34,none⟩,⟨21,none⟩] else [⟨21,none⟩,⟨34,none⟩]) ++
    [⟨17,none⟩,⟨13,none⟩],
    if reverse then [(5,8),(8,9)] else [(8,9),(5,8)]⟩

def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n+2 => fib n + fib (n+1)

def visit (word index : Nat) : Contact.Visit :=
  ⟨word, fib index, fib (index+1), index⟩

def intervalAux (word : Nat) : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, index => index
  | fuel+1, lower, upper, index =>
    if upper ≤ word then intervalAux word fuel upper (lower+upper) (index+1)
    else index

def interval (word : Nat) : Nat :=
  intervalAux word (word+1) 1 2 2

def firstTwo (f : Field) : List (Nat × Option Contact.Visit) :=
  (trace 2 f).zipIdx.map fun ((word, contact, _), i) =>
    (i+1, if contact then some (visit word (interval word)) else none)

theorem locate_below (word : Nat) (tables : List Table)
    (h : ∀ t ∈ tables, t.word < word) : locate word tables = none := by
  induction tables with
  | nil => rfl
  | cons t rest ih =>
    have ht := h t (by simp)
    have hr : ∀ u ∈ rest, u.word < word := by
      intro u hu
      exact h u (by simp [hu])
    simp [locate, Nat.ne_of_lt ht, ih hr]

/-- A table below every outgoing word cannot intercept a call. -/
def Below (f : Field) : Prop :=
  ∀ t ∈ f.tables, ∀ s ∈ f.queue, t.word < s.1+s.2

theorem move_sum_nondecreasing {s t : Slip} (h : move s = some t) :
    s.1+s.2 ≤ t.1+t.2 := by
  rcases s with ⟨a,b⟩
  simp [move] at h
  split at h
  · simp only [Option.some.injEq] at h
    subst t
    simp
  · split at h
    · simp only [Option.some.injEq] at h
      subst t
      simp
    · contradiction

theorem call_below (f : Field) (h : Below f) :
    call f = match f.queue with
      | [] => none
      | s::rest => (move s).map fun guest => (s.1+s.2, false, ⟨f.tables, rest ++ [guest]⟩) := by
  cases f with
  | mk tables queue =>
    cases queue with
    | nil => rfl
    | cons s rest =>
      have ht : ∀ t ∈ tables, t.word < s.1+s.2 := by
        intro t hm
        exact h t hm s (by simp)
      simp [call, locate_below _ _ ht]
      cases move s <;> rfl

theorem below_preserved (f : Field) (h : Below f) (word : Nat) (contact : Bool)
    (next : Field) (hc : call f = some (word, contact, next)) :
    Below next ∧ contact = false ∧ next.tables = f.tables := by
  rw [call_below f h] at hc
  cases hq : f.queue with
  | nil => simp [hq] at hc
  | cons s rest =>
    simp [hq] at hc
    cases hm : move s with
    | none => simp [hm] at hc
    | some guest =>
      rw [hm] at hc
      obtain ⟨a,b,hguest,hw,hb,hn⟩ := hc
      simp at hguest
      subst guest; subst word; subst contact; subst next
      refine ⟨?_,rfl,rfl⟩
      intro t ht u hu
      simp at hu
      rcases hu with hr | rfl
      · exact h t ht u (by simp [hq, hr])
      · exact Nat.lt_of_lt_of_le (h t ht s (by simp [hq])) (move_sum_nondecreasing hm)

def words (n : Nat) (f : Field) : List Nat :=
  (trace n f).map fun (word, _, _) => word

theorem below_same_words (n : Nat) (f g : Field) (hf : Below f) (hg : Below g)
    (hq : f.queue = g.queue) : words n f = words n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    rw [show words (n+1) f = (match call f with
      | none => []
      | some (w, _, next) => w :: words n next) by simp [words, trace]; cases call f <;> rfl]
    rw [show words (n+1) g = (match call g with
      | none => []
      | some (w, _, next) => w :: words n next) by simp [words, trace]; cases call g <;> rfl]
    rw [call_below f hf, call_below g hg, ← hq]
    cases h : f.queue with
    | nil => rfl
    | cons s rest =>
      cases hm : move s with
      | none => simp [hm]
      | some guest =>
        simp only [hm, Option.map_some]
        congr 1
        apply ih
        · exact (below_preserved f hf (s.1+s.2) false _ (by simp [call_below f hf, h, hm])).1
        · exact (below_preserved g hg (s.1+s.2) false _ (by simp [call_below g hg, ← hq, h, hm])).1
        · rfl

example : words 2 (opening false false) = [17,13] := by decide
example : words 2 (opening false true) = [13,17] := by decide
example : (trace 2 (opening true false)).map (fun (w,c,_) => (w,c)) = [(17,true),(13,true)] := by decide
example : fib 7 = 13 ∧ fib 8 = 21 ∧ interval 13 = 7 ∧ interval 17 = 7 := by decide
example : ((trace 2 (opening false false)).getLast?).map (fun (_,_,f) => f) = ((trace 2 (opening false true)).getLast?).map (fun (_,_,f) => f) := by decide
example : Contact.receiver (firstTwo (opening false false)) = true := by decide
example : Contact.receiver (firstTwo (opening true false)) = true := by decide
example : Contact.receiver (firstTwo (opening false true)) = false := by decide

-- An empty table is not necessarily idle. At a duplicated address, the
-- oldest matching table can change the next arithmetic continuation.
example : words 2 ⟨[⟨13,none⟩,⟨13,some (13,8)⟩],[(8,5)]⟩ = [13] := by decide
example : words 2 ⟨[⟨13,some (13,8)⟩,⟨13,none⟩],[(8,5)]⟩ = [13,13] := by decide

end Swirl.Paper
