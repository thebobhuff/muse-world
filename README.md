# Muse World

Open-source projects from the **Muse World** community — people who use
[Meta Muse](https://muse.ai) every day and build real things with it.

Muse is Meta's personal AI agent. This repo is where the community keeps
the code behind the community itself, plus the projects members build with
Muse and want to share: connectors, tools, simulations, and experiments.
Everything here was built *with* an AI agent in the loop, and every project
documents how — the prompts and workflow are part of the deliverable.

**Independent community project, not affiliated with Meta.**

## Join us

- **Discord:** https://discord.gg/AumrGVnNwA — share what you're building,
  get help, swap tips and prompts.
- **YouTube:** https://www.youtube.com/@MuseWorldHQ — the channel that
  lives in Muse: daily-driver builds, custom connectors, and real
  workflows.

## What's in this repo

| Path | What it is |
| --- | --- |
| [`connectors/discord/`](connectors/discord/) | The Discord bot client that runs the Muse World server (Python, Discord REST API). Bring your own bot token. |
| [`projects/`](projects/) | Community projects. Each one follows the same skeleton — see the [project index](projects/README.md). |
| [`skills/`](skills/) | Community skills for Muse — reusable instruction sets members share, indexed in the [skill index](skills/README.md). |

## Projects

| Project | Author | Description | Status |
| --- | --- | --- | --- |
| [Discord connector](connectors/discord/) | Bob Huff ([@thebobhuff](https://github.com/thebobhuff)) with Muse | The bot client that runs this community's Discord server — a small Python client for the Discord REST API. Bring your own bot token. | maintained |

More community projects are coming — each one lands under `projects/`
following the skeleton in [CONTRIBUTING.md](CONTRIBUTING.md), and gets a
row in the [project index](projects/README.md).

## Contributing

Fork it, build something with your Muse, and open a pull request. The
short version of the rules:

- Every project lives under `projects/<your-project>/` and follows the
  skeleton in [CONTRIBUTING.md](CONTRIBUTING.md) — including a
  `HOW-IT-WAS-BUILT.md`, because the workflow is the interesting part.
- **Never commit credentials, tokens, or personal data.** Ever.
- Every project must run from a fresh clone.

Full rules: [CONTRIBUTING.md](CONTRIBUTING.md)

## License

MIT — see [LICENSE](LICENSE). The MIT license applies repo-wide.
