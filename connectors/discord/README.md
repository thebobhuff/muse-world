# Discord connector — the bot client that runs Muse World

`discord.py` is a small, dependency-free Python client for the
[Discord REST API](https://discord.com/developers/docs/reference) (v10).
It's the helper the **Muse Community** bot uses to run the Muse World
Discord server: reading and posting messages, managing channels, forums,
and roles, setting the server icon and banner, and applying safety
settings — all as plain HTTPS calls you can read end to end.

No framework, no SDK. Python 3 standard library only.

## Run it in 3 steps

1. **Create a bot.** At
   [discord.com/developers/applications](https://discord.com/developers/applications),
   create an application, add a bot, and copy its token. Invite the bot to
   your server with the permissions it needs (start with View Channel,
   Send Messages, Read Message History; widen only deliberately).
2. **Give it your token — through the environment, never a file in git:**

   ```bash
   export DISCORD_BOT_TOKEN="your-bot-token-here"   # see .env.example
   ```

3. **Check it works:**

   ```bash
   python3 discord.py me        # prints your bot's identity
   python3 discord.py guilds    # servers the bot belongs to
   ```

## What it can do

```
me · guilds · guild · channels · messages · post · upload
create-channel · edit-channel · delete-channel · create-forum · forum-post
roles · members · create-role · edit-role · delete-role
assign-role · remove-role · set-channel-permissions
pin · delete-message · react · reactions · invite
edit-guild · set-guild-icon · set-guild-banner · set-bot-avatar
```

Run `python3 discord.py <command> --help` for each command's arguments.

## Security notes

- **Your bot token is a password.** Anyone who has it controls your bot.
  This repo contains no token, and the Muse World server's own bot token
  is not — and will never be — in this repo. If you ever paste a token
  somewhere public, reset it in the Developer Portal immediately.
- Redirects are refused on authenticated requests, and message posts over
  Discord's 2000-character limit are rejected before sending.
- The bot only acts when the script runs — it's a REST client, not a
  gateway listener, so nothing here receives live events.

## Provenance

Built with Meta Muse on December 20, 2026 to set up and operate the Muse
World server — see [HOW-IT-WAS-BUILT.md](HOW-IT-WAS-BUILT.md). The original
runs inside Muse, which supplies the credential from secure storage; this
public copy swaps that plumbing for the `DISCORD_BOT_TOKEN` environment
variable so it runs from a fresh clone. Every command is otherwise
identical.
