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
  layoff_notices: number;
  workers_on_notices: number;
  newest_notice: string | null;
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
