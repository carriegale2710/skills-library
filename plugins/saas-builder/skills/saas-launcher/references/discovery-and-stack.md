# SaaS Launcher: discovery interview and stack decisions

Load at Phase 0 and Phase 1.

---

## Phase 0: Discovery Interview

Before making any technical decisions, run a thorough discovery interview with the user. The goal is to clarify the product, target audience, and technical requirements.

### Questions to Ask

**Product and Business Model:**
- What is the core function of the app? Can you describe it in one sentence?
- Who is your target audience? (individual users, small business, enterprise)
- What is your revenue model? (monthly subscription, annual subscription, one-time payment, freemium, usage-based)
- How many pricing tiers will there be?
- Will there be a free trial period?

**User Experience:**
- How will users sign up? (Google login, email/password, magic link, multiple options)
- Is multi-language support needed?
- Which devices will it be used on? (web, mobile web, native mobile)

**Technical Preferences:**
- Do you have a preferred tech stack? (framework, database, hosting)
- Are there existing tools or accounts you already use? (Stripe, Vercel, AWS, etc.)
- Team size? (solo founder, small team, large team)

**Time and Priority:**
- How quickly do you want to launch?
- MVP or full product?
- Which features are essential for Day 1, and which can be added later?

### Post-Discovery Output

Once the discovery interview is complete, summarise the following for the user:
- Chosen tech stack and the rationale for each choice
- Phase sequence and estimated timeline
- Day 1 feature list vs. deferred items
- List of external accounts that need to be created (Stripe, Google Cloud Console, email service, hosting, etc.)

---

## Phase 1: Tech Stack Decisions

For each decision, weigh the user's answers, project needs, and ecosystem maturity, then make a recommendation. If the user has already made decisions, confirm them and move on.

### Framework Selection

Our default recommendation is Next.js (App Router + TypeScript). Rationale: server and client rendering in the same project, built-in API routes, React ecosystem, zero-friction deployment with Vercel. TypeScript should be mandatory for every project — type safety saves you as the project grows.

Alternative evaluation points:
- Nuxt.js, only if the user is already deep in the Vue ecosystem and the cost of learning React is unacceptable
- SvelteKit, only if very small bundle size is critical
- Remix, only for form-heavy applications where nested routing is very complex

### Database Selection

Three main paths:

**Supabase (PostgreSQL)** — Our default recommendation. Auth, database, realtime, and storage under one roof. Visual management via dashboard. Generous free tier. Best choice: most SaaS projects, especially solo founders.

**MongoDB Atlas** — For projects requiring schema-less flexibility. If data structure changes frequently or nested document structures dominate. Fast prototyping with Mongoose. Best choice: content-driven apps, unstructured user-generated data.

**Prisma + PostgreSQL** — Type-safe database queries, migration history, schema versioning. With managed PostgreSQL like Railway or Neon. Best choice: projects with multiple developers, complex relational data.

### Payment Selection

For the detailed decision guide, delegate to the **saas-payments** skill. Short summary:

**Stripe** — Industry standard, lowest commission (2.9% + $0.30), best documentation. Tax management must be configured separately. Our default recommendation.

**Lemon Squeezy** — As a Merchant of Record, the platform handles VAT/tax management. Commission is higher (5% + $0.50) but zero tax liability. A significant advantage if selling globally.

### Email Selection

For the detailed guide, delegate to the **saas-email** skill. Short summary:

**Resend** — Modern API, beautiful templates with React Email, excellent Next.js compatibility. Our default recommendation.

**Mailgun** — For projects requiring high volume, advanced routing, or inbound email processing.

### Hosting Selection

For the detailed guide, delegate to the **saas-deployment** skill. Short summary:

**Vercel** — Next.js's home, zero configuration. Our default recommendation.

**Railway** — For those who want database + backend + frontend on one platform.

**Fly.io** — For those who want global distribution and container-based deployment.

---
