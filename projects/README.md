# Projects

The Muse World project index. Community projects built with Meta Muse —
each one documents not just what it does, but how it was built with Muse.

New projects land under `projects/<your-project>/` and follow the same
skeleton: a `README.md` (what it does, a demo or sample output, run it in
3 steps, who built it), a `HOW-IT-WAS-BUILT.md` (the Muse prompts and
workflow behind it), its source under `src/` or as flat files, and a
`.env.example` if it needs configuration. See
[CONTRIBUTING.md](../CONTRIBUTING.md) for the full rules.

| Project | Author | Description | Status |
| --- | --- | --- | --- |
| [Discord connector](../connectors/discord/) | Bob Huff ([@thebobhuff](https://github.com/thebobhuff)) with Muse | The bot client that runs the Muse World Discord server — a small, dependency-free Python client for the Discord REST API. | maintained |
| [Zepp watch app](zepp-watch-app/) | Bob Huff ([@thebobhuff](https://github.com/thebobhuff)) with Muse | Muse on your wrist — a Zepp OS mini app for Amazfit watches (Briefing, Note to Muse, Status) that talks over Bluetooth and a phone-side service to a small bridge you control. Proof of concept. | maintained |

**Status key:** `maintained` — actively kept up by its author or the repo
maintainers. `community` — shared as-is for the community to fork, re-run,
and build on.

The Discord connector is this repo's first project and its infrastructure,
so it lives under [`connectors/`](../connectors/discord/) rather than
`projects/` — it's what runs the community's server. Everything else lands
here.
