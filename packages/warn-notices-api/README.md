# WARN notices API client

New US layoff and closing notices from 44 states and Washington DC, as typed objects. Employers with 100 or more people usually have to tell their state about 60 days before a large layoff (the WARN Act). Each state publishes its own list, and [AI Layoffs](https://ailayoffs.org/data/warn-notices-api) reads them every day into one format.

No dependencies. Node 18 or later, Deno, Bun and edge runtimes.

```bash
npm install warn-notices-api
```

## Without a key: the 40 newest

```js
import { latestNotices } from "warn-notices-api";

for (const n of await latestNotices()) console.log(n.state, n.title);
```

## Without a key: one company

```js
import { layoffsOf } from "warn-notices-api";

const intel = await layoffsOf({ company: "Intel" }); // or { domain: "intel.com" }, { ticker: "INTC" }
console.log(intel.answer, intel.page);
```

The answer is a sentence you can show, the counts, the newest three layoffs with their source, and the page to credit. Free in a product too, with a visible link to that page.

## Without a key: a whole list of companies

```bash
npx warn-notices-api companies.txt
```

One company a line: a name, a web domain or a stock ticker, mixed as you have them. Or from code, up to 100 a call:

```js
import { layoffsOfList, watchCompanies } from "warn-notices-api";

const mine = await layoffsOfList(["Boeing", "intel.com", "NYSE:F", "Tyson Foods"]);
console.log(mine.answer);
for (const c of mine.companies) console.log(c.company, c.layoff_notices, c.next_layoff_starts, c.page);

// an email the morning after one of them files a layoff or closing notice: free for 30 days, no card, then $49 a month
await watchCompanies({ email: "you@company.com", companies: ["Boeing", "Acme Supply, Toledo, Ohio"] });
```

The list is not kept when you check it. The watch starts once you press the button in our email, and also finds notices filed under the name of a subsidiary or a plant. Of 100 notices at listed companies, 18 carry such a name: Phillips 66 files as Sentinel Transportation, Microsoft as LinkedIn.

## With a key: filters, dates and company websites

A key is free for 30 days, no card. Ask for it with your own address, on [the page](https://ailayoffs.org/data/key) or from code. We email you a button, and the key follows once you press it.

```js
import { requestKey } from "warn-notices-api";

await requestKey({ email: "you@company.com" });
```

```js
import { WarnNotices } from "warn-notices-api";

const warn = new WarnNotices({ apiKey: process.env.AILAYOFFS_KEY });

// what came in since yesterday, 50 people or more
const yesterday = new Date(Date.now() - 86_400_000);
const fresh = await warn.notices({ since: yesterday, minJobs: 50 });

// which of my accounts filed a notice (up to 200 websites a call)
const mine = await warn.notices({ domains: ["boeing.com", "adoreme.com"], since: "2026-10-01" });

// factories and other sites that close in California and New York, still ahead
const closing = await warn.notices({ states: ["CA", "NY"], closure: true, upcoming: true });

// everything on one employer
const amazon = await warn.company({ domain: "amazon.com" });
```

A notice carries a stable `id`, the employer as filed and the name people know it by, its website and industry, the state and place, `notice_date`, `effective_date`, `jobs`, `closure`, and `first_seen_at`. Some states, New Jersey and Pennsylvania among them, give no filing day: there `notice_date` is null, so ask with `since`, which goes by the day a notice was first seen.

| Filter | What it does |
| --- | --- |
| `states` | One or more two-letter codes |
| `since` | First seen on or after this day |
| `upcoming` | Has not started yet |
| `closure` | The site closes, in the states that say so (Texas, New Jersey, Ohio and Florida do not) |
| `minJobs` | At least this many people |
| `company` | Words in the employer's name |
| `domains` | Up to 200 company websites |
| `industries` | NAICS codes, such as `622` for hospitals |
| `limit` | Up to 200 a call, 1,000 with the Data Pass |

## Price

Free for 30 days. After that $29 a month keeps the notices open, and $99 a month adds a year of history, the job titles being cut and the official to contact, where a state publishes the employers' letters.

If you only need the raw notices, WARN Index gives them away. [Ten WARN notice services compared](https://ailayoffs.org/data/compare) says which one fits what.

Questions: hello@ailayoffs.org. MIT licence for this client; the data has [its own terms](https://ailayoffs.org/data/warn-notices-api).
