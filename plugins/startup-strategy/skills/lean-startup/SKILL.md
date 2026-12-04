---
name: lean-startup
description: "Eric Ries's Lean Startup for building under uncertainty. Use for MVP design, pivot-or-persevere, actionable metrics, and the Build-Measure-Learn loop. Triggers: 'how do we test this idea fast', 'what should our MVP be', 'should we pivot', 'vanity metrics', 'innovation accounting'. Not for proven-PMF scaling (Crossing the Chasm), market type (Four Steps), sales (SPIN Selling), or pricing (Monetizing Innovation)."
---

> **Note:** This skill is independent analysis and commentary, not a reproduction of the original text. It synthesizes the book's core ideas with modern startup practice, surfaces where frameworks are outdated or incomplete, and integrates perspectives from adjacent disciplines. For the full argument and context, read the original book.


# The Lean Startup

> "The Lean Startup is not a collection of individual tactics. It is a principled approach to new product development." - Eric Ries

## Should You Use This Skill?

```
Are you building something under conditions of extreme uncertainty?
|-- YES --> Do you know who your customers are?
|   |-- NO  --> Start with Four Steps (Customer Discovery), use Lean
|   |           Startup for iteration speed within that process
|   +-- YES --> Do you have product/market fit?
|               |-- NO  --> THIS SKILL. Build-Measure-Learn loop.
|               +-- YES --> Use Crossing the Chasm for mainstream scaling
+-- NO  --> Are you optimizing an existing product in a known market?
            |-- YES --> Lean Startup principles apply (small batches,
            |           Five Whys) but you don't need the full framework
            +-- NO  --> Rethink what you're doing
```

---

## The Core Insight

**Most startups fail not because they can't build a product, but because they build something nobody wants.** The default response to failure is: we didn't plan well enough, execute hard enough, or have the right vision. Ries argues the real problem is the absence of a management framework designed for uncertainty.

A startup is: **a human institution designed to create a new product or service under conditions of extreme uncertainty.** This definition applies to garage founders, corporate intrapreneurs, and government innovators alike.

## Build-Measure-Learn

The fundamental activity loop. **Minimize total time through the loop.**

```
         IDEAS
        /      \
       /        \
  LEARN          BUILD
      \          /
       \        /
        DATA--PRODUCT
        (Measure)
```

**Critical insight:** Although the loop reads Build-Measure-Learn, you **plan in reverse**: figure out what you need to LEARN, determine what DATA will tell you that, then BUILD only what's needed to get that data.

> "We need to focus our energies on minimizing the TOTAL time through this loop."

### Leap-of-Faith Assumptions

Every startup rests on two untested assumptions:

| Assumption | Question | How to Test |
|---|---|---|
| **Value hypothesis** | Does the product deliver value to customers who use it? | Engagement, retention, willingness to pay |
| **Growth hypothesis** | How will new customers discover the product? | Viral coefficient, referral rates, word-of-mouth tracking |

Both must be tested empirically, not assumed. Use **analogs** (similar successes) and **antilogs** (similar failures) to sharpen assumptions before testing.

> "The two most important assumptions are the value hypothesis and the growth hypothesis."

---

## MVP

The MVP is the smallest experiment that tests a leap-of-faith assumption, not the smallest product.

### MVP Types

| Type | When to Use | Example |
|---|---|---|
| **Video** | Value prop is hard to explain; gauge demand before building | Dropbox: 3-min demo video, signups went 5K to 75K overnight |
| **Concierge** | Deliver the value manually to one customer at a time | Food on the Table: CEO personally picked recipes and shopped for one family |
| **Wizard of Oz** | Automate the frontend, manual backend | Zappos: photos of shoes from stores, bought and shipped when ordered |
| **Single-feature** | Test one value driver with real usage | Groupon: WordPress blog + email, one deal per day in one city |
| **Smoke test** | Gauge demand before building anything | Landing page + signup form, measure conversion |

## Innovation accounting and pivots

Baseline, tune the engine, then pivot or persevere (milestones, pivot meeting, ten pivot types in lean-detail.md). Runway = pivots remaining.

### Vanity Metrics vs. Actionable Metrics

| Vanity Metrics | Actionable Metrics |
|---|---|
| Total signups (cumulative) | Signups per cohort |
| Total revenue (gross) | Revenue per customer per cohort |
| Page views | Conversion rate by step |
| "Hits" | Retention by cohort |
| Registered users | Active users / registered users |

**The Three A's of Good Metrics:**
1. **Actionable** - demonstrates clear cause and effect. If you change X, metric Y moves.
2. **Accessible** - everyone in the company can understand them. Use cohort reports, not cumulative.
3. **Auditable** - you can trace the data to real humans. Talk to the customers behind the numbers.

---

## Three Engines of Growth

Every startup's growth is powered by one dominant engine. Focus on ONE.

| Engine | Mechanic | Key Metric | Grows When... |
|---|---|---|---|
| **Sticky** | High retention. Existing customers keep using. | Churn rate | New customer acquisition > churn |
| **Viral** | Customers recruit more customers as a side effect of usage | Viral coefficient (k) | k > 1.0 (each user brings >1 new user) |
| **Paid** | Spend money to acquire customers profitably | LTV vs. CPA | LTV > CPA (lifetime value exceeds cost to acquire) |

> "Startups don't starve; they drown." - in too many simultaneous growth strategies.

## Common Failure Patterns

| Pattern | Mechanism | Cure |
|---------|-----------|------|
| **Achieving failure** | Successfully executing a plan nobody validated | Build-Measure-Learn loop from day 1 |
| **Vanity metrics** | Dashboard goes up-and-right but business isn't growing | Cohort analysis, actionable metrics, split tests |
| **Premature optimization** | Tuning features before validating the problem exists | Ship MVP first, optimize after baseline established |
| **Large-batch death spiral** | Big releases, late feedback, compounding rework | Small batches, continuous deployment |
| **Theater of learning** | "We learned a lot" with no data to prove it | Innovation accounting; learning must change future behavior |
| **Success theater** | Cherry-picking metrics to look good | Three A's: Actionable, Accessible, Auditable |
| **Pivot too late** | Emotional attachment to current strategy delays pivot | Regular pivot-or-persevere meetings with hard data |
| **Pivot too fast** | Pivoting before giving experiments time to produce data | Set time boxes; finish experiments before deciding |
| **Feature factory** | Shipping features as a proxy for progress | Tie every feature to a hypothesis and a metric |

---

## References

Load on demand.

- [lean-detail.md](references/lean-detail.md): five principles, MVP is/isn't, learning milestones, pivot meeting and ten pivot types, engine selection, small batches, Five Whys, decision trees (MVP type, pivot, vanity metrics), numbers, modern relevance, scope. Load when designing an MVP, running a pivot meeting or diagnosing metrics.
- [frameworks.md](references/frameworks.md): full Build-Measure-Learn, innovation accounting, pivot catalog, engine mechanics, innovation sandbox. Load to run the process.
- [examples.md](references/examples.md): MVP selection worksheet, pivot meeting template, engine diagnostic, Five Whys template, cohort template. Load to produce a worked output.
- [cases.md](references/cases.md): IMVU, Zappos, Dropbox, Groupon, Grockit, Votizen, Wealthfront, QuickBooks, IGN. Load for evidence.
- [integration.md](references/integration.md): fit with Four Steps, Mom Test, Crossing the Chasm, $100M Offers. Load when comparing frameworks.
