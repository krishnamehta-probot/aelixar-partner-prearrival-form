# Aelixar partner pre-arrival form: redesign prototype

A redesign of the partner portal's pre-arrival application (`partner.aelixar.com/{code}`).

## Links
- **v3, "glass card on colour" (latest, 15 Dec 2026):** https://aelixar-partner-prearrival-form.vercel.app/v3/
- **Latest version on Vercel:** https://aelixar-partner-prearrival-form.vercel.app/
- **v2, Apple-style (earlier):** https://aelixar-partner-prearrival-form.vercel.app/v2/
- **Demo of the other journeys:** add `?journeys=all` to any link.

It is a prototype: it runs in the browser and sends nothing.

Every field name, form action and hidden input matches the live page, so the markup can move into the Laravel Blade view. Developer notes, the data contract and the open client questions are in [HANDOFF.md](HANDOFF.md). Before/after images are in [preview/](preview/).

## Folders
- `index.html`, `assets/`: the latest version, served at the root link.
- `v2/`, `v3/`: frozen copies. Each version's link keeps showing that design after later changes.

## Deploying
The site is deployed from this folder with the Vercel command line, to the UMM account (krishna.mehta@umm.digital, team `krishna-probot`).

- `.vercelignore` keeps the notes, the previews and any `.env` files off the site.
- Next version: copy the page into `v4/`, then run `vercel deploy --prod`.
