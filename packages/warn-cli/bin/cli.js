#!/usr/bin/env node
import { getIndex, searchWarn, getRegisterCsv, exportWarnCsv, exportTickerWarnCsv } from "../src/index.js";

process.stdout.on("error", (err) => { if (err.code === "EPIPE") process.exit(0); throw err; });

const args = process.argv.slice(2);
const cmd = args[0];

function flag(name) {
  const idx = args.indexOf(`--${name}`);
  if (idx === -1) return undefined;
  return args[idx + 1];
}
function hasFlag(name) {
  return args.includes(`--${name}`);
}

const HELP = `Usage:
  ailayoffs-warn index                                     Live 0-100 AI job-loss index (keyless)
  ailayoffs-warn search <query>                            Search US WARN notices (keyless)
  ailayoffs-warn register                                  Download AI Layoffs Register CSV (keyless, CC BY 4.0)
  ailayoffs-warn export-warn [--state CA,NY] [--min-jobs N] [--closure] [--upcoming] [--since YYYY-MM-DD] [--key KEY]
                                                           Download full 2025+ US WARN CSV (Data Pass)
  ailayoffs-warn export-ticker [--since YYYY-MM-DD] [--key KEY]
                                                           Download 2019+ stock-ticker-keyed WARN CSV (Data Pass)

Environment:
  AILAYOFFS_API_KEY  Data Pass or licence API key (https://ailayoffs.org/pricing#pro-plans)
`;

async function main() {
  if (!cmd || cmd === "-h" || cmd === "--help" || cmd === "help") {
    process.stdout.write(HELP);
    return;
  }
  if (cmd === "index") {
    const data = await getIndex();
    process.stdout.write(JSON.stringify(data, null, 2) + "\n");
    return;
  }
  if (cmd === "search") {
    const q = args.slice(1).filter((a) => !a.startsWith("--")).join(" ").trim();
    if (!q) throw new Error("Provide a search query, e.g. ailayoffs-warn search amazon");
    const data = await searchWarn(q);
    process.stdout.write(JSON.stringify(data, null, 2) + "\n");
    return;
  }
  if (cmd === "register") {
    const csv = await getRegisterCsv();
    process.stdout.write(csv);
    return;
  }
  if (cmd === "export-warn") {
    const csv = await exportWarnCsv({
      apiKey: flag("key"),
      state: flag("state"),
      minJobs: flag("min-jobs"),
      closure: hasFlag("closure"),
      upcoming: hasFlag("upcoming"),
      since: flag("since"),
    });
    process.stdout.write(csv);
    return;
  }
  if (cmd === "export-ticker") {
    const csv = await exportTickerWarnCsv({
      apiKey: flag("key"),
      since: flag("since"),
    });
    process.stdout.write(csv);
    return;
  }
  throw new Error(`Unknown command: ${cmd}\n\n${HELP}`);
}

main().catch((err) => {
  process.stderr.write(`Error: ${err.message}\n`);
  process.exit(1);
});
