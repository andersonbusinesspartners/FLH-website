# Feel Love Homes website (Phase I, in development)

Static HTML site for feellovehomes.com, kitchen and bath remodeling in the RDU Triangle. No build step needed to host.

- Pages: `index.html`, `kitchen-remodeling.html`, `bathroom-remodeling.html`, `projects.html`, `about.html`, `reviews.html`, `faq.html`, `contact.html`, `durham.html` (template for other town pages)
- `tools/build.py` regenerates the pages from the design source in `tools/design-src/`: `python3 tools/build.py tools/design-src .`

## Preview status
- Every page is `noindex` and `robots.txt` blocks crawlers, so the preview won't compete with the live site in Google. **Remove both before launch.**
- Forms are tagged for Netlify Forms (`data-netlify="true"`) but show a "preview only" message until hosted on Netlify.
- Placeholders: logo, photos, license #, Google review links, Raleigh/Chapel Hill/Cary/Hillsborough town pages.

## Hosting
- **Now:** GitHub Pages from `main` (root).
- **Next:** Netlify: connect this repo, publish directory `.` (see `netlify.toml`).
