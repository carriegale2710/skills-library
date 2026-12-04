---
name: saas-deployment
description: |
  Move a SaaS application to production. Deployment with Vercel, Railway, or Fly.io, domain configuration, SSL, environment variables, CI/CD, monitoring, and operational readiness. Use this skill when the user wants anything related to deploy, publishing, production, hosting, domain, SSL, CI/CD, monitoring, or "going live". Phrases like "deploy", "publish", "go live", "put it on Vercel", "connect a domain" trigger this skill.
---

# SaaS Deployment — Moving to Production and Operations

This skill moves a SaaS application from the development environment to production and ensures its operational readiness. Deployment is not just "uploading code to a server" — it's switching all external services to production mode, verifying security, and setting up monitoring.

**Dependency:** This skill is Phase 11 of the **saas-launcher** orchestrator skill. It can also be used independently. Ideally applied after all other phases are complete.

**Related skills:** Production migration steps from all other skills are consolidated in this skill.
- **saas-auth** — Production OAuth callback URLs, production secret
- **saas-payments** — Live Stripe/LS keys, production webhook URL
- **saas-email** — DNS verification must be complete
- **saas-landing-seo** — SEO checklist must be reviewed
- **saas-api-security** — Security checklist must be reviewed

---

## Hosting platform

Default: **Vercel** for Next.js (zero config, preview deploys, free SSL; limits: 10s function timeout on hobby, limited WebSockets). **Railway** if DB and app should live together (cron, workers, Docker). **Fly.io** for global regions, WebSockets or long-lived connections (needs a Dockerfile). Free-tier limits, when each falls short, uptime/Sentry/analytics setup, CI/CD, backups and scaling: [references/hosting-and-ops.md](references/hosting-and-ops.md). Load it when picking a host or setting up monitoring after go-live.

---

## Migration to Production Order

Deployment is not just "upload the code". Follow this order:

### Step 1: Production Environment Variables

Create the production counterpart of every variable used in development. These must be different:

**Auth:**
- `NEXTAUTH_SECRET` — Generate a new value for production (openssl rand -base64 32). Must not be the same as development.
- `NEXTAUTH_URL` — Production domain: `https://myapp.com`
- Google OAuth Client: The same client can be used but the production domain must be added to the callback URLs.

**Payment (see saas-payments):**
- Stripe/LS keys: Switch from test keys to live keys. `sk_test_` → `sk_live_`, `pk_test_` → `pk_live_`.
- Price IDs: IDs for products created in live mode are different from those in test mode. Update them.
- Webhook secret: A new secret is generated for the production webhook endpoint.

**Database:**
- Use a production database instance. Don't use the development DB in production.
- Add connection pooling parameters to the connection string (for serverless environments).

**Email:**
- The API key can remain the same but verify that domain verification is complete.

**General:**
- `NEXT_PUBLIC_SITE_URL` — Production domain: `https://myapp.com`

### Step 2: Platform Setup

On the chosen hosting platform:
1. Create a new project and connect the GitHub repo
2. Add environment variables (the production values from Step 1)
3. Trigger the first deploy
4. Verify the build succeeded

### Step 3: Domain Configuration

**DNS records:**
- Add the IP or CNAME record provided by the hosting platform in your domain registrar
- Configure www → non-www redirect (or vice versa — pick one and be consistent)
- Wait for the SSL certificate to be issued automatically (usually a few minutes)

**DNS propagation:** Can take anywhere from 15 minutes to 48 hours. Check propagation with `dig myapp.com A`. Be patient.

### Step 4: Payment System Production Migration

This step is critical and must be done carefully (details in the **saas-payments** skill):

1. Switch to live mode in the payment provider dashboard
2. Create products and prices in live mode
3. Add the production webhook endpoint: `https://myapp.com/api/stripe/webhook` (or Lemon Squeezy equivalent)
4. Select events to listen to
5. Add the webhook signing secret to environment variables
6. Configure the customer portal

### Step 5: Auth Provider Production Migration

Google OAuth (details in the **saas-auth** skill):
1. Set the OAuth Consent Screen to "Published" in Google Cloud Console
2. Add the production domain to callback URLs
3. If app review is required, apply a few days in advance

### Step 6: Email DNS Verification

Check that domain verification is complete in the email service dashboard (details in the **saas-email** skill). All three of SPF, DKIM, and DMARC records must show "verified".

### Step 7: Final Verification

After the deploy is complete, run these tests:

**Functional tests:**
- Is the signup/login flow working?
- Is the payment flow working? (Make a real payment with a test card in Stripe live mode, then refund it)
- Are emails being delivered? (Not landing in spam?)
- Are webhooks working? (Is the plan activating after payment?)
- Are protected pages inaccessible without logging in?

**SEO tests (see saas-landing-seo):**
- Is sitemap.xml accessible?
- Is robots.txt accessible?
- Are OG images rendering correctly?

**Performance test:**
- Is the Lighthouse score 90+?
- Is the initial load time acceptable?

---

## Master checklist

Before declaring live, walk the full checklist in [references/master-checklist.md](references/master-checklist.md) (security, infrastructure, email, payment, SEO, monitoring, functional test). Minimum: live payment keys and production webhook verified, `NEXTAUTH_SECRET` unique, DNS and SSL working, test payment confirmed then refunded, error tracking and uptime monitoring on.

---

## Gotchas

- **Build error on first deploy.** Code that works locally can break on Vercel — client-only code in server components, missing environment variables, and case-sensitive filenames (Linux is case-sensitive, macOS is not) are the most common causes.
- **Vercel build cache.** Stale build cache sometimes causes issues. Clear it with Dashboard → "Redeploy" → "Clear Build Cache".
- **Preview vs. production environment variables.** In Vercel, each environment (Production, Preview, Development) can have its own variable set. Use test keys in Preview deploys and live keys in production.
- **DNS propagation requires patience.** Can take 24–48 hours. Don't panic when you "deployed but the site won't load" — wait for DNS propagation.
- **First test in Stripe live mode.** Make a small test payment with a real card in live mode, verify the webhook fired, then refund it from the Stripe dashboard. Don't say "I assume it works in production" — verify it.
- **Don't launch at night.** Launch at a time when you can respond to issues. Ideal: weekday morning.
- **Rollback plan.** If something goes wrong, you need to be able to revert to the previous deploy. On Vercel this is done with a single click (instant rollback to a previous deployment). Check for this capability when choosing a platform.
