# Aelixar partner pre-arrival form: redesign prototype

A redesign of the partner portal's pre-arrival application (`partner.aelixar.com/{code}`).

## Links
**v5, the client's V5 content in two designs (latest, 17 Dec 2026):**
- **Option 1, blue:** https://aelixar-partner-prearrival-form.vercel.app/v5/blue/
- **Option 2, Apple style:** https://aelixar-partner-prearrival-form.vercel.app/v5/apple/
- The root link shows option 1. A switch in the strip at the top of each page jumps between the two.

**Earlier versions (the live partner form's content):**
- **v4, client feedback round 1 (17 Dec 2026):** https://aelixar-partner-prearrival-form.vercel.app/v4/ (blues only, compact step pill on phones, centred footer)
- **v3, "glass card on colour" (15 Dec 2026):** https://aelixar-partner-prearrival-form.vercel.app/v3/
- **v2, Apple-style (earlier):** https://aelixar-partner-prearrival-form.vercel.app/v2/
- **Demo of the other journeys (v2–v4):** add `?journeys=all` to the link.

It is a prototype: it runs in the browser and sends nothing.

v2–v4 keep every field name, form action and hidden input of the live page. v5 follows the client's V5 content instead: a 3-step request with no ID numbers or uploads, so some fields are new (listed in HANDOFF.md, section 0). Developer notes, the data contracts and the open client questions are in [HANDOFF.md](HANDOFF.md). Before/after images are in [preview/](preview/).

## Folders
- `index.html`, `assets/`: the latest version, served at the root link.
- `v5/blue/`, `v5/apple/`: the two v5 options. `v5/` opens option 1.
- `v2/`, `v3/`, `v4/`: one copy per version. Each version's link keeps showing that design after later changes (v2 got one client fix on 17 Dec 2026: the "via Aether Connect Digital" line now shows on phones).

## Deploying
The site is deployed from this folder with the Vercel command line, to the UMM account (krishna.mehta@umm.digital, team `krishna-probot`).

- `.vercelignore` keeps the notes, the previews and any `.env` files off the site.
- Next version: add a `v6/` folder, then run `vercel deploy --prod`.
