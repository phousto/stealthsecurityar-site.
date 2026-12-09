# stealthsecurityar.com

Static site for Stealth Security, LLC.

- Edit page text in `src/content.py`, styles in `src/assets/site.css`.
- Build: `python3 src/build.py` (outputs `public/`).
- Hosting: GitHub Pages (branch `gh-pages`; DNS for stealthsecurityar.com is at GoDaddy and points to GitHub). Every push to `main` builds the site and publishes `public/` to `gh-pages`. Optional: it can also publish over FTPS to GoDaddy hosting (`.github/workflows/deploy.yml`). Needs the repo secrets GODADDY_FTP_SERVER, GODADDY_FTP_USERNAME, GODADDY_FTP_PASSWORD (and optional GODADDY_FTP_DIR, default `/public_html/`). Run it by hand from the Actions tab with "Run workflow".
- Quote form: posts leads to StealthOP at `https://app.stealthsecurityar.com/api/leads` (source `stealthsecurityar`, plus any `utm_*` from the page URL). Override with `FORM_ENDPOINT` at build time; set `FORM_ENDPOINT=""` to fall back to opening the visitor's email app addressed to support@. If the post fails, visitors are told to call or email.
- URLs match the previous Airo site so search rankings carry over.
