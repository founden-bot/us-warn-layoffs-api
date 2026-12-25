# B2B RevOps & Outbound Playbook: Live Restructuring and AI-Replacement Signals in Clay, CRM & Webhooks

When a company files a statutory US WARN layoff or facility closure notice (typically 60 days ahead of the cut) or explicitly attributes a restructuring to AI, three B2B buying and risk windows open at once:

1. **Vendor budget shifts:** companies citing AI or automation in a restructuring are actively reallocating budget from headcount to software, automation, and leaner ops tools.
2. **Account churn & renewal risk:** B2B SaaS account managers and RevOps teams need 60-day advance notice when an active customer is cutting staff or closing a site.
3. **Competitor displacement & Q1 outbound timing:** outbound agencies and GTM engineers can time targeted outreach around verifiable, source-cited organizational changes rather than generic scraped news.

Interactive live signal preview, account-domain matcher, and 25-row sample CSV export:
**https://ailayoffs.org/data/revops**

---

## 1. Clay HTTP API Column (Enrich Any Account Table by Domain)

In any Clay table containing a `Company Domain` column, add an **HTTP API** enrichment column:

- **Method:** `GET`
- **Endpoint:** `https://ailayoffs.org/api/v1/company?domain={{Company Domain}}`
- **Headers:** `Authorization: Bearer YOUR_KEY`

Fields to map into Clay columns:
- `matched` (boolean)
- `summary.job_cuts` (integer)
- `summary.job_cuts_linked_to_ai` (integer)
- `summary.latest_job_cut` (YYYY-MM-DD)
- `summary.warn_notices` (integer)
- `summary.warn_jobs` (integer)
- `summary.latest_warn_notice` (YYYY-MM-DD)
- `job_cuts[0].what_the_employer_said` (string)

Test with curl:

```bash
curl "https://ailayoffs.org/api/v1/company?domain=salesforce.com" \
  -H "Authorization: Bearer YOUR_KEY"
```

---

## 2. Daily Domain-Matched Signal Feed (Clay Webhook / n8n / Make / Zapier)

Pull newly recorded US WARN filings and corporate AI-replacement restructurings that carry a verified `company_domain`, deduplicated on stable `signal_id`:

```bash
# JSON feed (newest 30 days, domain-matched, 50+ workers)
curl "https://ailayoffs.org/api/v1/revops-feed?window=recent-30d&has_domain=true&min_jobs=50" \
  -H "Authorization: Bearer YOUR_KEY"

# AI-replacement signals only (POST JSON body for Clay / webhook / agents)
curl -X POST "https://ailayoffs.org/api/v1/revops-feed" \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"window":"jan-2027","signal_type":"ai_replacement","has_domain":true}'

# Direct UTF-8 CSV export for Clay / HubSpot / Salesforce import
curl "https://ailayoffs.org/api/v1/revops-feed?window=recent-30d&has_domain=true&format=csv" \
  -H "Authorization: Bearer YOUR_KEY" \
  -o revops-restructuring-signals.csv
```

Ready-to-import n8n workflow template (polls `/api/v1/revops-feed`, deduplicates on `signal_id`, classifies the outbound play, and pushes to a Clay Webhook URL):
- [`examples/n8n-revops-layoff-signals.json`](./n8n-revops-layoff-signals.json)

---

## 3. Free Sample & Account Check (No Key Required)

- Live 25-row sample CSV (no auth): `https://ailayoffs.org/api/revops-feed?has_domain=true&format=csv`
- Bulk check up to 100 target accounts (no auth):
  ```bash
  curl -X POST "https://ailayoffs.org/api/v1/company-list" \
    -H "Content-Type: application/json" \
    -d '{"companies":["amazon.com","salesforce.com","intel.com","workday.com"]}'
  ```

---

## 4. Access & Pricing

- **Free 30-day API trial key (no card):** https://ailayoffs.org/data/revops#free-key (or `POST https://ailayoffs.org/api/v1/keys` with `{"email":"you@company.com"}`)
- **CSV & API Data Pass ($99/mo or $990/yr):** instant Stripe checkout, up to 1,000 rows per API call, full 2019+ ticker-matched WARN CSV, all 2025+ US WARN CSV, daily email alerts, and tax invoice.
- **5-Seat Team Data Pass ($249/mo or $2,490/yr):** built for outbound agencies and RevOps teams sharing access across up to 5 seats.
- **Daily Slack / Teams / Google Chat / Discord channel webhook alerts:** https://ailayoffs.org/integrations/slack
