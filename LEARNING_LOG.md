# Learning Log: Backtester Project

Keep this file in the repo root. After each component or phase, fill in an entry in your own words. If you cannot write an entry without looking at your code, you do not understand the component yet.

---

## Entry template (copy for each component)

### Phase X: component name (date)

**What it does (2 sentences):**

**Why I designed it this way (and one alternative I rejected):**

**What would break if I changed it (for example removed the abstraction, moved this logic elsewhere):**

**Bugs I hit and what caused them:**

**One thing I would do differently next time:**

**Questions I still have:**

---

## Design decisions to record (fill in as you make them)

- Event queue vs direct method calls between components, and why:
- Adjusted vs unadjusted prices, and why:
- How position sizing works in v1:
- How and why fill timing differs between `close` and `next_open`:
- Why the Strategy only receives one Bar at a time:

## Phase checklist

- [ ] Phase 0: Setup and data loading
- [ ] Phase 1: Vectorized baseline
- [ ] Phase 2: Events and interfaces
- [ ] Phase 3: Portfolio and execution
- [ ] Phase 4: Engine and baseline parity
- [ ] Phase 5: Realism (next_open, costs)
- [ ] Phase 6: Metrics, report, CLI
- [ ] Phase 7: No-lookahead test
- [ ] Phase 8: README and polish

## Interview-ready summary (write at the end)

Write a 60-second spoken explanation of the whole project: what it is, how the architecture works, the hardest bug you hit, and what you would build next. Practice saying it out loud.
