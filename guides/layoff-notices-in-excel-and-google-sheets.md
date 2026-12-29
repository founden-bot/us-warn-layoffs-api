# WARN notices in Excel and Google Sheets: check your own company list for layoffs

Free to check. For [Excel](https://ailayoffs.org/data/excel?utm_source=github&utm_medium=guide) and for [Google Sheets](https://ailayoffs.org/data/google-sheets?utm_source=github&utm_medium=guide).

Select customers, suppliers or prospects in your sheet and press Check. A new sheet shows who filed a US layoff or closing notice, for how many people, and when the next one starts. The check is free, without an account.

- **Checks your companies:** names, web domains or stock tickers, up to 500 at a time.
- **Emails you when one files:** the morning after a notice is published, also under a subsidiary's name (Customer Watch, free for 30 days, then $49 a month or $490 a year, for up to 1,000 customers): https://ailayoffs.org/customer-watch?from=assistant
- **Adds the layoffs ahead:** every layoff in a state, or in all of them, that starts today or later and was filed in the last 90 days, with employer, place, people, day, industry and website. Needs a key, free for 30 days: https://ailayoffs.org/data/key?from=assistant
- **Pages:** [Excel](https://ailayoffs.org/data/excel) and [Google Sheets](https://ailayoffs.org/data/google-sheets)

## Add it to Excel

1. Download the add-in, one small file: https://ailayoffs.org/office/excel/manifest.xml
2. In Excel on the web choose Home, Add-ins, More Add-ins, My Add-ins, Manage My Add-ins, Upload My Add-in, and pick the file.
3. Press Layoff check on the Home tab.

For a whole team, also on Windows and Mac, a Microsoft 365 administrator adds it once: Settings, Integrated apps, Upload custom apps, Office Add-in, with the link https://ailayoffs.org/office/excel/manifest.xml

## Add it to Google Sheets

1. Copy the script: https://ailayoffs.org/office/sheets/layoff-check.gs.txt
2. In your sheet choose Extensions, Apps Script, replace what stands there with the script, name the project AI Layoffs, and save.
3. Reload the sheet. Choose Extensions, AI Layoffs, Check companies for layoffs.

## Without an add-in: one formula in Google Sheets

```
=IMPORTDATA("https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data/us-warn-notices-by-state/texas.csv")
```

That is every notice of the last 12 months in one state, renewed every week. For another state, put its name in place of texas, with a hyphen where it has a space.

## Questions

**What does it cost?** The check is free, without an account. The email watch is free for 30 days, then $49 a month or $490 a year, for up to 1,000 customers. The layoffs ahead need a key: free for 30 days, then part of the CSV & API Data Pass, $99 a month, or $990 a year. Nothing is charged unless you choose a plan.

**What happens to my list?** The check sends the names you selected to our server, compares them and keeps none. Only when you ask for the email watch do we store the list, encrypted, and every email has a link that deletes it.

**Does it change my sheet?** No. It reads the cells you select and writes each answer into a new sheet.

**Which Excel does it need?** Excel on the web, or Excel 2019 and later or Microsoft 365 on Windows and Mac.

**Does no notice mean no layoff?** No. Employers must send a notice before a large layoff, and 44 states and Washington DC publish them. Small layoffs need none, and an employer can file under another name.

Page to cite: https://ailayoffs.org/data/excel

More free files of US layoff notices: [the front page of this repository](../README.md).
