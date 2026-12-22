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
    - Imagine I had 10 shares of apple stock and its 100$ for each. The share splits 2-for-1,
      the stock gives 1$ for each share. I would have 20 shares of 50$. Therefore I would have
      had 980$ instead of 1000$ in shares and 20$ in cash, so therefore no loss or gain.
      Unadjusted prices taken in the backtester would see this as a major loss and it would hit
      stop loss quicker than it should falsely. If it were adjusted, the price would have
      adjusted for its actual value and would see no loss or gain. Although the disadvantage of
      adjusted prices are that you dont see the actual value of stock per share when your buying
      real-time and how many actual shares you can buy. therefore for a backtester I would use
      adjusted prices, because I wouldnt want the portfolio to handle the shares and dividends
      alone, although the prices shown arent really what people paid, and the results may not be
      repeatable, but thats not the premise of the project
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
