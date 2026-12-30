# What changed in the January 2027 US layoff calendar?

**Six California entries account for all 778 jobs added to the January file between December 26 and 30.** Four entries were missing because of how we read a date. Only two show a December filing date. [Download the six rows](changes.csv), including the worksite, date as printed and row number in California's report.

## Three leads to check

**Sun Valley, January 7.** Pacifica Hospital of the Valley lists 714 jobs at 9449 San Fernando Road. California classifies the notice as a permanent closure. Ask the hospital whether operations will continue under another employer and which staff may transfer. The filing alone cannot answer either question.

**Los Angeles, January 3.** Ellison Medical Institute lists 13 jobs in a second filing. The first lists 88 at the same address for the same day. Check whether the 13 are additional before adding the groups together.

**Chico, January 15.** Merakey lists 12, 10, 12 and 17 jobs at four addresses. California printed November 3, 2023 for all four notice dates, then processed the records on November 19, 2026. We had filtered them out by filing year. We now include the 51 jobs by effective date and leave the filing date unconfirmed. The CSV keeps the state's printed year.

## Reproduce the comparison

Filter the [December 26 file](https://huggingface.co/datasets/ailayoffs/upcoming-us-layoffs-2027-warn-notices/resolve/9943a532b305b3c07a391b5d8e9cd0fc2c6197f7/upcoming_us_layoffs_warn_notices_2026-12-26_to_2027-03-26.csv) and [December 30 file](january.csv) to January 2027 using `effective_date`. Join on `notice_id`. All 178 earlier IDs retain their employer, state, date and headcount. The other six appear in California's [Detailed WARN Report](https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx) through December 28, rows 598 to 601, 678 and 681. California updates that workbook in place, so the row numbers may change.

| Effective dates | December 30 file | Jobs listed | Amendments included |
| --- | ---: | ---: | ---: |
| January 2 to 15 | 104 notices in 21 states | 9,719 | 2 |
| January 1 to 15 | 112 notices in 22 states | 9,989 | 3 |
| January 1 to 31 | 184 notices in 29 states | 17,961 | 6 |

The totals sum the headcounts employers supplied. One January notice omits the count. Notices can overlap, include temporary closures or change after filing. The figures describe plans. They cannot establish how many people will lose jobs or whether AI played any role.

## Following an employer

[Recruiting calendar](https://bsky.app/profile/ailayoffs.org/post/3n5umwsyuxk2r) · [Matching a site to a 401(k) record keeper](https://substack.com/profile/587005382-ai-layoffs/note/c-425961960)

For an updated file each day, [AI Layoffs Data Pass](https://ailayoffs.org/data?utm_source=github&utm_medium=dataset&utm_campaign=ca-dates#pro-plans) includes CSV downloads and API access for $99 a month.

If you received a letter, check your own deadline and last day of benefits with HR. [Read the free email](https://bsky.app/profile/ailayoffs.org/post/3n5umwsif4g2t) or [share it on X](https://x.com/ailayoffs_org/status/2138173295518474621). The [five-email Playbook and PDF](https://ailayoffs.org/severance-playbook?utm_source=github&utm_medium=dataset&utm_campaign=ca-dates#buy) costs $19 once.

Source: AI Layoffs, US WARN notices, December 30, 2026. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the compiled data.
