#!/usr/bin/env node
// Which companies on a list have layoffs on file? npx warn-notices-api companies.txt
import { readFile } from "node:fs/promises";
import { layoffsOfList } from "./index.js";

const HELP = `Which companies on a list have layoffs on file?

  npx warn-notices-api companies.txt            one company a line: a name, a web domain or a stock ticker
  npx warn-notices-api Boeing intel.com NYSE:F  or name them here
  cat companies.txt | npx warn-notices-api -    or pipe them in

  --json   everything, as JSON

Free, no key. The list is not kept. https://ailayoffs.org/data/warn-notices-api`;

const args = process.argv.slice(2);
const json = args.includes("--json");
const given = args.filter((a) => a !== "--json");
if (given.length === 0 || given.includes("--help") || given.includes("-h")) {
  console.log(HELP);
  process.exit(given.length === 0 ? 1 : 0);
}

const lines = (text) => text.split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
async function piped() {
  let all = "";
  for await (const part of process.stdin) all += part;
  return all;
}

let companies = given;
if (given.length === 1 && given[0] === "-") companies = lines(await piped());
else if (given.length === 1) companies = await readFile(given[0], "utf8").then(lines, () => given);

try {
  const rows = [];
  for (let i = 0; i < companies.length; i += 100) {
    const answer = await layoffsOfList(companies.slice(i, i + 100));
    if (json) rows.push(...answer.companies);
    else {
      console.log(answer.answer, "\n");
      for (const c of answer.companies) {
        const next = c.next_layoff_starts ? `, next layoff ${c.next_layoff_starts}` : "";
        const like = c.similar_names_on_file.length ? ` (on file: ${c.similar_names_on_file.join("; ")})` : "";
        console.log(c.found ? `${c.company}: ${c.layoff_notices} notices, ${c.workers_on_notices} workers${next}  ${c.page}` : `${c.asked}: nothing on file${like}`);
      }
      if (i + 100 >= companies.length) console.log(`\n${answer.hear_when_one_files.what}\n${answer.hear_when_one_files.price} ${answer.hear_when_one_files.page}`);
    }
  }
  if (json) console.log(JSON.stringify(rows, null, 2));
} catch (error) {
  console.error(error.message);
  process.exit(1);
}
