/-
Copyright (c) 2023 Kim Morrison. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Kim Morrison, Sebastian Ullrich

Adapted from LeanChecker.lean for the A279609 review (2026-12-15).
Load the common external imports once, require that
none of the audited modules are already available there, and recheck each
module's declarations in compiler dependency order using Lean.Replay.
The compiler check of the original imports is done separately.
-/
module

import Lean.CoreM
import Lean.Replay

open Lean

public unsafe def main (args : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  let wanted := args.map String.toName
  let mut libs : Array Import := #[]
  let mut prior : Std.HashSet Name := {}
  let mut groups : Array (Name × Std.HashMap Name ConstantInfo) := #[]
  for name in wanted do
    let f ← findOLean name
    let mut fs := #[f]
    let sv := OLeanLevel.server.adjustFileName f
    if (← sv.pathExists) then
      fs := fs.push sv
      let pr := OLeanLevel.private.adjustFileName f
      if (← pr.pathExists) then fs := fs.push pr
    let parts ← readModuleDataParts fs
    if h : parts.size = 0 then throw (IO.userError s!"No modules for {name}") else
      for imp in parts[0].1.imports do
        if wanted.contains imp.module then
          unless prior.contains imp.module do
            throw (IO.userError s!"Unsorted: {name} depends on {imp.module}")
        else
          unless libs.any (fun i => i.module == imp.module) do
            libs := libs.push {module := imp.module}
      let data := parts[parts.size-1].1
      let mut batch : Std.HashMap Name ConstantInfo := {}
      for n in data.constNames, ci in data.constants do
        batch := batch.insert n ci
      groups := groups.push (name, batch)
      prior := prior.insert name
  IO.println s!"Read {groups.size} modules with {libs.size} direct imports outside this group"
  (← IO.getStdout).flush
  let (_, state) ← importModulesCore libs |>.run
  let base ← finalizeImport state libs {} 0 false false (isModule := true)
  for n in base.header.moduleNames do
    if wanted.contains n then throw (IO.userError s!"Module already in trusted base: {n}")
  IO.println s!"{base.header.moduleNames.size} imported modules. No project overlap."
  let mut env := base.toKernelEnv
  for (name, batch) in groups do
    IO.println s!"Replaying {name} ({batch.size} entries)"
    (← IO.getStdout).flush
    env ← env.replay batch
    IO.println s!"OK {name}"
    (← IO.getStdout).flush
  return 0
