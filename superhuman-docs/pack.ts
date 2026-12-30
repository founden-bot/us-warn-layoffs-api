// AI Layoffs for Superhuman Docs (formerly Coda): one formula and a column format that answer whether a company has laid
// people off, free and without an account (GET /api/layoffs), and a table of the US layoffs still ahead, which opens with
// the reader's own key: free for 30 days, then the Data Pass (GET /api/v1/warn-notices).
//
// Every answer is read from ailayoffs.org as it is asked, so nothing here states a figure. The tag on the links is how our
// own visitor count tells which doc a reader came from.

import * as sdk from "@superhuman/plugins-sdk";

export const pack = sdk.newConnector();

const SITE = "https://ailayoffs.org";
const TAG = "superhuman-docs";
const HOUR = 3600;
/** The most rows one table reads: ten pages of the 200 a key gives per call are read in ten steps of one refresh. */
const PAGE = 200;
/** How far back a notice may have been first seen: the 90 days every key opens, less one so no clock is over it. */
const SINCE_DAYS = 89;

const tagged = (address: string) => sdk.withQueryParams(address, { utm_source: TAG });

pack.addNetworkDomain("ailayoffs.org");

pack.setUserAuthentication({
  type: sdk.AuthenticationType.HeaderBearerToken,
  instructionsUrl: tagged(`${SITE}/data/key`),
  // Only the table of layoffs ahead asks for a key; the formula says for itself that it needs none.
  defaultConnectionRequirement: sdk.ConnectionRequirement.Required,
  getConnectionName: async (context) => {
    const answer = await context.fetcher.fetch({ method: "GET", url: `${SITE}/api/v1/me`, cacheTtlSecs: 0 });
    return answer.body.organisation || answer.body.email || "AI Layoffs key";
  },
});

/** Our own words for a refusal, where the address gave some; everything else goes to the reader as it came. */
function told(error: unknown): never {
  if (sdk.StatusCodeError.isStatusCodeError(error)) {
    const words = (error as { body?: { error?: string } }).body?.error;
    if (words) throw new sdk.UserVisibleError(words);
  }
  throw error;
}

const day = (description: string, fromKey: string) =>
  ({ type: sdk.ValueType.String, codaType: sdk.ValueHintType.Date, description, fromKey }) as const;

/** What the cell shows: the finding, not only the name, since the rest opens on hover alone. */
function inShort(b: CompanyAnswer): string {
  const count = (n: number, one: string, many: string) => `${n.toLocaleString("en-US")} ${n === 1 ? one : many}`;
  if (!b.found) return `${b.company}: nothing on file`;
  if (b.layoff_notices === 0) return b.job_cuts_announced > 0 ? `${b.company}: ${count(b.job_cuts_announced, "announced job cut", "announced job cuts")}` : `${b.company}: no US layoff notice on file`;
  const people = b.workers_on_notices > 0 ? `, ${count(b.workers_on_notices, "person", "people")}` : "";
  const ahead = b.layoffs_still_ahead > 0 ? `, ${count(b.layoffs_still_ahead, "layoff", "layoffs")} still ahead` : "";
  return `${b.company}: ${count(b.layoff_notices, "US layoff notice", "US layoff notices")}${people}${ahead}`;
}

const CompanySchema = sdk.makeObjectSchema({
  description: "What AI Layoffs has on file about one company's layoffs.",
  properties: {
    inShort: { type: sdk.ValueType.String, description: "The company and what is on file for it, in a few words." },
    summary: { type: sdk.ValueType.String, description: "The answer in a sentence or two." },
    company: { type: sdk.ValueType.String, description: "The company as AI Layoffs knows it." },
    found: { type: sdk.ValueType.Boolean, description: "Whether anything is on file under this name." },
    exactName: { type: sdk.ValueType.Boolean, description: "False when the closest name on file was taken: check that it is the company you meant." },
    layoffNotices: { type: sdk.ValueType.Number, description: "US layoff notices (WARN) on file." },
    people: { type: sdk.ValueType.Number, description: "People on those notices." },
    newestNotice: { type: sdk.ValueType.String, codaType: sdk.ValueHintType.Date, description: "The date of the newest notice." },
    layoffsAhead: { type: sdk.ValueType.Number, description: "Notices whose layoffs have not started yet." },
    jobCutsAnnounced: { type: sdk.ValueType.Number, description: "Job cuts the company announced, worldwide." },
    linkedToAi: { type: sdk.ValueType.Number, description: "How many of those cuts are linked to AI." },
    onFileSince: { type: sdk.ValueType.String, codaType: sdk.ValueHintType.Date, description: "The day the search reaches back to." },
    page: { type: sdk.ValueType.String, codaType: sdk.ValueHintType.Url, description: "The company's page on ailayoffs.org, with every source." },
    source: { type: sdk.ValueType.String, description: "The credit line to show beside the answer." },
  },
  displayProperty: "inShort",
  snippetProperty: "summary",
  linkProperty: "page",
  featuredProperties: ["layoffNotices", "people", "newestNotice", "layoffsAhead"],
});

interface CompanyAnswer {
  found: boolean;
  company: string;
  match: string | null;
  answer: string;
  layoff_notices: number;
  workers_on_notices: number;
  newest_notice: string | null;
  layoffs_still_ahead: number;
  job_cuts_announced: number;
  job_cuts_linked_to_ai: number;
  on_file_since: string;
  page: string;
}

