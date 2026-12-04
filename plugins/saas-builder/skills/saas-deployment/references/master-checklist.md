# SaaS Deployment: production migration master checklist

### Security
- [ ] `NEXTAUTH_SECRET` generated uniquely for production
- [ ] Payment keys switched to live mode
- [ ] Webhook URLs updated to production domain
- [ ] Webhook signature verification active
- [ ] `.env.local` and sensitive files in `.gitignore`
- [ ] Rate limiting active at least on login and webhook endpoints
- [ ] Error tracking (Sentry) set up

### Infrastructure
- [ ] Production database instance created and connected
- [ ] Connection pooling configured (serverless environment)
- [ ] Domain DNS records configured
- [ ] SSL certificate active (HTTPS working)
- [ ] www → non-www redirect configured

### Email
- [ ] Email DNS records (SPF, DKIM, DMARC) verified
- [ ] Email domain verified by the service
- [ ] Test email sent and confirmed to arrive in inbox

### Payment
- [ ] Products and prices created in live mode
- [ ] Production webhook endpoint added and tested
- [ ] Customer portal configured
- [ ] Test payment made and plan activation confirmed (then refund)

### SEO
- [ ] sitemap.xml accessible
- [ ] robots.txt accessible
- [ ] OG images tested
- [ ] Site added to Google Search Console
- [ ] Lighthouse score 90+

### Monitoring
- [ ] Uptime monitoring set up (BetterStack / UptimeRobot)
- [ ] Error tracking set up (Sentry)
- [ ] Analytics active

### Final Functional Test
- [ ] Signup/login flow working
- [ ] Payment flow working
- [ ] Emails being delivered
- [ ] Webhooks working
- [ ] Protected pages are protected
- [ ] Health check endpoint responding
- [ ] Build completing without errors

---

