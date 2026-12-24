import Lean
import Swirl

/- Read only the small executable terms below. Reject any unfamiliar head.
   The printer and the target languages are tested outside the Lean kernel. -/
open Lean Meta
namespace Export

partial def render (js : Bool) (expr : Expr) : MetaM String := do
  let sub := render js
  let bin := fun (op : String) a b => do return "(" ++ (← sub a) ++ op ++ (← sub b) ++ ")"
  let e := expr.consumeMData
  match e.getAppFn, e.getAppArgs.toList with
  | .fvar v, [] => return (← v.getUserName).toString
  | .const ``Prod.fst _, [_, _, a] => return (← sub a) ++ "[0]"
  | .const ``Prod.snd _, [_, _, a] => return (← sub a) ++ "[1]"
  | .const ``Prod.mk _, [_, _, a, b] =>
    let body := (← sub a) ++ ", " ++ (← sub b)
    return if js then "[" ++ body ++ "]" else "(" ++ body ++ ")"
  | .const ``LT.lt _, [_, _, a, b] => bin " < " a b
  | .const ``Eq _, [_, a, b] => bin (if js then " === " else " == ") a b
  | .const ``Ne _, [_, a, b] => bin (if js then " !== " else " != ") a b
  | .const ``Bool.and _, [a,b] => bin (if js then " && " else " and ") a b
  | .const ``HMod.hMod _, [_, _, _, _, a, b] => bin " % " a b
  | .const ``HAdd.hAdd _, [_, _, _, _, a, b] => bin " + " a b
  | .const ``HSub.hSub _, [ty, _, _, _, a, b] =>
    if ty.isConstOf ``Int then bin " - " a b
    else if ty.isConstOf ``Nat then
      if js then return s!"sub({← sub a}, {← sub b})"
      else return s!"max(0, {← bin " - " a b})"
    else throwError "Unsupported subtraction on {ty}"
  | .const ``OfNat.ofNat _, [_, .lit (.natVal n), _] =>
    if n == 0 || n == 6 then return toString n else throwError "Unknown literal {n}"
  | .const ``And _, [a,b] => bin (if js then " && " else " and ") a b
  | .const ``Or _, [a,b] => bin (if js then " || " else " or ") a b
  | .const ``Decidable.decide _, [a, _] => sub a
  | .const ``ite _, [_, c, _, a, b] =>
    if js then return s!"({← sub c} ? {← sub a} : {← sub b})"
    else return s!"({← sub a} if {← sub c} else {← sub b})"
  | .const ``Option.some _, [_, a] => sub a
  | .const ``Option.none _, [_] => return if js then "null" else "None"
  | .const ``List.cons _, _ =>
    let mut xs := e
    let mut items := #[]
    while xs.isAppOfArity ``List.cons 3 do
      items := items.push (← sub xs.getAppArgs[1]!)
      xs := xs.getAppArgs[2]!
    unless xs.isAppOf ``List.nil do throwError "A literal list was expected"
    return "[" ++ String.intercalate ", " items.toList ++ "]"
  | _, _ => throwError "No printer for {e} ({e.getAppFn})"

def roots : List Name := [``Swirl.move, ``Swirl.join, ``Swirl.admissible,
  ``Swirl.Meeting.thirteenGate, ``Swirl.Meeting.thirteenPieces, ``Swirl.Meeting.gliderPieces,
  ``Swirl.Contact.admits]

def source (js : Bool) : MetaM String := do
  let header := "Generated from Lean by formal/Emit.lean. Run python3 formal/check.py --write."
  let mut src := if js then
      "// " ++ header ++ "\nconst Slips = (() => {\n  'use strict';\n  const sub = (a, b) => a < b ? a-a : a-b;\n"
    else "# " ++ header ++ "\n"
  let mut names := #[]
  -- The grip has a Python experiment only. Keep the browser editions unchanged.
  let extra := if js then [] else
    [``Swirl.Grip.image, ``Swirl.Grip.touches, ``Swirl.Grip.beside, ``Swirl.Room.accepts,
     ``Swirl.Knock.matchesPair, ``Swirl.Side.writtenLeft, ``Swirl.Side.seats]
  for root in roots ++ extra do
    let some term := (← getConstInfo root).value? | throwError "No definition for {root}"
    let name := root.getString!
    names := names.push name
    let (args, body) ← lambdaTelescope term fun args e => do
      let vars ← args.mapM (render js)
      return (String.intercalate ", " vars.toList, ← render js e)
    if js then src := src ++ "  const " ++ name ++ " = (" ++ args ++ ") => " ++ body ++ ";\n"
    else src := src ++ "\n\ndef " ++ name ++ "(" ++ args ++ "):\n    return " ++ body ++ "\n"
  if js then
    src := src ++ "  return {" ++ String.intercalate ", " names.toList ++ "};\n})();\n"
      ++ "if (typeof module !== 'undefined') module.exports = Slips;\n"
  return src

/- Export the complete finite card reader. Neither the openings nor
   a trace of their offers belongs in this table. -/
open Swirl.Renew

def memoryName : Memory → String
  | .fresh => "fresh"
  | .seekTwo => "seekTwo"
  | .sawTwo => "sawTwo"
  | .twoReady => "twoReady"
  | .seekThree => "seekThree"
  | .sawThree => "sawThree"
  | .threeReady => "threeReady"
  | .turned => "turned"

def receipts : Json :=
  let states : List Memory := [.fresh, .seekTwo, .sawTwo, .twoReady, .seekThree,
    .sawThree, .threeReady, .turned]
  let cards : List Card := [.blank,.two,.three,.both]
  Json.mkObj (states.map fun s =>
    (memoryName s, toJson (cards.map fun k =>
      let (nextState,offer) := Swirl.Renew.read s k
      (memoryName nextState,offer))))

#eval show MetaM Unit from do
  IO.println (Json.mkObj [("python", toJson (← source false)), ("js", toJson (← source true)),
    ("receipts",toJson (receipts.compress ++ "\n"))]).compress
end Export
