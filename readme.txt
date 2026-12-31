WOODSON ANDREWS WEBSITE

SETUP
- Static HTML, CSS, and JavaScript website maintained in GitHub and published with GitHub Pages.
- Contact form submissions are handled by Formspree.
- No build step or package installation is required.

FILES
- index.html: homepage and contact form
- *-charlotte.html: individual service pages
- about-joe-pollard-cpa.html: About Joe page
- styles.css: shared design and mobile layout
- script.js: mobile menu, current year, and contact-section scrolling
- CNAME: custom domain, charlotte.woodsonandrews.com
- sitemap.xml and robots.txt: search discovery files
- thank-you.html and thanks.html: confirmation pages; the homepage redirects to thank-you.html after a successful JavaScript submission

PUBLISHING UPDATES
1. Review changes locally, then commit and push them to the GitHub repository:
   https://github.com/maggievpollard-HHH/localwoodsonandrews
2. Use the repository's GitHub Pages deployment configuration to publish. Check the repository's Pages settings for its configured publishing source.
3. Confirm the deployment succeeds, then check https://charlotte.woodsonandrews.com.
4. Keep CNAME consistent with the custom domain configured in GitHub Pages and its DNS records.
5. Check affected pages, navigation, and the mobile layout after publishing.

CONTACT FORM
- The form in index.html posts to https://formspree.io/f/xnpapjwp using method POST.
- Manage submission delivery and notification settings in the Formspree account associated with that form.
- After form changes, send a test submission from the published site and confirm it arrives in Formspree and at the intended notification address.
- Verify the success experience separately; having a local confirmation page does not automatically connect it to Formspree.

CONTENT AND LAUNCH CHECKS
- Confirm Joe's listed contact details remain correct: joe.pollard@woodsonandrews.com and 563-340-1856.
- Keep CPA credentials, notary status, fees, availability, and service descriptions accurate and approved by Joe.
- Review tax-related service wording and professional boundaries with Joe.
- Publish a precise business address or embedded map only if desired.
- Add a privacy policy before running paid advertising.

INDUSTRY PAGES
- Edit tools/industries.txt for industry copy and tools/render.py for shared page markup.
- Keep each illustration.svg in its industry folder with a descriptive <title>.
- Run python3 tools/render.py to refresh the pages, navigation, footer links and sitemap. Review and commit the generated files together with the source changes.
- Preview from the repository root with python3 -m http.server 8000 and open http://localhost:8000/industries/ so root-relative links work.

FINANCIAL REVIEW AND RESOURCES
- Run python3 -B tools/render.py from the repository root after changing the homepage form, industry content, tools/resources.py, tools/worksheets.py or tools/articles.py. The generated HTML and PDFs are served directly.
- Preview /financial-health-review/ and /resources/ on the local server. Appointment requests use the existing Formspree endpoint. Joe confirms the time. The preview form is live unless explicitly mocked.
- Run node --test tools/calculations.test.cjs to check calculator examples and edge cases. Forms and calculators share script.js and resource calculations live in resources/tools.js.
- To refresh a worksheet, load its local resource page in Chromium with Playwright, then call worksheetPDF(page, id) from tools/print.mjs in the repository root. IDs are salon, contractor, trades, seasonal and practice. Each PDF links back to the public URL after launch.
- Events are queued in window.dataLayer. No analytics provider is installed. Map industry_visit, resource_download, calculator_complete, checklist_complete, consultation_click, contact_success, email_click and phone_click to the chosen provider once. A download event records the click. Calculator results update live and completion records an explicit Calculate action.
- Tag inbound links with all three UTM fields. Example query for /resources/ is ?utm_source=linkedin&utm_medium=social&utm_campaign=industry_resources
- Other source/medium pairs include google_business/organic, facebook/social, reddit/social and outreach/email. Use financial_review for the review campaign. Never include personal information in campaign labels. Valid campaign values persist for the tab and accompany the inquiry. Analytics receives only predefined labels in script.js.

90-DAY RESOURCE PILOT
- Day 1 is the public launch of the updated tools. At days 30, 60 and 90, export Formspree submissions to a private location outside the website repository. Exclude spam and tests. Use the same export timezone each time.
- Run python3 tools/resource_report.py /private/path/submissions.csv YYYY-MM-DD using the actual launch date. The report includes days 1–90 and counts requests, not unique leads or booked appointments. Use --date-column for a custom ISO timestamp header.
- Compare requests by resource, status and channel. Viewed means a tool visit or tagged review link, edited means an input changed, completed means a valid edited calculation was submitted or all checks were marked. These are same-tab signals, not proof that a tool caused the request. Figures and checklist answers are not attached. Track qualified conversations separately.
- Without an analytics provider the data layer does not provide traffic totals. Resource visits, calculator completions, checklist completions and consultation clicks are browser events only. Use the Formspree report to identify inquiries, not visit-to-inquiry rates.

BUSINESS OWNER QUESTIONS
- Edit tools/questions.txt and run python3 -B tools/render.py. Each group begins with slug|label|service page stem|link text and contains one question|answer per line. Keep the five industry slugs aligned with the directory links.
- For an optional topic review, export the Search Console performance Queries.csv in English to a private location. Run python3 tools/query_review.py /private/path/Queries.csv. The local report sorts question-style queries by impressions. Wording matches are suggestions based on common words. Check intent manually before changing the guide. Never commit search data.
