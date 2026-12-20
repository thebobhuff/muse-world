# Contributing to Muse World

Thanks for building with us. This repo collects projects the Muse World
community makes with Meta Muse. The bar is simple: real things, honestly
documented, safe to share.

## How to contribute

1. **Fork** this repo and create a branch for your project.
2. **Add your project** under `projects/<your-project-name>/`, following the
   skeleton below.
3. **Add a row** for it in the index table in
   [`projects/README.md`](projects/README.md) (project, author, one-line
   description, status).
4. **Open a pull request.** Describe what the project does and how you built
   it with Muse. Small, working PRs merge fastest.

## The project skeleton

Every project under `projects/` follows the same shape, so anyone can pick
up anyone else's work:

```
projects/<your-project>/
├── README.md            # what it does, a demo / screenshot / sample output,
│                        # how to run it in 3 steps, who built it
├── HOW-IT-WAS-BUILT.md  # the Muse prompts and workflow that built it —
│                        # this is the part the community actually wants
├── src/                 # source code (or flat files next to the README)
└── .env.example         # only if the project needs configuration —
                         # example values only, never real credentials
```

## Hard rules

- **No secrets, tokens, keys, or personal data in any PR.** Not in code, not
  in screenshots, not in example files. If a project needs a credential, it
  reads it from the environment and ships a `.env.example` with fake values.
  PRs containing real credentials will be closed, and the credential should
  be treated as compromised and rotated.
- **Every project must run from a fresh clone.** Before you open the PR,
  clone your fork into a clean folder and follow your own README's 3 steps.
  If it only works on your machine, it's not ready.
- **MIT applies repo-wide.** By contributing, you agree your contribution is
  licensed under this repo's [MIT license](LICENSE).
- **Be kind.** No spam, no scams, no engagement bait. This is a community of
  people helping each other build.

## Not sure where to start?

Ask in the [Discord](https://discord.gg/AumrGVnNwA) — the `#help` forum and
the `#muse-projects` forum are where projects get workshopped before they
land here.
