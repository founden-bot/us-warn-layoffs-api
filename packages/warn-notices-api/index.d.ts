export interface WarnNotice {
  /** Never changes, so it tells a new notice from one you already have. */
  id: string;
  /** As filed. */
  employer: string;
  state: string;
  state_name: string;
  location: string | null;
  /** The day the notice was filed. Null where the state gives none: go by first_seen_at. */
  notice_date: string | null;
  /** The first day of the layoff or closing. */
  effective_date: string | null;
  jobs: number | null;
  closure: boolean | null;
  temporary: boolean | null;
  amendment: boolean;
  /** When the notice first reached us. */
  first_seen_at: string;
  page_url: string;
  source_name: string | null;
  source_url: string | null;
  notice_date_as_filed: string | null;
  effective_date_as_filed: string | null;
  /** Why a date above differs from the one on file. */
  date_note: string | null;
  industry_naics: string | null;
  industry: string | null;
  /** The name people use for the employer. */
  employer_known_as: string | null;
  employer_domain: string | null;
}

export interface NoticeFilters {
  /** Two-letter codes. */
  states?: string | string[];
  /** Only notices first seen on or after this day (YYYY-MM-DD or a Date). Up to 90 days back, a year with the Data Pass. */
  since?: string | Date;
  /** Only layoffs that have not started yet. */
  upcoming?: boolean;
  /** Only sites that close, in the states that say so (Texas, New Jersey, Ohio and Florida do not). */
  closure?: boolean;
  minJobs?: number;
  company?: string;
  /** Up to 200 company websites. */
  domains?: string | string[];
  /** NAICS 2022 codes. */
  industries?: string | string[];
  /** Up to 200, or 1,000 with the Data Pass. Default 200. */
  limit?: number;
}

export class WarnNoticesError extends Error {
  status: number;
}

export class WarnNotices {
  constructor(options: { apiKey: string; baseUrl?: string });
  notices(filters?: NoticeFilters): Promise<WarnNotice[]>;
  company(who: { domain: string } | { ticker: string } | { name: string }): Promise<Record<string, unknown>>;
}

export interface FeedNotice {
  id: string | null;
  title: string | null;
  state: string | null;
  description: string | null;
  url: string | null;
  firstSeen: Date;
}

export function latestNotices(options?: { baseUrl?: string }): Promise<FeedNotice[]>;

export interface CompanyLayoff {
  kind: "US layoff notice (WARN)" | "announced job cut" | "smaller workforce through attrition, not layoffs";
  employer: string;
  announced: string | null;
  /** The first day of the layoffs, where the notice gives one. */
  starts: string | null;
  workers: number | null;
  place: string | null;
  closing: boolean | null;
  linked_to_ai: boolean | null;
  source_url: string;
}

export interface CompanyLayoffs {
  found: boolean;
  asked: string;
  company: string;
  match: "exact" | "closest name" | null;
  /** One or two sentences, ready to show. */
  answer: string;
  /** With nothing found: employers on file whose longer name begins with the one asked for. */
  similar_names_on_file: string[];
  layoff_notices: number;
  workers_on_notices: number;
  newest_notice: string | null;
  /** Notices since January 2025 filed under the name of something the company owns, at least this many. Not in layoff_notices. */
  notices_under_other_names?: number;
  other_names_on_file?: string[];
  layoffs_still_ahead: number;
  job_cuts_announced: number;
  job_cuts_linked_to_ai: number;
  newest_job_cut: string | null;
  on_file_since: string;
  /** The newest three. */
  layoffs: CompanyLayoff[];
  /** The page to link to as the source. */
  page: string;
  credit: string;
  terms: string;
  full_record: string;
}

/** Ask for a free 30-day key: the address gets one email with a button, and the key follows once it is pressed. */
export function requestKey(who: { email: string; organisation?: string; baseUrl?: string }): Promise<{ status: "check_inbox"; message: string; free_for_days: number }>;

/** One company's layoffs in short. No key. */
export function layoffsOf(who: ({ company: string } | { domain: string } | { ticker: string }) & { baseUrl?: string }): Promise<CompanyLayoffs>;

export interface CompanyOnList {
  asked: string;
  found: boolean;
  company: string;
  match: "exact" | "closest name" | null;
  layoff_notices: number;
  workers_on_notices: number;
  newest_notice: string | null;
  /** Notices since January 2025 filed under the name of something the company owns, at least this many. Not in layoff_notices. */
  notices_under_other_names?: number;
  other_names_on_file?: string[];
  layoffs_still_ahead: number;
  /** The next layoff on file that has not started: its first day, its people and its place. */
  next_layoff_starts: string | null;
  next_layoff_workers: number | null;
  next_layoff_place: string | null;
  job_cuts_announced: number;
  job_cuts_linked_to_ai: number;
  newest_job_cut: string | null;
  notices_since: string | null;
  page: string | null;
  similar_names_on_file: string[];
  /** Why there is no answer for this entry, where there is none. */
  note: string | null;
}

export interface CompanyList {
  /** The list in a few sentences, ready to show. */
  answer: string;
  asked: number;
  with_layoff_notices: number;
  with_layoffs_still_ahead: number;
  with_job_cuts_linked_to_ai: number;
  nothing_on_file: number;
  /** One a company, in the order of the list. */
  companies: CompanyOnList[];
  left_out: string[];
  hear_when_one_files: { what: string; price: string; page: string; method: "POST"; url: string; body: Record<string, string>; then: string };
  every_notice: string;
  credit: string;
  terms: string;
}

/** Which companies of a list have layoffs on file: up to 100 names, web domains or stock tickers, mixed. No key; the list is not kept. */
export function layoffsOfList(companies: string[], options?: { baseUrl?: string }): Promise<CompanyList>;

/** Ask for an email when one of up to 200 companies files a layoff or closing notice. It starts once the person presses the button in our email. */
export function watchCompanies(who: { email: string; companies: string[]; baseUrl?: string }): Promise<{ status: "check_inbox"; message: string; free_for_days: number; already_filed?: { company: string; layoff_notices: number; workers_on_notices: number; next_layoff_starts: string | null }[]; may_have_filed?: string[] }>;
