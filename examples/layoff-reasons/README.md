# Did Meta give Washington a reason for cutting 1,395 jobs?

**No.** [The May 22 letter](https://fortress.wa.gov/esd/file/WARN/Public/DownloadFile.aspx?file=47687e45-9329-47e0-94a5-113042a87eba.pdf&download=1) says Meta notified employees on May 20 and expected about 1,395 separations on July 22, 2026. Page 5 lists AI Risk Group as a team. Nothing in that roster tells us why anyone was selected.

[Reuters reported on April 30](https://www.investing.com/news/stock-market-news/meta-ceo-attributes-layoffs-plan-to-capex-wont-rule-out-further-job-cuts-4651387) that Mark Zuckerberg linked broader cuts to the cost of investing in AI. That's different from saying software could do those employees' jobs. It's also a different source from the Washington filing.

[The other Washington letter](https://fortress.wa.gov/esd/file/WARN/Public/DownloadFile.aspx?file=ceea518f-351a-431d-84f4-47c1fbc31704.pdf&download=1) covers 168 people. One departure was scheduled for May 8, six for May 22 and 161 for May 29. All three groups had heard in March. An employer-name match alone would attach the April remarks to people who had already received notice.

## Check the evidence

[Download seven rows as CSV](https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/examples/layoff-reasons/letters.csv) or [view them here](letters.csv). Each row links to the original letter. This December 30, 2026 selection covers Meta, Epic Games, Snap, Atlassian, Visa and Oracle. We picked these cases to illustrate how sources can differ. The selection cannot estimate the share of US layoffs caused by AI.

* `letter_id` identifies the document. Use `notice_id` to join other AI Layoffs files where available. Dates on state lists can differ from letter dates. `layoff_date` is the first planned separation.
* `reason` summarizes what the employer told the state. An explanation can be as broad as a reduction in force. `finding` distinguishes a recorded explanation (`other_reason`), an explicit AI or automation cause (`ai_or_automation`) and silence (`no_reason`). A blank reason leaves the cause unknown.
* `reading_note` points out details to check. `company_context` and `context_url` give separate evidence about broader cuts where available. For example, [Epic's public announcement](https://www.epicgames.com/site/news/todays-layoffs) ruled out AI. Its [Washington letter](https://fortress.wa.gov/esd/file/WARN/Public/DownloadFile.aspx?file=bc6723b1-28cd-4b1d-a79c-a7968add4b0c.pdf&download=1) gave no reason.

To count documents once, even after joining them to multiple job titles, run this beside the downloaded file with Python 3.

```python
import csv
from collections import Counter

with open("letters.csv", encoding="utf-8-sig", newline="") as source:
    documents = {r["letter_id"]: r for r in csv.DictReader(source)}

print(Counter(r["finding"] for r in documents.values()))
for r in documents.values():
    if r["finding"] == "no_reason" and r["company_context"]:
        print(r["employer"], r["layoff_date"], r["letter_url"], r["context_url"])
```

The sample has five letters with no reason recorded and two with general explanations. None cites AI or automation as the reason.

## Work with the wider set

[Explore the US layoff data](https://ailayoffs.org/data?utm_source=github&utm_medium=dataset&utm_campaign=warn-reasons) or [get the $99 monthly Data Pass](https://ailayoffs.org/pricing?utm_source=github&utm_medium=dataset&utm_campaign=warn-reasons#pro-plans) for full historical CSV and API access for internal business use. The seven examples are free.

Compiled by AI Layoffs from Washington Employment Security Department employer letters, and the separate sources linked in each row.
