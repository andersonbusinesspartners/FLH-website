#!/usr/bin/env python3
"""Convert the Feel Love Homes design-canvas pages into a plain static site.

Usage: python3 tools/build.py <folder with *.dc.html> <output folder>
"""
import re, sys, pathlib

SRC, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ACCENT = "#ebb55e"

PAGES = {  # source file -> (output file, page title, meta description)
    "Main.dc.html": ("index.html", "Feel Love Homes | Kitchen & Bath Remodeling in the Triangle, NC",
                     "Family-owned kitchen and bathroom remodeling in Raleigh, Durham, Chapel Hill and Hillsborough, NC. Licensed general contractor with honest pricing."),
    "Kitchen.dc.html": ("kitchen-remodeling.html", "Kitchen Remodeling in Raleigh-Durham | Feel Love Homes",
                        "Kitchen remodeling in the Triangle: cabinets, counters, layout changes and full renovations from a licensed NC general contractor."),
    "Bathroom.dc.html": ("bathroom-remodeling.html", "Bathroom Remodeling in Raleigh-Durham | Feel Love Homes",
                         "Bathroom remodeling in the Triangle: showers, tile, vanities and full renovations from a licensed NC general contractor."),
    "Projects.dc.html": ("projects.html", "Projects | Feel Love Homes", "Kitchen and bathroom remodeling projects by Feel Love Homes in the Triangle, NC."),
    "About.dc.html": ("about.html", "About Phillip Love | Feel Love Homes", "Meet Phillip Love, licensed NC general contractor and owner of Feel Love Homes."),
    "Reviews.dc.html": ("reviews.html", "Reviews | Feel Love Homes", "What homeowners say about Feel Love Homes kitchen and bath remodels."),
    "FAQ.dc.html": ("faq.html", "Remodeling FAQ | Feel Love Homes", "Answers about cost, timelines, permits and our process for kitchen and bath remodels."),
    "Contact.dc.html": ("contact.html", "Contact | Feel Love Homes", "Contact Feel Love Homes about your kitchen or bathroom remodel in the Triangle, NC."),
    "Town-Durham.dc.html": ("durham.html", "Kitchen & Bath Remodeling in Durham, NC | Feel Love Homes",
                            "Kitchen and bathroom remodeling in Durham, NC from a local, family-owned licensed contractor."),
}

# Link text -> page (for href="#" placeholders and in-page anchors)
BY_TEXT = {
    "Kitchens": "kitchen-remodeling.html", "Kitchen remodeling": "kitchen-remodeling.html",
    "Baths": "bathroom-remodeling.html", "Bathroom remodeling": "bathroom-remodeling.html",
    "Projects": "projects.html", "See all projects": "projects.html", "See our work": "projects.html",
    "Reviews": "reviews.html", "About": "about.html", "FAQ": "faq.html", "Durham": "durham.html",
    "Our process": "index.html#process",
}
SOON = {"Raleigh", "Chapel Hill", "Cary", "Hillsborough", "Read all on Google", "Leave a review"}

BANNER = ('<div style="background:#0e130d;color:#fff;font:600 14px/1.4 \'Albert Sans\',system-ui,sans-serif;'
          'text-align:center;padding:10px 16px">Preview site in development. Photos, license number and some '
          'pages are placeholders. Forms are not live yet.</div>')

FORM_JS = """<script>
document.querySelectorAll('form').forEach(function(f){f.addEventListener('submit',function(e){
e.preventDefault();var b=f.querySelector('button');if(b){b.textContent='Preview only: form not connected yet';b.disabled=true;}});});
document.querySelectorAll('a[data-soon]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();});});
</script>"""


def fix_link(m):
    attrs, text = m.group(1), m.group(2)
    href = re.search(r'href="([^"]*)"', attrs).group(1)
    t = re.sub(r"<[^>]+>", "", text).strip()
    new = href
    if href == "#estimate":
        new = "contact.html"
    elif href in ("#", "#top") and "flex-direction: column" in attrs and t.startswith("Feel Love Homes"):
        new = "index.html"
    elif href.startswith("#") and t in BY_TEXT:
        new = BY_TEXT[t]
    elif href.startswith("#") and t in SOON:
        attrs = attrs + ' data-soon title="Coming soon"'
    attrs = attrs.replace(f'href="{href}"', f'href="{new}"')
    return f"<a{attrs}>{text}</a>"


def convert(src_name, out_name, title, desc):
    html = (SRC / src_name).read_text()
    helmet = re.search(r"<helmet>(.*?)</helmet>", html, re.S).group(1)
    body = re.search(r"</helmet>(.*?)</x-dc>", html, re.S).group(1)
    body = body.replace("{{accent}}", ACCENT)
    body = re.sub(r"<a(\s[^>]*)>(.*?)</a>", fix_link, body, flags=re.S)
    # Name the contact forms for Netlify Forms once hosted there.
    body = body.replace("<form ", '<form name="estimate" method="POST" data-netlify="true" ', 1)
    # Give form fields names so submissions carry data.
    body = re.sub(r'(<(?:input|select|textarea) id="([\w-]+)")', lambda m: f'{m.group(1)} name="{m.group(2)}"', body)
    assert "{{" not in body, src_name
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23ebb55e'/%3E%3Ctext x='16' y='22' font-size='16' font-family='sans-serif' font-weight='700' text-anchor='middle' fill='%230e130d'%3EFL%3C/text%3E%3C/svg%3E">
{helmet.strip()}
</head>
<body>
{BANNER}
{body.strip()}
{FORM_JS}
</body>
</html>
"""
    (OUT / out_name).write_text(page)


OUT.mkdir(parents=True, exist_ok=True)
for s, (o, t, d) in PAGES.items():
    convert(s, o, t, d)
print("built", len(PAGES), "pages into", OUT)
