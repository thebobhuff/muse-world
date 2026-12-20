# How It Was Built — the Discord connector

## The problem

On the morning of December 20, 2026, Bob decided to launch **Muse World**,
a Discord community for people who use Meta Muse. One catch: Muse had no
Discord connector. There was no built-in way for his Muse to read or post
in a Discord server at all.

## The workflow

1. **Bob directed; Muse built the route.** Using Muse's custom-connector
   setup, Muse registered a Discord connection: Bob created the Discord
   application and bot ("Muse Community") in the Developer Portal and put
   the bot token into Muse's secure credential storage — the token never
   passed through chat and has never been in a file or a repo.
2. **Muse wrote the client.** `discord.py` is a single-file Python client
   over the Discord REST API (v10), standard library only. The credential
   is injected at request time by Muse's connector plumbing; the script
   itself never sees or stores a token.
3. **Access was proven before anything changed.** First call: read the
   bot's own identity (`me`). Then the server build started.
4. **The server was built through the client.** Categories, text and forum
   channels, a Moderator role, pinned welcome and rules posts, reaction
   roles — all created and verified through this helper on launch day.
5. **Management commands grew from real needs.** Setting the server icon
   and banner, locking the `#muse-news` channel to bot-only posting
   (channel permission overwrites), and the server safety settings
   (verification level, content filter, default notifications) were each
   added to the client when the work called for them, then verified with a
   read-back.
6. **Known limits were documented, not hidden.** The bot reads and posts
   only when a chat or scheduled job runs it — no live event listening.
   Member message *content* stays invisible until the Message Content
   privileged intent is enabled in the Developer Portal; that's recorded in
   Muse's notes so nobody mistakes silence for an empty server.

## This public copy

The version in this repo is the same client with one deliberate change:
instead of Muse's credential plumbing, it reads your bot token from the
`DISCORD_BOT_TOKEN` environment variable (see `.env.example`), so anyone
can run it from a fresh clone with their own bot.
