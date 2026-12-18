---
name: review-code
description: Review a diff or file for bugs, security risk, and simplification. Use before committing or when reviewing someone else's code. Also triggers on "revisar código", "review do PR", "code review".
---

# Review code

Read the whole diff before commenting on any line. A good review is short
and ordered by severity.

1. **Correctness** — does the code do what it promises? Edge cases: empty,
   null, zero, duplicate, concurrency, network/database failure mid-path.
2. **Security** — user input validated? SQL built by concatenation? Secret,
   password, or token in code or logs? Permission checked on the server,
   not just hidden in the UI?
3. **Simplicity** — can code be deleted instead of added? Does the name say
   what the thing does? Does the new abstraction pay for itself?
4. **Tests** — does the new behavior have a test? Would the test fail
   without the change?

For each finding: file and line, the problem in one sentence, and the
suggested fix. No serious finding: say so plainly instead of inventing
nitpicks. Answer in the language the user asked in.
