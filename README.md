# Ndemaleckah Foundation

International website based in Bolgatanga, Ghana. Edit the page bodies in pages/ and shared navigation, metadata and footer in build.py. Run python3 build.py and review both the generated root pages and dist/. Use npm run dev for a local preview. GitHub Pages serves the root of main. A push there can publish changes immediately.

## Page inventory

Home introduces the organisation. About covers governance and mission. Our work covers the six themes and delivery. Projects distinguishes active training, outreach, tourism development and the proposed facility. TeMWEP and Centre provide details. Impact provides evidence and a plain-text profile. Partners, Contact and Donate route enquiries to the Foundation.

## December 2026 revision

Removed USA branding and unverified tax claims. Separated equipment receipt from use and outcomes. Omitted disputed capacity and recipient figures. Replaced the outreach poster with text. Used the profile contact details provisionally. Stylesheet URLs now track CSS content. Second pass: photos shown uncropped with captions below, header giving button styled, gold label text darkened for contrast, focus areas labelled by status, outreach poster replaced by page text, TeMWEP page given an at-a-glance summary and dated updates. HTML comments marked TODO list facts the Foundation must confirm.

## Before publication

- Confirm the mailbox and WhatsApp with the Foundation, test delivery, and assign a private safeguarding contact. Approve complaints and privacy policies. Do not publish sensitive reports in this repository.
- Confirm the US entity name, relationship and IRS records before adding recognition or deduction language. No online payments are configured.
- Confirm centre capacity (60 or 68), approved site plans, partner roles, training locations, pilot dates, target timeframe, equipment use and recipient records (103 reported). Verify permission for every photograph in IMAGES.md.
- Confirm leadership roles including both secretaries. Obtain approved biographies, dated reports and financial statements with review status.
- Assign programme staff to verify figures and stories, leadership to approve reports and a site editor to rebuild and check links, image crops and menus on phones and desktops. Confirm Foundation control of hosting, domain and account recovery.

## Build and review

Use Python 3.9+ and Node.js 22.12+ with npm. Run npm ci for Vite development. Run npm test for a production build and offline checks. Shared blocks live in components/ and are inserted using HTML include comments in pages/. Edit source files, rebuild, then stage the sources, root pages and dist/ together. The profile download is a plain-text transcription of the supplied Foundation profile.

The Check website workflow also tests Chromium layouts at six widths, image decoding and keyboard navigation. To repeat locally in a Python virtual environment, install playwright==1.56.0, run python -m playwright install chromium, then python tests/responsive.py. Review crops and captions visually before publishing. The workflow does not gate the separate GitHub Pages deployment. Review changes on a branch before merging to main.
