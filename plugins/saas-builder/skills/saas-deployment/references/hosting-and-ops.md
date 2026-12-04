# SaaS Deployment: hosting choice and operations

Load when choosing a host, or after go-live for monitoring, CI/CD, backups and scaling.

---

## Choosing a Hosting Platform

### Vercel — Our Default Recommendation

**When to choose:** For almost any project using Next.js.

Why: The hosting platform by the company that makes Next.js. Zero configuration — connect your repo, deploy, done. Automatic preview deployments (a separate URL for each PR), global low latency via edge network, built-in analytics and Web Vitals measurement, free SSL.

Free tier limits: 100 GB bandwidth/month, 100 hours build time, serverless functions with a 10-second timeout. More than enough for most early-stage SaaS.

When it falls short: Long-running background jobs (operations exceeding 10 seconds), applications requiring WebSockets (Vercel has limited WebSocket support), those who want their own database on the same platform.

### Railway

**When to choose:** For those who want database and application on a single platform.

Why: Hosts services like PostgreSQL, Redis, and MySQL on the same platform. Cron job and background worker support. Ability to run Docker containers.

Free tier: $5 credit/month. Sufficient for small projects but quickly requires a paid plan as traffic grows.

### Fly.io

**When to choose:** For projects requiring global distribution, container-based deployment, WebSockets, or long-lived connections.

Why: Runs containers across multiple regions. Persistent volume (persistent disk) support. WebSockets and long-polling are natively supported.

Extra overhead: Writing and managing a Dockerfile is required. Not as "zero configuration" as Vercel or Railway.

---

## Monitoring and Operations

Once the application is in production, monitoring is vital. You can't fix an error you can't see, and you can't respond to an outage you don't know about.

### Uptime Monitoring

An external service that regularly checks whether your application is accessible. Point it to your health check endpoint (/api/health) to check every minute.

Recommended services: BetterStack (formerly Better Uptime), UptimeRobot. Both have sufficient free tiers.

You'll receive an email or SMS notification when there's an outage — you'll know before your customers do.

### Error Tracking

A service that collects, groups, and alerts on errors in your application. Users don't report errors — they leave silently.

Recommended: Sentry. Its free tier is sufficient for most early-stage SaaS. Integration is simple — just a few lines of configuration.

What Sentry provides:
- Error message and stack trace
- Which user experienced it
- Which browser/device
- Error frequency and trends
- Alert when a new error is detected

### Analytics

For understanding how users use the application.

To start: Vercel Analytics (free, built-in) or Plausible (privacy-focused, simple). Google Analytics is also an option but requires cookie consent for GDPR.

Key metrics to track:
- Monthly visitor count
- Signup rate (visitor → signup)
- Conversion rate (signup → payment)
- Active user count (daily/weekly/monthly)
- Churn rate (cancellations / total subscribers)

### Log Management

Vercel, Railway, and Fly.io all offer built-in log viewing. Sufficient to start. As you scale, move to a log aggregation service like Axiom, Datadog, or LogTail.

---

## CI/CD (Continuous Integration / Continuous Deployment)

### Simple Approach (Recommended to Start)

When Vercel or Railway is connected to your GitHub repo, CI/CD already happens:
- Push to `main` branch → automatic production deploy
- PR opened → automatic preview deploy (Vercel)

This is sufficient for most early-stage SaaS.

### Additional Checks with GitHub Actions

As you grow, add automated pre-deploy checks:
- Lint (code style check)
- Build test (does the build succeed?)
- Type check (any TypeScript errors?)
- Optional: test suite (unit and integration tests)

If these checks fail on a PR, the merge can be blocked — preventing broken code from reaching production.

---

## Backup Strategy

### Database Backup

- MongoDB Atlas: Automatic daily backup (included on the free tier)
- Supabase: Point-in-time recovery included on the Pro plan; weekly backup on the free plan
- Railway PostgreSQL: Manual backup with pg_dump or automatic backup (paid plan)

### Code Backup

Git already versions all code. Code is safe as long as the GitHub/GitLab repo isn't deleted. Extra precaution: keep a local clone up to date.

### Environment Variable Backup

If the platform (Vercel, Railway) crashes, your environment variables may be lost. Keep a copy in a secure place (a password manager like 1Password or Bitwarden).

---

## Scaling Considerations (As You Grow)

Don't think about scaling in the early stage — avoid premature optimisation. But keep these points in mind:

**As you grow on Vercel:**
- Function timeout (hobby: 10s, pro: 60s) can become a bottleneck → move heavy processing to background jobs (Inngest, Trigger.dev)
- If bandwidth limit is exceeded → move to the Pro plan
- Global distribution for Edge Functions is automatic

**As you grow on the database:**
- Connection pooling: connections are quickly exhausted on serverless → use a pooler
- Indexes: create them when queries slow down, not upfront
- Read replica: distributes database load in read-heavy applications

**General principle:** "Measure before optimising." Unless you've experienced a bottleneck, your current setup is sufficient.

---