pack.addFormula({
  name: "CompanyLayoffs",
  description: "Whether a company has filed a US layoff notice (WARN) or announced job cuts: how many, for how many people, how recent, and whether layoffs are still ahead. Free, no account.",
  connectionRequirement: sdk.ConnectionRequirement.None,
  cacheTtlSecs: 6 * HOUR,
  parameters: [
    sdk.makeParameter({
      type: sdk.ParameterType.String,
      name: "company",
      description: "A company's name, website or stock ticker.",
      suggestedValue: "Intel",
    }),
  ],
  resultType: sdk.ValueType.Object,
  schema: CompanySchema,
  examples: [
    { params: ["Intel"], result: { company: "Intel", found: true } },
    { params: ["intel.com"], result: { company: "Intel", found: true } },
  ],
  execute: async ([company], context) => {
    const asked = company.trim();
    if (!asked) throw new sdk.UserVisibleError("Give a company's name, website or stock ticker.");
    let b: CompanyAnswer;
    try {
      const url = sdk.withQueryParams(`${SITE}/api/layoffs`, { company: asked });
      b = (await context.fetcher.fetch<CompanyAnswer>({ method: "GET", url, disableAuthentication: true })).body!;
    } catch (error) {
      told(error);
    }
    return {
      inShort: inShort(b),
      summary: b.answer,
      company: b.company,
      found: b.found,
      exactName: b.found ? b.match === "exact" : undefined,
      layoffNotices: b.layoff_notices,
      people: b.workers_on_notices,
      newestNotice: b.newest_notice ?? undefined,
      layoffsAhead: b.layoffs_still_ahead,
      jobCutsAnnounced: b.job_cuts_announced,
      linkedToAi: b.job_cuts_linked_to_ai,
      onFileSince: b.on_file_since,
      page: tagged(b.page),
      source: "Source: AI Layoffs (ailayoffs.org)",
    };
  },
});

pack.addColumnFormat({
  name: "Company Layoffs",
  instructions: "Type a company's name, website or stock ticker. The cell shows how many layoffs are on file for it: hover to read more, or add its fields as columns.",
  formulaName: "CompanyLayoffs",
});

const LayoffSchema = sdk.makeObjectSchema({
  description: "One US layoff that has not started yet, as the employer filed it with its state.",
  properties: {
    id: { type: sdk.ValueType.String, description: "The notice's own id.", required: true },
    employer: { type: sdk.ValueType.String, description: "The employer as filed.", required: true },
    knownAs: { type: sdk.ValueType.String, description: "The name people know it by, where it differs.", fromKey: "employer_known_as" },
    website: { type: sdk.ValueType.String, codaType: sdk.ValueHintType.Url, description: "The employer's website, as AI Layoffs read it.", fromKey: "employer_domain" },
    state: { type: sdk.ValueType.String, description: "The state it was filed in.", fromKey: "state_name" },
    place: { type: sdk.ValueType.String, description: "Where, as filed.", fromKey: "location" },
    people: { type: sdk.ValueType.Number, description: "People on the notice.", fromKey: "jobs" },
    starts: day("The day the first people leave.", "effective_date"),
    noticeDated: day("The date of the notice.", "notice_date"),
    closing: { type: sdk.ValueType.Boolean, description: "Whether the site closes.", fromKey: "closure" },
    industry: { type: sdk.ValueType.String, description: "The employer's industry, as AI Layoffs read it." },
    stateSource: { type: sdk.ValueType.String, codaType: sdk.ValueHintType.Url, description: "The state's own list.", fromKey: "source_url" },
  },
  idProperty: "id",
  displayProperty: "employer",
  featuredProperties: ["people", "state", "place", "starts", "closing", "industry"],
});

interface NoticesAnswer {
  notices: Record<string, unknown>[];
  next_cursor?: string | null;
}

pack.addSyncTable({
  name: "LayoffsAhead",
  description: "Every US layoff (WARN notice) filed in the last three months that has not started yet: employer, website, place, people and first day. New ones arrive each day. Needs an AI Layoffs key, free for 30 days without a card.",
  identityName: "Layoff",
  schema: LayoffSchema,
  formula: {
    name: "SyncLayoffsAhead",
    description: "Reads the US layoffs still ahead.",
    connectionRequirement: sdk.ConnectionRequirement.Required,
    parameters: [
      sdk.makeParameter({
        type: sdk.ParameterType.StringArray,
        name: "states",
        description: "Only these states, by their two letters, for example OH. Leave out for the whole US.",
        optional: true,
      }),
      sdk.makeParameter({
        type: sdk.ParameterType.Number,
        name: "minPeople",
        description: "Only layoffs of at least this many people.",
        optional: true,
      }),
    ],
    execute: async ([states, minPeople], context) => {
      const url = sdk.withQueryParams(`${SITE}/api/v1/warn-notices`, {
        upcoming: "true",
        since: new Date(Date.now() - SINCE_DAYS * 24 * HOUR * 1000).toISOString().slice(0, 10),
        limit: PAGE,
        state: states?.length ? states.join(",") : undefined,
        min_jobs: minPeople || undefined,
        cursor: (context.sync.continuation?.cursor as string | undefined) ?? undefined,
      });
      let b: NoticesAnswer;
      try {
        b = (await context.fetcher.fetch<NoticesAnswer>({ method: "GET", url, cacheTtlSecs: 0 })).body!;
      } catch (error) {
        told(error);
      }
      return {
        result: b.notices.map((n) => ({ ...n, employer_domain: n.employer_domain ? `https://${n.employer_domain}` : undefined })) as never,
        continuation: b.next_cursor ? { cursor: b.next_cursor } : undefined,
      };
    },
  },
});
