# Publish
Create a public GitHub repository, upload all files including the hidden .github folder (GitHub Desktop or git is easiest), then Settings > Pages > GitHub Actions. Enable Actions and read/write workflow permissions in Settings > Actions > General. Run Weekly edition manually in Actions. Scheduled run is Monday 13:00 UTC (8 AM EST / 9 AM EDT); GitHub may delay it. The bot commits updated JSON and deploys directly to Pages.

News is collected from publisher RSS feeds, not AI-written summaries. Feed availability is not verified in this environment. US manufacturer reference prices and stock figures are dated snapshots and require separate licensed data integrations or manual updates. No generated images or unverified remote photos are included. The existing ChatGPT newsletter is separate. Local preview: python -m http.server 8000, then open localhost:8000.

## Photography
Small contextual thumbnails use a curated Commons photo catalog in photos.py. The weekly workflow downloads and caches matching photos locally when possible; unmatched stories remain text-only. Credits and license links appear beside images. Extend CATALOG with reviewed, relevant, openly licensed photographs. The initial preview uses remote originals because network downloads were unavailable during preparation; failed images disappear without leaving a blank space. The two initial stories are dated snapshots, not newly verified reports.

US edition: USD, Eastern Time, US retailers and US-listed technology stocks. Manufacturer reference prices are not street prices.
