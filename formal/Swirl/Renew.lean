import Swirl.FreeRoad

namespace Swirl.Renew
open Occasion Late Quiet FreeRoad

/- No unaccepted move is undone. A receipt is available on a successful
   move only. Declining spends the offer and leaves the new memory.
   Two different histories of the marks will matter indefinitely. -/

inductive Card where
  | blank | two | three | both
  deriving Repr, DecidableEq

inductive Memory where
  | fresh | seekTwo | sawTwo | twoReady | seekThree | sawThree | threeReady | turned
  deriving Repr, DecidableEq

open Memory Card

def card (w : Nat) : Card :=
  if w % 2 = 0 then (if w % 3 = 0 then both else two)
  else (if w % 3 = 0 then three else blank)

/-- Keep the first single mark and seek that order of two singles, then a
    blank. On the threes route a double mark turns the token over. -/
def read : Memory → Card → Memory × Bool
  | fresh, two => (sawTwo,false)
  | fresh, three => (sawThree,false)
  | fresh, _ => (fresh,false)
  | seekTwo, two | sawTwo, two | twoReady, two => (sawTwo,false)
  | sawTwo, three => (twoReady,false)
  | twoReady, blank => (seekTwo,true)
  | seekTwo, _ | sawTwo, _ | twoReady, _ => (seekTwo,false)
  | turned, both => (seekThree,false)
  | turned, _ => (turned,false)
  | _, both => (turned,false)
  | _, three => (sawThree,false)
  | sawThree, two => (threeReady,false)
  | threeReady, blank => (seekThree,true)
  | _, _ => (seekThree,false)

def step (memory : Memory) (s : Slip) : Option (Slip × Memory × Bool) := do
  let t ← move s
  return (t, read memory (card (word s)))

/- The remainder pair below belongs to the proof. The operator only
   receives the current card. Index by completed solo moves for inspection. -/

structure View where
  low : Nat
  high : Nat
  memory : Memory
  offer : Bool
  deriving Repr, DecidableEq

def view (s : Slip) (state : Memory × Bool) : View :=
  ⟨min s.1 s.2 % 6, max s.1 s.2 % 6, state.1, state.2⟩

def next (v : View) : View :=
  let w := (v.low + v.high) % 6
  let state := read v.memory (card w)
  ⟨v.high,w,state.1,state.2⟩

def trace (o : Opening) : Nat → View
  | 0 => view o.slip (fresh,false)
  | n+1 => next (trace o n)

theorem card_mod (w : Nat) : card (w % 6) = card w := by
  have h : w%6%2 = w%2 := by omega
  have k : w%6%3 = w%3 := by omega
  simp [card,h,k]

theorem view_move (mem : Memory) (flag : Bool) {s t : Slip}
    (hl : Live s) (h : move s = some t) :
    next (view s (mem,flag)) = view t (read mem (card (word s))) := by
  have e : (min s.1 s.2 % 6 + max s.1 s.2 % 6) % 6 = word s % 6 := by
    rw [← Nat.add_mod]
    unfold word
    omega
  simp only [next,view,e,card_mod]
  have atWord := positive_move_at hl.1 hl.2.1 h
  have maxeq := guestAt_max atWord
  have mineq : min t.1 t.2 = max s.1 s.2 := by
    unfold move at h
    split at h
    · simp at h; subst t; simp; omega
    · split at h
      · simp at h; subst t; simp; omega
      · contradiction
  rw [maxeq,mineq]
  rfl

