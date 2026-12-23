import Swirl.Receipt

namespace Swirl.Third
open Receipt ThreeHands

/- Prediction: the third contact can leave the right hand either
   ready for its second move or pending with that move already paid.
   The even tag permits the same two parity marks on each of the
   three legal first-pair routes, but may leave a spare.
   Copying a description can counterfeit an exact-number record. -/

/-- The actual move and contact, with the word retained by the
    investigator before its projection to parity. -/
def hear (h : Hand) : Option (Nat × Bool × Hand) := do
  let s ← match h with
    | .readyFirst s | .readySecond s => some s
    | _ => none
  let p ← h.produce
  let (b,q) ← p.useReceipt
  return (s.1+s.2,b,q)

def timing (made : Bool) : Option (List Bool × World) := do
  let (_,a,l) ← hear (.readyFirst (paid false false))
  let (_,b,r) ← hear (.readyFirst (paid true false))
  let r ← if made then r.produce else some r
  let (_,c,l) ← hear l
  return ([a,b,c],(l,r))

theorem timing_cuts :
    timing false = some ([false,false,false],
      (.finished (330,206),.readySecond (158,82))) ∧
    timing true = some ([false,false,false],
      (.finished (330,206),.secondPending false (158,240))) := by decide

theorem right_waits :
    (Hand.readySecond (158,82)).produce = some (.secondPending false (158,240)) ∧
    (Hand.secondPending false (158,240)).produce = none ∧
    (Hand.secondPending false (158,240)).furtherWork = none ∧
    (Hand.secondPending false (158,240)).useReceipt =
      some (false,.finished (158,240)) ∧
    (Hand.finished (158,240)).furtherWork = some (.finished (398,240)) := by decide

inductive FirstPair where
  | payment | tagArrival | payArrival
  deriving DecidableEq

def firstPair (p : FirstPair) (j : Bool) : Slip × Slip :=
  match p with
  | .payment => ((34,21),(12,6))
  | .tagArrival => ((12,6),arrival j)
  | .payArrival => ((34,21),arrival j)

def spare (p : FirstPair) (j : Bool) : Slip :=
  match p with
  | .payment => arrival j
  | .tagArrival => (34,21)
  | .payArrival => (12,6)

def initialJoin (p : FirstPair) (j : Bool) : Slip :=
  join (firstPair p j).1 (firstPair p j).2

def freeStart (p : FirstPair) (j : Bool) : Slip × Option Slip :=
  match p with
  | .payArrival => (initialJoin p j,some (spare p j))
  | _ => (join (initialJoin p j) (spare p j),none)

/-- The first join always spends two held slips. The third slip can
    join in the first two routes, because their first result holds.
    In the third route it stays unused. -/
theorem first_legal (p : FirstPair) (j : Bool) :
    held (firstPair p j).1 ∧ held (firstPair p j).2 ∧ held (spare p j) ∧
    (held (initialJoin p j) ↔ p ≠ .payArrival) := by
  cases p <;> cases j <;> simp [firstPair, spare, initialJoin, arrival, held, Live, join]

def freeRoute (p : FirstPair) (j : Bool) :
    Option (List Nat × List Bool × Hand × Option Slip) := do
  let (s,unused) := freeStart p j
  let (a,x,h) ← hear (.readyFirst s)
  let (b,y,h) ← hear h
  return ([a,b],[x,y],h,unused)

theorem free_routes (p : FirstPair) (j : Bool) :
    freeRoute p j = some (
      (if p = .payArrival then (if j then [195,305] else [140,216])
        else (if j then [213,329] else [158,240])),
      [j,j],
      .finished (if p = .payArrival then (if j then (195,305) else (140,216))
        else (if j then (213,329) else (158,240))),
      if p = .payArrival then some (12,6) else none) := by
  cases p <;> cases j <;> decide

/-- In the echo branch, the second number is a description replay.
    The right original slip remains idle; no contact or move is
    pretended to happen there. -/
def exactTrial (echo : Bool) : Option (List Nat × World) := do
  let (a,_,l) ← hear (.readyFirst (paid true false))
  let r := Hand.readyFirst (paid true echo)
  let pair : Nat × Hand ← if echo then some (a,r) else
    (hear r).map (fun (b,_,r) => (b,r))
  let (b,r) := pair
  let (c,_,l) ← hear l
  return ([a,b,c],(l,r))

theorem exact_collision :
    exactTrial false = some ([158,158,240],
      (.finished (158,240),.readySecond (158,82))) ∧
    exactTrial true = some ([158,158,240],
      (.finished (158,240),.readyFirst (97,116))) := by decide

theorem larger_increases {s t : Slip} (hp : Positive s) (hm : move s = some t) :
    max s.1 s.2 < max t.1 t.2 := by
  rw [guestAt_max (positive_move_at hp.1 hp.2 hm)]
  have hl := hp.1
  have hr := hp.2
  omega

end Swirl.Third
