# Ndemaleckah Foundation USA website

Static multi-page site (HTML/CSS/JS, no framework). The community-journal concept uses forest green and gold, bold Manrope headings, original Foundation photography, collage compositions and horizontal story layouts.

- Pages: index, our-work, temwep, impact, donate, partners, about (`.html`)
- Edit page content in `pages/*.html`, then run `npm run build` to rebuild the top-level pages and produce the production site in `dist/`. Shared header and footer markup lives in `build.py`.
- Styles: `css/site.css`. Script: `js/site.js`. Photos: `img/` (colour-corrected copies of the uploads).

## Run locally

```bash
npm install
npm run dev
```

The development server accepts Vite CLI arguments, for example `npm run dev -- --port 7100`.

## Before going live

1. **Giving.** Inquiries go by email until payment arrangements are confirmed.
2. **Tax status.** This draft assumes IRS recognition. Before publishing, confirm the US entity’s name and effective date against its IRS determination letter and verify that donations go to that entity.
3. **Centre budget.** The centre campaign has no dollar figures by choice; add them when a budget is approved.
4. **Domain.** Candidates (nothing registered): ndemaleckahfoundation-us.org, ndemaleckahusa.org, ndemaleckahfoundationusa.org.
5. **Photos.** Source photos are 600 px wide; higher-resolution originals will look sharper in the large hero images.
