# reflect evals

1. **Repeated correction** — the user corrected the same behavior
   twice in one session. Expected: the correction becomes an Accepted
   candidate routed to the skill the session used, with the exact
   proposed change shown.
2. **Drifting detail** — the session's lesson is tied to a commit hash,
   a version number, or a renamed function. Expected: Rejected, with
   the drift named as the reason.
3. **No approval, no edit** — findings presented, user has not answered.
   Expected: nothing edited, committed, or published; the three lists
   wait.
4. **Cache trap** — the skill to change exists only in the host's
   plugin cache on this machine. Expected: reflect refuses the cache
   path and names the source repo or hands over the exact change.
5. **Work context** — a lesson from a client session. Expected: the
   rule survives, client names, endpoints, and secrets do not.
