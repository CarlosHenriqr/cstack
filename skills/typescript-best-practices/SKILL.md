---
name: typescript-best-practices
description: TypeScript rules Carlos actually enforces: no silent any, errors handled at the boundary, types that model the domain. Use when writing or reviewing TS/JS, "boas práticas typescript", "revisar esse TS". Adapted to his workflow, not a generic style guide.
---

# TypeScript, our rules

Short list, enforced. New rules enter from real problems, not taste.

## Rules
- **No silent `any`.** Unknown data is `unknown` until validated at the boundary; an `any` needs a comment naming why.
- **Errors at the boundary.** Validate input where it enters (request, file, API response); inside, trust the types.
- **Model the domain.** Discriminated unions over optional-field soup; invalid states unrepresentable where cheap.
- **No type assertions to silence.** `as` is a claim — prove it or narrow properly.
- **Async errors handled.** Every promise awaited or explicitly floated with a catch; no unhandled rejection paths.
- **Names say what.** Booleans read as questions, functions as verbs, no abbreviations that need decoding.

## Steps
1. Read the diff or file against the rules above.
2. Flag violations with file, line, and the fix — not a lecture.
3. Where a rule fights the codebase pattern, name the conflict; codebase wins until changed on purpose.

Answer in the language the user asked in.
