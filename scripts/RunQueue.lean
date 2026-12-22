/- Run the Lean queue independently of kernel replay and print its full trace. -/
import QueueRun

open A279609Queue

def main : IO Unit := do
  let some r := enumerate 6664 | throw (IO.userError "priority queue rejected")
  IO.println s!"minimum {r.least}"
  IO.println s!"factors {String.intercalate " " (r.factors.map toString)}"
  IO.println s!"product {r.n}"
  IO.println s!"sigma {r.total}"
