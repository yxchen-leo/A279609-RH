/- Inspect constant references inside the compiled project. This is a dependency
audit of Lean expressions, separate from kernel replay. -/
module

import Lean.CoreM
import Lean.Util.FoldConsts

open Lean

abbrev Project := Std.HashMap Name ConstantInfo

/-- Follow type and value references until the project boundary. -/
def reachable (project : Project) (roots : List Name) : IO (Std.HashSet Name) := do
  let mut seen := {}
  let mut todo := roots.toArray
  for n in roots do
    unless project.contains n do
      throw (IO.userError s!"Missing audit root {n}")
  while let some n := todo.back? do
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if let some ci := project[n]? then
      for ref in ci.getUsedConstantsAsSet do
        todo := todo.push ref
  return seen

def inspect (project : Project) (roots required forbidden : List Name) : IO Unit := do
  let refs ← reachable project roots
  for n in required do
    unless project.contains n && refs.contains n do
      throw (IO.userError s!"Expected reference to {n} from {roots}")
  for n in forbidden do
    unless project.contains n do throw (IO.userError s!"Unknown dependency {n}")
    if refs.contains n then throw (IO.userError s!"Unexpected dependency {n} from {roots}")

public def main (args : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  let (modules, rest) := args.span (· != "--targets")
  let targets := (rest.drop 1).map String.toName
  unless targets.length == 13 && targets.Nodup do
    throw (IO.userError "Expected thirteen distinct target names")
  let mut project : Project := {}
  -- Read all parts as in GroupReplay, including private proof bodies.
  for name in modules do
    let f ← findOLean name.toName
    let mut paths := #[f]
    for level in [OLeanLevel.server, OLeanLevel.private] do
      let path := level.adjustFileName f
      if ← path.pathExists then paths := paths.push path
    let parts ← readModuleDataParts paths
    if h : parts.size = 0 then throw (IO.userError s!"Missing data for {name}") else
      let data := parts[parts.size-1].1
      for n in data.constNames, ci in data.constants do
        project := project.insert n ci
  -- Positive controls distinguish a missing body from a genuine absence.
  let recorded := [`A279609Product.multipliers, `A279609Product.blocks, `A279609Trace.endpoint,
    `A279609Replay.codes, `A279609Replay.certWords]
  let answer := [`A279609Table.separation, `A279609Table.margin]
  let oldTable := [`A279609History.observed, `A279609History.differences]
  inspect project [`A279609Queue.enumerate] [`A279609Queue.run, `A279609Queue.choose,
    `A279609Queue.Heap.link, `A279609Queue.Heap.pairs, `A279609Sieve.primeBit, `A279609Table.rate]
    (recorded ++ answer ++ oldTable)
  inspect project [`A279609Queue.enumerate_sound] [`A279609Queue.run_sound]
    (recorded ++ answer ++ oldTable)
  inspect project [`A279609Queue.correctness] (`A279609Queue.execution :: recorded) oldTable
  IO.println "Queue code and general soundness exclude the recorded trace. The concrete proof uses it."
  inspect project [`A279609History.exact_rows] (`IndexAudit.first22 :: oldTable) []
  inspect project (`IndexAudit.first22 :: targets) [] oldTable
  IO.println "The historical comparison uses the fixed values. The floor proof and 13 targets exclude them."
  return 0
