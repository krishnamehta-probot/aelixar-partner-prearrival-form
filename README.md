# Aelixar partner pre-arrival form: redesign prototype

A redesign of the partner portal's pre-arrival application (`partner.aelixar.com/{code}`).

- **This version (v2, Apple-style restyle, 15 Dec 2026):** https://krishnamehta-probot.github.io/aelixar-partner-prearrival-form/v2/
- **Latest:** https://krishnamehta-probot.github.io/aelixar-partner-prearrival-form/
- **Demo of the other journeys:** add `?journeys=all` to either link.

It is a prototype: it runs in the browser and sends nothing.

Every field name, form action and hidden input matches the live page, so the markup can move into the Laravel Blade view. Developer notes, the data contract and the open client questions are in [HANDOFF.md](HANDOFF.md). Before/after images are in [preview/](preview/).

## Folders
- `index.html`, `assets/`: the latest version, served at the root link.
- `v2/`: a frozen copy of this version. Its link keeps showing this design after later changes.
