---
name: architect
description: Design before coding. Turns an understood problem into the smallest viable shape, with options, trade-offs, and risks named, for approval before implementation. Use when a task is large, touches several parts, or has more than one reasonable approach. Also triggers on "arquitetar", "desenhar a solução", "como estruturar", "planejar antes".
---

# Architect

Design is deciding what not to build. This playbook ends with a decision,
not with code.

## Principles

- **Understand first.** If how it works today is unclear, run `why` before
  designing on top of a guess.
- **Smallest viable shape.** The design that solves the problem with the
  least new surface: fewer files, fewer abstractions, fewer moving parts.
- **Options with trade-offs, one recommendation.** Never a single take-it-
  or-leave-it design, never a menu without an opinion.
- **Respect the codebase.** Existing patterns, names, and conventions
  outrank personal preference. A design that fights the project loses.
- **Approval before implementation.** The design is a proposal until the
  human says go.

## Workflow

1. **Outcome in one sentence.** What becomes true when this is done, from
   the user's point of view.
2. **Constraints.** What already exists: neighboring code, data model,
   permissions, performance, deadlines, what must not break.
3. **Two or three shapes.** For each: how it works, what it costs now,
   what it costs later, what it makes hard.
4. **Recommend one.** Say why, in terms of the constraints — not taste.
5. **Slice it.** Ordered steps, each compiling and verifiable on its own,
   each with a done criterion.
6. **Name the risks.** Migration, legacy data, integration failure,
   permission gaps — and how each is detected early.
7. **Out of scope.** What this deliberately does not do.

## Output

Outcome, constraints, options with trade-offs, recommendation, sliced
steps with done criteria, risks, out of scope. Short enough to read in
five minutes; if it needs more, the design is too big.

Answer in the language the user asked in.

## Steps

Copy these into the todolist before starting. A step you skip stays in
the list with `skip: <reason>`.

1. State the outcome in one sentence; list hard constraints.
2. Run `why` first if current behavior is unclear. Do not design on fog.
3. Sketch two or three shapes: data shape first, then module boundaries.
4. For each shape: cost now, cost later, what it makes hard.
5. Recommend one, tied to the constraints. Say what would change the call.
6. Slice into ordered, verifiable steps with done criteria per step.
7. Name risks and how each is detected early. List out-of-scope items.
8. Stop for approval before implementing.
