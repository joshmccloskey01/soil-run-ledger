# Section prompt — rewritten in the chain's terms

Drafted 2026-12-01 by Claude from a prompt Josh pasted. Not yet run on any section.
Lines marked [added] come from the chain's own rules and were not in the pasted prompt.
Lines marked [proposal] are Claude's reading and need Josh's yes or no before use.

```
I'm building a small training pile for a navigator. Every episode in it
stands on one base, so each episode constrains the same structure and
fewer episodes are needed. Your job is to take one textbook section and
rewrite its content onto that base.

THE BASE
- Three units only: kg, m, s.
- Two moves only: multiply by a metre, divide by a second. Every
  quantity is a cell reached by those moves.
- The ladder: kg (mass), kg/s (damping, mass flow), kg/s² (stiffness).
  Each is the one before divided by a second.                    [added]
- Units are the admission rule. A claim whose units do not land on a
  cell does not go in.                                           [added]
- Charge is a count. It carries no unit. Current is a count per
  second, 1/s.
- Stay in the kilogram zone: no Planck's constant, no quantum.
- Write units on one line with everything underneath multiplied:
  kg/(m·s²), never kg/m/s².
- Name a derived unit (volt, ohm, tesla) only beside its base form.
- One word, one meaning, everywhere.

THE MEDIUM AND ELECTROMAGNETISM ON THE BASE (already worked out)
- Electric field: force per count, kg·m/s²
- Voltage: energy per count, kg·m²/s²
- Magnetic field: kg/s per count
- Inductance: kg·m² per count squared
- Resistance: kg·m²/s per count squared
- Inverse capacitance: kg·m²/s² per count squared
- The medium has an inertia, μ0, on kg·m, and a stiffness, 1/ε0, on
  kg·m³/s². Speed c = √(stiffness / inertia). Z0 = √(stiffness ×
  inertia), which lands on the resistance cell.                  [added]
Inductance, resistance and inverse capacitance are the same ladder as
mass, damping and stiffness: each is the one before divided by a second.

PILE RULES                                                       [added]
- One reference frame. Positions are measured from 0 0 0.
- One rule set, always on. A sentence means the same thing in every
  episode.
- No contradictions anywhere in the pile.
- One checker replays every episode and requires every statement the
  world calls for.
- Each rung adds one dynamic, one new direction.
- Score only what the world fixes, never the solver's own choices.

WHAT TO PRODUCE FOR THE SECTION
1. Quantities: each quantity in the section and the cell it lands on.
2. Links: each law or formula, written as
     LINK: name
     Stands on: the links below it, by name
     Mark: measured | strong | weak
     Mechanism: initial conditions > transfer > final conditions,
       as moves between cells
     Receipt: who, year, what was counted, the number (measured only)
     Breaks if: an outcome a real measurement could show. Leave it
       out rather than invent one.
3. Episodes: written in the format of the example below. Each one must
   have an answer fixed by the physics, so the checker can replay it.
   Recompute every number yourself. Write fresh wording; do not copy
   the textbook's sentences.
4. Did not translate: anything that would not land on a cell, and why.
   Do not force it. A missing symbol is a finding I want to see.
5. Unit blind spots: places where two different things share a cell
   and the units cannot tell them apart (for example, the magnetic
   field shares a cell with damping but removes no energy).
6. Supply, return, sink: for each element in the section, say whether
   it supplies energy, returns it, or sinks it.               [proposal]

Keep three things apart and label them: what the physics fixes (the
checkable part), the reading of it, and what is still open. Do not add
rules, constants or thresholds that are not in the base above. If the
section seems to need one, stop and tell me instead.

EXAMPLE EPISODE IN MY FORMAT
[paste one]

SECTION
[paste the section, or give the file path]
```
