# Inmate Locator (GitHub Pages)

Static site: `index.html` plus compressed NC/NV data in `data/`.
Searches run in the browser. A GitHub Action refreshes the data daily
from the official North Carolina and Nevada bulk files.

## Publish
1. Create a new GitHub repo (for example `inmate-locator`).
2. Upload everything in this folder, including `.github/workflows/refresh-data.yml`.
3. Repo Settings, Pages, deploy from branch `main`, folder `/ (root)`.
4. Your site appears at `https://<username>.github.io/inmate-locator/`.

## Privacy note
GitHub Pages sites are public to anyone with the link, even from a private
repo on most plans. This site stores no caseload and no search history;
the NC/NV data it ships is the states' own public bulk data, current
custody and supervision only. Do not add private caseload lists to this repo.

## Manual refresh
```
python3 build_data.py
```

## Agencies
- Instant in-browser: North Carolina, Nevada.
- Official-site links (Washington prefilled): WA, GA, VA, SC, CO, LA/VINE, ICE, BOP.
  Live connectors for these need a backend, which GitHub Pages cannot run.
