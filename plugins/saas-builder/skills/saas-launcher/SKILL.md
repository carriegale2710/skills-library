---
name: saas-launcher
description: |
  Build a production-ready SaaS application from scratch. Covers every layer including payments, authentication, database, email, landing page, SEO, and API security. Use this skill when the user wants to launch a SaaS, start a web app, build an AI tool, or ship an online product — including phrases like "start a project", "build an app", "launch a startup". For adding a single layer to an existing project (payments only, auth only, etc.), redirect to the relevant sub-skill.
---

# SaaS Launcher

This skill is the orchestrator for taking a SaaS application from zero to production. It does not generate code itself — it manages decisions, determines the sequence, and delegates each layer to the relevant specialist skill.

## Related Skills

This skill works alongside the following specialist skills. Each can also be used independently:

- **saas-database** — Supabase database infrastructure, schema design, and RLS
- **saas-auth** — Authentication and session management
- **saas-payments** — Payment system and subscription management
- **saas-email** — Transactional email and DNS infrastructure
- **saas-storage** — File storage and asset management (optional)
- **saas-landing-seo** — Landing page strategy and search engine optimisation
- **saas-legal** — GDPR/Privacy Act compliance and legal pages
- **saas-api-security** — API protection, rate limiting, and input validation
- **saas-testing** — Testing strategy and quality assurance
- **saas-analytics** — Product analytics and user tracking with PostHog
- **saas-deployment** — Taking to production and operational readiness

---

## Phase 0-1: Discovery and stack

Interview the user first (product, audience, revenue model, auth, devices, stack preferences, timeline, Day 1 vs later), then recommend a stack and confirm any decisions already made. Defaults: Next.js App Router + TypeScript, Supabase, Stripe (Lemon Squeezy if tax liability must be avoided), Resend, Vercel. Question list, post-discovery summary and alternatives with when-to-pick: [references/discovery-and-stack.md](references/discovery-and-stack.md). Load it at the start of a new project.

---

## Phases 2-11

Do them in order, activating the named skill for each. Each phase's detail lives in that skill; the notes here are only what the orchestrator must enforce.

| Phase | Skill | Orchestrator note |
|---|---|---|
| 2 Core infrastructure | saas-database | Scaffold (TypeScript, Tailwind, shadcn/ui), `.env.local` grouped by service plus `.env.local.example` and `.gitignore`, DB connection, root layout with public and protected route groups. Done = empty but structurally sound `npm run dev`. |
| 3 Authentication | saas-auth | Foundation for everything else; payments, email and API protection depend on identity. Always finish before payments. |
| 4 Payments | saas-payments | Webhook handler is the most critical file; bugs lose revenue. Do not rush. |
| 5 Email | saas-email | DNS (SPF, DKIM, DMARC) takes 24-48h to propagate; add records on day one. Magic Link needs this before auth finishes. |
| 6 Landing and SEO | saas-landing-seo | Pricing section must match Phase 4 plans. |
| 6.5 Storage (optional) | saas-storage | Only if the product needs file uploads. |
| 7 Legal | saas-legal | Privacy policy URL is required for Google OAuth approval; draft before auth. |
| 8 API security | saas-api-security | Final security layer: rate limiting, validation, error handling, health check. |
| 9 Testing | saas-testing | Minimum before deploy: webhook handler and auth flow. |
| 10 Analytics | saas-analytics | Can run in parallel with deployment. |
| 11 Deployment | saas-deployment | Needs all phases complete: live payments, domain and SSL, final verification, monitoring. |

---

## Inter-Phase Dependencies

```
Phase 0 (Discovery) → Phase 1 (Tech Stack)
                            ↓
                   Phase 2 (Infrastructure + DB) ←── saas-database
                            ↓
                   Phase 3 (Auth) ←── Phase 5 (Email) may be needed (Magic Link)
                            ↓
                   Phase 4 (Payments) ←── Auth must be complete
                            ↓
                   Phase 5 (Email) ←── DNS records can be started early
                            ↓
                   Phase 6 (Landing) ←── Pricing section must align with Phase 4
                      ↓           ↓
       Phase 6.5 (Storage)   Phase 7 (Legal) ←── Privacy policy needed for OAuth too
                      ↓           ↓
                   Phase 8 (API Security)
                            ↓
                   Phase 9 (Testing) ←── Quality assurance before deployment
                            ↓
                   Phase 10 (Analytics)
                            ↓
                   Phase 11 (Deployment) ←── All phases must be complete
```

**Phases that can run in parallel:**
- DNS records (part of Phase 5) can be started in parallel with Phase 2
- Landing page design (Phase 6) can progress in parallel with Phase 4
- Google OAuth application (part of Phase 3) should be started early due to approval process
- Legal pages (Phase 7) and Storage (Phase 6.5) can progress in parallel with Landing
- Analytics (Phase 10) can be set up in parallel with Deployment

---

## MVP vs. Full Product Strategy

If the user wants to launch fast, suggest the MVP sequence:

**MVP (Week 1):** Phase 0 + 1 + 2 + 3 + 4 + 7 (legal draft) + 11 — Working auth, payments, privacy policy draft, and empty dashboard. Landing page can be a simple hero + pricing.

**Second Wave (Weeks 2–3):** Phase 5 + 6 + 8 + 9 — Proper email infrastructure, conversion-focused landing page, API security layer, basic tests.

**Third Wave (Weeks 3–4):** Phase 6.5 + 10 — File storage (if needed), analytics, feature flags.

**Continuous Improvement:** Blog, A/B testing, customer feedback loop, legal documents reviewed by a lawyer.

---

## General Gotchas

- **Create external service accounts early.** Google OAuth approval, DNS propagation, Stripe account review — these can take days. Open accounts on day one.
- **Environment variable discipline.** Variables without the `NEXT_PUBLIC_` prefix are not visible on the client. Sensitive keys must never have the public prefix.
- **Webhooks are the nervous system of a SaaS.** If the payment webhook doesn't work, you take money but the plan doesn't activate. If the email webhook fails, support requests disappear. Test, log, and monitor webhooks.
- **Build test.** Always run a build test before every deployment. Server-side render errors only appear during build.
- **Cost control.** All services have a free tier: Vercel, Supabase, Resend, Stripe (no charge beyond commission). You can run at $0/month until your first paying customer.
- **Security is never done "later".** Auth and payments must be set up correctly from day one. "Let's keep it simple for now and add security later" is a recipe for disaster.
