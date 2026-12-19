const DEFAULT_BASE = "https://ailayoffs.org";

function cleanBase(opts) {
  return (opts && opts.baseUrl ? opts.baseUrl : DEFAULT_BASE).replace(/\/+$/, "");
}

async function callMcpTool(name, args = {}, opts = {}) {
  const endpoint = `${cleanBase(opts)}/mcp`;
  const res = await fetch(endpoint, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Accept": "application/json, text/event-stream",
      "User-Agent": "@ailayoffs/ai-tools/1.0.1",
    },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: { name, arguments: args },
    }),
  });
  if (!res.ok) throw new Error(`AI Layoffs MCP HTTP ${res.status}`);
  const text = await res.text();
  const dataLine = text.split(/\r?\n/).find((l) => l.startsWith("data:"));
  const parsed = JSON.parse(dataLine ? dataLine.slice(5).trim() : text.trim());
  if (parsed.error) throw new Error(parsed.error.message || "MCP tool error");
  const result = parsed.result || {};
  if (result.isError) {
    const msg = result.content && result.content[0] && result.content[0].text;
    throw new Error(msg || "MCP tool returned an error");
  }
  if (result.structuredContent) return result.structuredContent;
  const contentText = result.content && result.content[0] && result.content[0].text;
  try {
    return contentText ? JSON.parse(contentText) : result;
  } catch {
    return { text: contentText || "" };
  }
}

export const TOOL_SCHEMAS = [
  {
    name: "get_ai_layoffs_index",
    description:
      "Current reading of the AI Layoffs Index (0-100 score of AI-attributed job-loss pressure), band, uncertainty range, monthly change, component breakdown, and ready-to-use citation.",
    parameters: { type: "object", properties: {} },
  },
  {
    name: "count_ai_job_losses",
    description:
      "Published count of AI-attributed job losses this year: disclosed roles, employer-attributed roles, evidence-weighted headline total, and independent Challenger, Gray & Christmas US benchmark.",
    parameters: { type: "object", properties: {} },
  },
  {
    name: "get_upcoming_layoffs",
    description:
      "Scheduled future US WARN Act layoffs and facility closures by effective month (e.g. '2027-01' for January 2027, '2027-02' for February 2027) or next 90 days across 43 states and Washington DC, with monthly/state totals and largest scheduled employers.",
    parameters: {
      type: "object",
      properties: {
        month: { type: "string", description: "Optional calendar month YYYY-MM (e.g. '2027-01', '2027-02'). Omit for full 90-day upcoming window." },
        state: { type: "string", description: "Optional two-letter US state or DC code (e.g. 'CA', 'NY', 'TX')" },
        closures_only: { type: "boolean", description: "Only permanent plant, warehouse, or office closures" },
        limit: { type: "integer", minimum: 1, maximum: 50 },
      },
      additionalProperties: false,
    },
  },
  {
    name: "search_warn_notices",
    description:
      "Search daily US WARN Act layoff and facility closure filings across 43 states and Washington DC (9,574+ notices since Jan 2025, including scheduled 2027 layoffs). Filter by employer, state array (e.g. ['CA', 'NY']), city/place, date range, min_workers, or closures_only.",
    parameters: {
      type: "object",
      properties: {
        employer: { type: "string", description: "Employer name or words as filed (e.g. 'Boeing', 'Qualcomm')" },
        state: {
          type: "array",
          items: { type: "string" },
          maxItems: 5,
          description: "Up to 5 two-letter US state or DC codes (e.g. ['CA', 'NY'])",
        },
        place: { type: "string", description: "City, county, or site (e.g. 'San Diego', 'Seattle')" },
        since: { type: "string", description: "Earliest notice date YYYY, YYYY-MM, or YYYY-MM-DD" },
        until: { type: "string", description: "Latest notice date YYYY, YYYY-MM, or YYYY-MM-DD" },
        min_workers: { type: "integer", description: "Minimum workers affected" },
        closures_only: { type: "boolean", description: "Only permanent facility closures" },
        sort: { type: "string", enum: ["newest", "largest"] },
        limit: { type: "integer", minimum: 1, maximum: 50 },
      },
      additionalProperties: false,
    },
  },
  {
    name: "get_company_ai_layoffs",
    description:
      "Check whether a specific company cut jobs because of AI. Returns the primary-source AI Layoffs Register verdict (explicit, mixed, or press-blamed), employer quotes, and source URLs.",
    parameters: {
      type: "object",
      properties: {
        company: { type: "string", description: "Company name (e.g. 'Salesforce', 'Klarna', 'IBM')" },
      },
      required: ["company"],
      additionalProperties: false,
    },
  },
  {
    name: "search_ai_layoff_events",
    description:
      "Filter the source-cited AI layoffs register by free text query, company, attribution level, evidence tier, execution status, country, sector, affected role, or date range.",
    parameters: {
      type: "object",
      properties: {
        query: { type: "string" },
        company: { type: "string" },
        sector: { type: "string" },
        role: { type: "string" },
        country: { type: "string" },
        us_only: { type: "boolean" },
        counted_only: { type: "boolean" },
        since: { type: "string" },
        until: { type: "string" },
        sort: { type: "string", enum: ["newest", "oldest", "largest"] },
        limit: { type: "integer", minimum: 1, maximum: 50 },
      },
      additionalProperties: false,
    },
  },
  {
    name: "calculate_severance_runway",
    description:
      "Compute an affected US worker's exact post-layoff cash runway in months using annual salary, tenure, severance weeks, state unemployment cap, monthly burn, and optional savings or remote AI-work bridge hours.",
    parameters: {
      type: "object",
      properties: {
        annual_salary_usd: { type: "number" },
        tenure_years: { type: "number" },
        severance_weeks: { type: "number" },
        state_code: { type: "string", description: "Two-letter US state or DC code (e.g. 'CA', 'NY', 'TX')" },
        monthly_burn_usd: { type: "number" },
        liquid_savings_usd: { type: "number" },
        ai_work_hours_per_week: { type: "number" },
        ai_work_hourly_usd: { type: "number" },
      },
      required: ["annual_salary_usd", "tenure_years", "severance_weeks", "state_code", "monthly_burn_usd"],
      additionalProperties: false,
    },
  },
  {
    name: "get_layoff_recovery_guide",
    description:
      "Return one of AI Layoffs' 12 structured layoff-recovery and income-bridge guides (severance negotiation, COBRA vs ACA, 401(k) rollovers, WARN rights, H-1B, equity).",
    parameters: {
      type: "object",
      properties: {
        slug: { type: "string" },
        topic: { type: "string" },
      },
      additionalProperties: false,
    },
  },
  {
    name: "get_2027_workforce_impact",
    description:
      "Return one of AI Layoffs' 8 researched 2027 AI-automation workforce-impact and Q1 2027 corporate restructuring hubs.",
    parameters: {
      type: "object",
      properties: {
        slug: { type: "string" },
        topic: { type: "string" },
      },
      additionalProperties: false,
    },
  },
];

