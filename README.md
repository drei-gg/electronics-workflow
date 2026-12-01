# Electronics Workflow

A shared home for PCB design passes and electrical and thermal validation.
The initial workflow targets KiCad boards. Each stage has its own module so a
project can adopt one pass at a time. All six are currently stubs.

| Stage | Intended input and result |
| --- | --- |
| [Routing](electronics_workflow/routing.py) | Route a placed board using its net classes, stackup, keepouts, and locked copper. Save a routed candidate and report remaining opens. |
| [Quality](electronics_workflow/quality.py) | Inspect routed geometry for short legs, side-jogs, narrow necks, and poor pad entries. Record findings and compare any repairs against the input. |
| [Rounding](electronics_workflow/rounding.py) | Replace eligible track corners with clearance-safe arcs. Preserve the straight source and check connectivity after rounding. |
| [Finishing](electronics_workflow/finishing.py) | Integrate the existing cleanup scripts behind one pass. Journal edits and compare the finished board with its input after refilling copper zones. |
| [Electrical tests](electronics_workflow/electrical.py) | Check the finished design against the schematic and project-defined electrical limits. Report each case, observed value, and verdict. |
| [Thermal tests](electronics_workflow/thermal.py) | Evaluate named power and mounting cases. Record the stackup, ambient temperature, boundary conditions, solver, and margins to component limits. |

## Try the scaffold

From the repository root, using Python 3.10 or newer:

```sh
python3 -m electronics_workflow list
python3 -m electronics_workflow run finishing ./design/board.kicad_pcb --output ./runs/finish
```

The second command takes an existing board. Use `--config PATH` to supply a
project-specific configuration file. A stub prints its name, exits with status
3, and writes nothing. Listing stages and inspecting help require only Python's
standard library.

## Implement a stage

Implement the module's `run(board, output, config)` entry point. Keep board-specific
rules, component names, tool locations, and acceptance limits in the consuming
project. Document the stage's configuration format and external tools alongside
its implementation.

Routing, quality, rounding, and finishing form the intended design sequence.
Write candidate boards and evidence under the caller's output directory and
preserve the input project. Electrical and thermal tests can independently
consume the same finished revision. Record the input revision or digest, tool
versions, cases run, and check results so another engineer can reproduce them.
Document units, file effects, and failure conditions in public entry points.
