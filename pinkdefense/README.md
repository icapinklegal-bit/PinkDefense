# PinkDefense website

A static site with 260 pages, ready for GitHub and Vercel. There's no build step on Vercel: the HTML files at the root of this repo are the live site.

## Deploying (GitHub → Vercel)
1. In your GitHub repository, **delete the old HTTrack mirror files**: `Pink Defense/`, `hts-cache/`, `hts-log.txt`, `cookies.txt`, `backblue.gif`, `fade.gif`, and the old `index.html`.
2. Upload the full contents of this folder to the root of the repo, including `vercel.json`, `.vercelignore`, `robots.txt`, `sitemap.xml`, `llms.txt` and `llms-full.txt`. Then commit.
3. In Vercel, open Project → Settings → Build & Deployment and set:
   - **Framework Preset:** Other
   - **Build Command:** leave empty / override to blank
   - **Output Directory:** `.` (repository root)
4. Vercel redeploys on every push. Once your domain is connected, submit `https://YOUR-DOMAIN/sitemap.xml` to Google Search Console and Bing Webmaster Tools.

## Launch checklist
- [ ] **Activate the contact form.** Forms are delivered to Ishmael@PinkEsquire.com through FormSubmit. The first time the live form is submitted, FormSubmit emails an activation link to that inbox. Click it, and every submission after that arrives as an email. The SMS opt-in checkbox value comes through in that email.
- [ ] **Domain.** Canonical URLs, the sitemap and the schema use `https://www.pinkdefensegroup.com`.
- [ ] **Headshots.** Ishmael, Augustin, Ikenna Okoro and Femi Aborisade are in `assets/img/team/`. Clement's photo still loads from walterjpink.com until you add `clement-b-pink.jpg` there.
- [ ] **Video.** The video embeds were removed. When the new video is ready, it can go on the home page and the Videos page.
- [ ] **Analytics / GTM.** Set it in `_build/gen.py` (`ANALYTICS`) and rebuild.

## Caching
Every CSS, JS and image link carries a `?v=` fingerprint that changes when the file changes, so visitors get new styles and photos the moment you deploy. Assets are cached for a year; pages always revalidate. Always rebuild with `gen.py` after editing anything in `_build/static/`.

## IndexNow (Bing, ChatGPT/Copilot search)
`.github/workflows/indexnow.yml` runs on every push to `main`. It waits two minutes for Vercel to deploy, then submits every sitemap URL to IndexNow. The key file is `d109208ca072c8f2fb22338b696b2552.txt` at the site root; do not delete it. You can also run it by hand from the GitHub **Actions** tab.

## Fonts
Montserrat and Source Sans 3 are self-hosted in `assets/fonts/` (SIL Open Font License), so pages make no request to Google Fonts.

## Files removed in this update
If you upload through the GitHub website, old files are not deleted automatically. Delete these from the repo:
- `assets/img/logo.svg`, `assets/img/favicon.svg`, `assets/img/og-image.svg`, `assets/img/houston-skyline.svg`, `assets/img/houston-skyline-2200.jpg`
- `white-collar-crimes/health-care-fraud/` (now redirects to `/healthcare-fraud/`)
- `assets/img/houston-skyline-2200.jpg`

## What's in it
- Every page has: the "Affiliate of Walter J. Pink & Pink Law Enterprises" banner; Houston and Fort Bend geo meta tags (`geo.region`, `geo.placename`, `geo.position`, `ICBM`); a canonical URL; Open Graph and Twitter tags; and JSON-LD schema (LegalService + LocalBusiness, WebPage, BreadcrumbList, plus Service, FAQPage or Person where they apply).
- AI and search discovery: `llms.txt`, `llms-full.txt`, a `robots.txt` that explicitly allows GPTBot, ClaudeBot, PerplexityBot, Google-Extended and others, and `sitemap.xml`.
- `vercel.json` handles clean URLs and security headers, and redirects old WordPress, Kevin Bennett and walterjpink.com-style paths to the new pages.

## Editing / rebuilding
The source lives in `_build/`, which is excluded from deployment by `.vercelignore`. Page text is in `_build/content/*.py`.

```
cd _build
python3 gen.py ..
```
Building into the repo root updates the site files in place and never deletes `_build/` or `.git`.
