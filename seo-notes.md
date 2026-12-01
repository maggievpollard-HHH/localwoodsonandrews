# Search Console review — November 11, 2026

Source: [Search Console performance export](https://docs.google.com/spreadsheets/d/1ZBy6S8ZqxINGP4Adl89sdpiFsF9CBQD_v9KisSDsaCo/edit).
Read ranges: `Pages!A1:F40`, `Queries!A1:E150`, `Filters!A1:F40`, `Devices!A1:F40`, and `Chart!A1:E110`.
The export filter is Web search, last 3 months; the chart covers August 10–November 9, 2026. It does not measure the effects of November 11 changes.

## Baseline and implementation status

| Page or query | Impressions | Clicks | Average position | Status in local source |
| --- | ---: | ---: | ---: | --- |
| Notary page | 6,884 | 0 | 9.86 | November 11 draft: clearer title/description, fee inquiry details, and appointment availability guidance; retains call/text/email actions. |
| Fractional CFO page | 1,250 | 0 | 34.06 | Already committed: title/description, service deliverables, related links, FAQs, and contact wording. |
| Bookkeeping/accounting page | 753 | 0 | 34.18 | Already committed: title/description, accounting process and cleanup details, related links, FAQs, and contact wording. |
| Construction accounting page | 459 | 1 | 22.75 | Already committed: project cash timing examples, related links, FAQs, and contact wording. |
| Cash-flow forecasting page | 345 | 0 | 22.57 | November 11 draft: clearer service title/description, contractor use case, getting-started details, and mobile navigation button. |
| Real-estate accounting page | 332 | 2 | 29.46 | Monitor; no new changes in this review. |
| Query: cash flow forecasting services charlotte nc | 192 | 0 | 6.41 | Supports prioritizing the existing forecasting page. This is a query-wide total, not a query filtered to that page. |

## Interpretation

- Notary visibility is concentrated in “affordable notary charlotte” (5,162 impressions, average position 8.66) and “top rated notary charlotte” (1,497 impressions, average position 10.44), both with zero clicks. Clarify the booking and fee inquiry process without inventing a price, affordability claim, or review rating.
- CFO and bookkeeping page averages are around position 34. Their zero-click totals do not establish a title or description problem by themselves. The committed changes clarify the services; ranking and click effects remain unmeasured.
- Query rows and page rows are separate aggregates. Use a page filter in Search Console before attributing an individual query to a page.
- Performance data does not establish an indexing problem or the cause of a low click-through rate. This export contains no Page Indexing or URL Inspection results.
- Google generates title links and snippets automatically. These edits provide accurate page content and metadata, not a guarantee of the displayed snippet, ranking, or clicks. References: [title guidance](https://developers.google.com/search/docs/appearance/title-link) and [snippet guidance](https://developers.google.com/search/docs/appearance/snippet).

## Follow-up

1. Publish the reviewed source through the configured GitHub Pages workflow and verify the resulting pages. Local changes are not proof of deployment.
2. Record the actual deployment date; compare complete, equal-length periods after publication and recrawling, using page filters and matching search/device/country filters.
3. Inspect query results separately for notary, forecasting, CFO, bookkeeping, and construction pages. Track impressions, clicks, CTR, average position, and actual inquiries; a click is not a lead.
4. Review real-estate accounting next if relevant rental-property and real-estate queries continue receiving impressions without inquiries. Confirm service scope before adding tax-service claims.
5. If indexing concerns arise, obtain the Page Indexing report or URL Inspection results before changing canonical or indexing directives.

The source spreadsheet was read only and has not been edited.

## December 1 accounting visibility baseline

The [December 1 export](https://docs.google.com/spreadsheets/d/10mkE80cn1ORhyEIOIpT7DKl3BLlnkJy0xL2LwXch8oU/edit) covers August 30 through November 29, 2026, for Google Web search.

| Page | Impressions | Clicks | Average position |
| --- | ---: | ---: | ---: |
| Construction accounting | 598 | 1 | 21.96 |
| Bookkeeping and accounting | 833 | 0 | 33.84 |
| Cash flow forecasting | 374 | 0 | 20.67 |
| Fractional CFO | 1,266 | 0 | 31.02 |

After publishing the accounting page updates, record the publish date. Once 28 complete days of data are available, compare them with the 28 complete days before publishing in Search Console. Use Web search and an exact page filter for each URL above. Record impressions, clicks, CTR, and average position for each page. Review the Queries tab under each page filter to see what drove the change.

In Search Console, filter Performance to the exact query `cash flow forecasting services charlotte nc` and open the Pages tab to identify the URL Google showed. The December 1 export reports 220 impressions and position 4.16 for that query across the property.

## Accounting outreach drafts

Joe reviewed and approved the job-costing checklist. Share it once the updated construction accounting page is live.

**Facebook post — construction accounting**

> A job can be halfway done and already have used most of its labor budget. Woodson Andrews put together a five-point job-costing checklist you can run with your project manager before the next billing cycle. It covers costs to date, what it will cost to finish, change orders, and the next draw.

[Facebook checklist link](https://charlotte.woodsonandrews.com/construction-accounting-charlotte.html?utm_source=facebook&utm_medium=social&utm_campaign=job_costing_checklist#job-costing-checklist)

**Referral partner note — construction accounting**

> If you work with Charlotte contractors who need a clearer picture of job costs or cash between draws, feel free to pass along this short job-costing checklist from Woodson Andrews. It’s designed for a weekly review between the owner and project manager.

[Partner checklist link](https://charlotte.woodsonandrews.com/construction-accounting-charlotte.html?utm_source=referral_partner&utm_medium=referral&utm_campaign=job_costing_checklist#job-costing-checklist)

**Facebook follow-up — QuickBooks cleanup**

> A bank balance can look right while the books still have missing transactions or months of unreconciled accounts. Here’s what QuickBooks cleanup with Woodson Andrews can cover and where to start if the books are behind.

[Facebook QuickBooks cleanup link](https://charlotte.woodsonandrews.com/quickbooks-cleanup-charlotte.html?utm_source=facebook&utm_medium=social&utm_campaign=quickbooks_cleanup)

Use Facebook’s outbound link clicks or a partner’s available click reporting to track shares. The contact form includes campaign tags for inquiries that follow a tagged visit in the same tab. The site has no visitor analytics integration, so total sessions by campaign are unavailable. Review tagged form submissions separately from Search Console clicks and record which inquiries were qualified.