/** Ready-to-pass OpenAI / ChatGPT function-calling tool definitions. */
export const openAiTools = TOOL_SCHEMAS.map((t) => ({
  type: "function",
  function: { name: t.name, description: t.description, parameters: t.parameters },
}));

/** Ready-to-pass Anthropic Claude Messages API tool definitions. */
export const anthropicTools = TOOL_SCHEMAS.map((t) => ({
  name: t.name,
  description: t.description,
  input_schema: t.parameters,
}));

/** Execute any AI Layoffs tool by name (OpenAI, Anthropic, Vercel AI SDK, LangChain, custom agents). */
export async function executeTool(name, args = {}, opts = {}) {
  return callMcpTool(name, args, opts);
}

export const getAiLayoffsIndex = (opts = {}) => callMcpTool("get_ai_layoffs_index", {}, opts);
export const countAiJobLosses = (opts = {}) => callMcpTool("count_ai_job_losses", {}, opts);
export const searchWarnNotices = (args = {}, opts = {}) => callMcpTool("search_warn_notices", args, opts);
export const getCompanyAiLayoffs = (company, opts = {}) => callMcpTool("get_company_ai_layoffs", { company }, opts);
export const searchAiLayoffEvents = (args = {}, opts = {}) => callMcpTool("search_ai_layoff_events", args, opts);
export const calculateSeveranceRunway = (args, opts = {}) => callMcpTool("calculate_severance_runway", args, opts);
export const getLayoffRecoveryGuide = (args = {}, opts = {}) => callMcpTool("get_layoff_recovery_guide", args, opts);
export const get2027WorkforceImpact = (args = {}, opts = {}) => callMcpTool("get_2027_workforce_impact", args, opts);
export const getUpcomingLayoffs = (args = {}, opts = {}) => callMcpTool("get_upcoming_layoffs", args, opts);
