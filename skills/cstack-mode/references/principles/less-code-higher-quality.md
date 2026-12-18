# Less code, higher quality

**When it applies:** Choosing between a bigger and a smaller change.

**Rule:** The smallest change that solves it, without refactoring what nobody asked for. A new abstraction pays for itself in the same change or waits.

**In practice:** A helper used once is inlined; the third real caller earns the extraction.
