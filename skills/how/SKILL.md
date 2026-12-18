---
name: how
description: How it works, traced end to end. Read-only walkthrough of a flow, feature, or system from entry to exit, with file and line evidence. Use for "how does this work", "como funciona esse fluxo", "me mostra o caminho". Distinct from why, which asks why it exists.
---

# How

Trace the thing, do not summarize from memory.

## Principles
- **Follow the data.** Entry point to exit, naming each hop.
- **Cite or it is a guess.** File and line for every claim.
- **Edges included.** Error paths, empty states, the branch nobody reads.

## Steps
1. Name the flow and its entry point.
2. Trace hop by hop: caller, transformation, storage, response.
3. Mark side effects: writes, calls out, events, caches.
4. Walk the failure paths separately.
5. Answer: the path in order, then the parts most likely to surprise.

Answer in the language the user asked in.
