# Feel Love Homes website (Phase I, preview)

Static HTML site for feellovehomes.com: kitchen and bath remodeling in the RDU Triangle. No build step. Netlify deploys `main` to the preview site feellovehomes-preview.netlify.app.

## Pages
- Main: `index`, `kitchen-remodeling`, `bathroom-remodeling`, `projects`, `reviews`, `about`, `faq`, `contact`
- Towns: `raleigh`, `durham`, `chapel-hill`, `cary`, `hillsborough`
- Guides: `blog`, `kitchen-remodel-cost-triangle`, `bathroom-remodel-planning-guide`
- Other: `privacy`, `thank-you` (form success), `404`
- `restoration.html` is built but **not linked** anywhere: Todd said (Dec 24) Phillip likely doesn't want restoration listed on this site. Old restoration addresses redirect home. Delete the page before launch unless that changes.

## Placeholders
Anything in `[SQUARE BRACKETS]` waits on Phillip: photos, price ranges, timelines, reviews, Google rating, project details, restoration details.
Find them all: `grep -o '\[[A-Z][A-Z0-9 /&,.:-]*\]' *.html | sort | uniq -c`

## Forms
Every page's form is a Netlify form named `estimate` (fields: name, phone, email, zip, project_type, details, page; honeypot `bot-field`), posting to `/thank-you.html`.
A small script at the bottom of each page blocks submission on the preview ("Preview only").

## Launch checklist
1. Remove the "Preview only" form script from every page.
2. Remove `<meta name="robots" content="noindex, nofollow">` from every page and the `X-Robots-Tag` header in `netlify.toml`.
3. Replace `robots.txt` with: `User-agent: *` / `Allow: /` / `Sitemap: https://feellovehomes.com/sitemap.xml`.
4. Remove the teal "Design preview" banner at the top of every page.
5. Netlify: add form email notifications for `estimate` to Phillip (and the PM if he wants), and turn on spam filtering.
6. Point feellovehomes.com at Netlify (needs Phillip's domain access) and check HTTPS.
7. Check `_redirects` on the live domain (old WordPress pages, ADU posts).
8. Install GA4 + Tag Manager and the Meta Pixel, count form submits and phone clicks as leads; then confirm the analytics paragraph in `privacy.html` and set its effective date.
9. Submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools.
10. Test on phone, tablet and desktop.

## More guide topics (for later)
Kitchen remodel mistakes to avoid; tub-to-shower conversions; quartz vs granite; how long a kitchen remodel takes; what to do after water damage; aging-in-place bathroom upgrades; do you need a permit to remodel in NC.

Note: `tools/build.py` and `tools/design-src` are older than the pages. Don't run `build.py`; it would bring back the Dec 6 version.
