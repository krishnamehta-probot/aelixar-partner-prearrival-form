# Aelixar partner pre-arrival form: redesign prototype

A redesign of the partner portal's pre-arrival application (`partner.aelixar.com/{code}`).

## Links
- **v4, client feedback round 1 (latest, 17 Dec 2026):** https://aelixar-partner-prearrival-form.vercel.app/v4/ (blues only, compact step pill on phones, centred footer)
- **v3, "glass card on colour" (15 Dec 2026):** https://aelixar-partner-prearrival-form.vercel.app/v3/
- **Latest version on Vercel:** https://aelixar-partner-prearrival-form.vercel.app/
- **v2, Apple-style (earlier):** https://aelixar-partner-prearrival-form.vercel.app/v2/
- **Demo of the other journeys:** add `?journeys=all` to any link.

It is a prototype: it runs in the browser and sends nothing.

Every field name, form action and hidden input matches the live page, so the markup can move into the Laravel Blade view. Developer notes, the data contract and the open client questions are in [HANDOFF.md](HANDOFF.md). Before/after images are in [preview/](preview/).

## Folders
- `index.html`, `assets/`: the latest version, served at the root link.
- `v2/`, `v3/`, `v4/`: one copy per version. Each version's link keeps showing that design after later changes (v2 got one client fix on 17 Dec 2026: the "via Aether Connect Digital" line now shows on phones).

## Deploying
The site is deployed from this folder with the Vercel command line, to the UMM account (krishna.mehta@umm.digital, team `krishna-probot`).

- `.vercelignore` keeps the notes, the previews and any `.env` files off the site.
- Next version: copy the page into `v5/`, then run `vercel deploy --prod`.
