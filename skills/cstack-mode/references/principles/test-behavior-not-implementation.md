# Test behavior, not implementation

**When it applies:** Writing or reviewing tests (absorbed from pstack, with credit).

**Rule:** Assert what users and callers can observe. A test that breaks on refactor without behavior change is testing the wrong thing.

**In practice:** Assert the response and the stored record, not that a private method was called.