theorem follows {o : Opening} {s : Slip} {n : Nat} (h : advance n o.slip = some s) :
    trace o n = view s ((trace o n).memory,(trace o n).offer) := by
  induction n generalizing s with
  | zero => simp [advance] at h; subst s; rfl
  | succ n ih =>
    obtain ⟨t,ht,lt⟩ := advance_live n (opening_live o)
    rw [← RoadGap.advance_comp,ht] at h
    have hm : move t = some s := by simpa [advance] using h
    have h' : trace o (n+1) = view s (read (trace o n).memory (card (word t))) := by
      exact (congrArg next (ih ht)).trans (view_move _ _ lt hm)
    rw [h']
    rfl

theorem step_trace (o : Opening) {s t : Slip} {n : Nat}
    (hs : advance n o.slip = some s) (h : move s = some t) :
    step (trace o n).memory s =
      some (t,(trace o (n+1)).memory,(trace o (n+1)).offer) := by
  obtain ⟨u,hu,lu⟩ := advance_live n (opening_live o)
  rw [hs] at hu
  cases hu
  have hv : trace o (n+1) = view t (read (trace o n).memory (card (word s))) :=
    (congrArg next (follows hs)).trans (view_move _ _ lu h)
  rw [hv]
  simp [step,h,view]

theorem cycle (o : Opening) (n : Nat) : trace o (4+n+24) = trace o (4+n) := by
  induction n with
  | zero => cases o <;> decide
  | succ n ih =>
    rw [Nat.add_succ 4 n, Nat.succ_add (4+n) 24]
    exact congrArg next ih

theorem reduce_cycle (o : Opening) (n : Nat) :
    trace o (4+n) = trace o (4+n%24) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases small : n < 24
    · rw [Nat.mod_eq_of_lt small]
    · calc
        _ = trace o (4+(n-24)+24) := by rw [show 4+(n-24)+24 = 4+n by omega]
        _ = trace o (4+(n-24)) := cycle _ _
        _ = _ := by rw [ih (n-24) (by omega), show (n-24)%24 = n%24 by omega]

theorem small_trace (o : Opening) :
    ∀ i : Fin 24, (trace o (4+i.val)).offer = true ↔
      i.val = 0 ∨ (o.data = 33 ∧ i.val = 12) := by
  cases o <;> decide +kernel

/-- The counts are consequences of the card rule on the four openings. -/
theorem when_offered (o : Opening) (n : Nat) :
    (trace o n).offer = true ↔ 4 ≤ n ∧
      ((n-4)%24 = 0 ∨ (o.data = 33 ∧ (n-4)%24 = 12)) := by
  by_cases h : 4 ≤ n
  · obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le h
    rw [reduce_cycle, Nat.add_sub_cancel_left]
    exact (small_trace o ⟨k%24,by omega⟩).trans (iff_and_self.mpr fun _ => h)
  · have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by omega
    rcases this with rfl | rfl | rfl | rfl <;> cases o <;> decide

theorem renewed (o : Opening) (n : Nat) :
    ∃ j, n < j ∧ j ≤ n+24 ∧ (trace o j).offer = true := by
  refine ⟨4 + 24*((n+20)/24), by omega, by omega, ?_⟩
  rw [when_offered]
  omega

abbrev good (o : Opening) (v : View) (c : Nat) : Prop :=
  (((v.low+c)%2 = 0 ∧ (v.high+c)%2 = 0) ↔ o.data = 33) ∧
  (((v.low+c)%3 = 0 ∧ (v.high+c)%3 = 0) ↔ o.data = 34)

theorem good_offer (o : Opening) (n c : Nat)
    (ho : (trace o n).offer = true) (hc : c = 5 ∨ c = 11) :
    good o (trace o n) c := by
  obtain ⟨hn,hs⟩ := (when_offered o n).mp ho
  rw [show n = 4+(n-4) by omega, reduce_cycle]
  rcases hs with h | ⟨hd,h⟩
  · rw [h]
    rcases hc with rfl | rfl <;> cases o <;> decide
  · rw [h]
    cases o <;> simp [Opening.data] at hd <;> rcases hc with rfl | rfl <;> decide

/-- Apply FreeRoad.delivery to any two actual acceptances. No comparison
    of the two indices is supplied to either traveller. -/
theorem licensed_offer (o : Opening) {n : Nat} {s : Slip}
    (h : advance n o.slip = some s) (ho : (trace o n).offer = true) :
    licensed o n s := by
  have := (when_offered o n).mp ho
  refine ⟨by omega, h, ?_⟩
  intro c hc
  have g := good_offer o n c ho hc
  rw [follows h] at g
  simp only [view, good, divisible, join] at g ⊢
  by_cases le : s.1 ≤ s.2
  · rw [Nat.min_eq_left le, Nat.max_eq_right le] at g
    omega
  · have he : s.2 ≤ s.1 := by omega
    rw [Nat.min_eq_right he, Nat.max_eq_left he] at g
    omega

end Swirl.Renew
