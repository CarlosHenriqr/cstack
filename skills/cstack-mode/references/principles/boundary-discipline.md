# Boundary discipline

**When it applies:** Adding validation, guards, or types (absorbed from pstack, with credit).

**Rule:** Guards at system boundaries — input, network, storage. Inside, trust the types and keep business logic pure.

**In practice:** Validate the request payload once at the controller; services receive typed data and do not re-check.
