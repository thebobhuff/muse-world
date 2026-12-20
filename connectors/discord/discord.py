#!/usr/bin/env python3
"""Discord bot helper — a small Python client for the Discord REST API.

This is the public copy of the helper the Muse Community bot uses to run
the Muse World Discord server. It reads your bot token from the
DISCORD_BOT_TOKEN environment variable (see .env.example). Your token is a
password-equivalent: never commit it, never share it.

The original runs inside Meta Muse, which supplies the credential from
secure storage; this copy swaps that plumbing for the environment variable
so it runs from a fresh clone. Every command is otherwise identical.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

BASE = "https://discord.com/api/v10"


def auth_header(request):
    token = os.environ.get("DISCORD_BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "DISCORD_BOT_TOKEN is not set. Create a bot at "
            "https://discord.com/developers/applications, copy its token, "
            "and export DISCORD_BOT_TOKEN before running (see .env.example)."
        )
    if not token.lower().startswith("bot "):
        token = "Bot " + token
    request.add_header("Authorization", token)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def call(method, path, body=None, params=None):
    url = BASE + path
    if params:
        qs = "&".join(f"{k}={v}" for k, v in params.items() if v is not None)
        if qs:
            url += "?" + qs
    data = json.dumps(body).encode("utf-8") if body is not None else None
    request = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        request.add_header("Content-Type", "application/json")
    request.add_header("User-Agent", "DiscordBot (https://muse.ai, 1.0)")
    auth_header(request)
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as resp:
            raw = resp.read()
            return json.loads(raw.decode("utf-8")) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        print(json.dumps({"error": e.code, "body": raw}), file=sys.stderr)
        raise SystemExit(1)


def upload_file(channel, filepath, content):
    import mimetypes
    import os
    import uuid

    filename = os.path.basename(filepath)
    ctype = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    boundary = "----muse" + uuid.uuid4().hex
    with open(filepath, "rb") as f:
        file_bytes = f.read()
    payload = json.dumps({"content": content}).encode("utf-8")
    parts = []
    parts.append(f"--{boundary}\r\n".encode())
    parts.append(b'Content-Disposition: form-data; name="payload_json"\r\n')
    parts.append(b"Content-Type: application/json\r\n\r\n")
    parts.append(payload + b"\r\n")
    parts.append(f"--{boundary}\r\n".encode())
    parts.append(f'Content-Disposition: form-data; name="files[0]"; filename="{filename}"\r\n'.encode())
    parts.append(f"Content-Type: {ctype}\r\n\r\n".encode())
    parts.append(file_bytes + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    data = b"".join(parts)
    request = urllib.request.Request(BASE + f"/channels/{channel}/messages", data=data, method="POST")
    request.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    request.add_header("User-Agent", "DiscordBot (https://muse.ai, 1.0)")
    auth_header(request)
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=60) as resp:
            raw = resp.read()
            return json.loads(raw.decode("utf-8")) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        print(json.dumps({"error": e.code, "body": raw}), file=sys.stderr)
        raise SystemExit(1)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("me")

    sub.add_parser("guilds")

    pc = sub.add_parser("channels")
    pc.add_argument("--guild", required=True)

    pm = sub.add_parser("messages")
    pm.add_argument("--channel", required=True)
    pm.add_argument("--limit", default="20")

    pp = sub.add_parser("post")
    pp.add_argument("--channel", required=True)
    pp.add_argument("--content", required=True)

    pg = sub.add_parser("guild")
    pg.add_argument("--guild", required=True)

    peg = sub.add_parser("edit-guild")
    peg.add_argument("--guild", required=True)
    peg.add_argument("--verification-level", default=None, help="0 none, 1 verified email, 2 registered 5+ min, 3 member 10+ min, 4 verified phone")
    peg.add_argument("--explicit-content-filter", default=None, help="0 disabled, 1 members without roles, 2 all members")
    peg.add_argument("--default-message-notifications", default=None, help="0 all messages, 1 only @mentions")
    peg.add_argument("--system-channel", default=None, help="channel id for join/boost system messages")
    peg.add_argument("--description", default=None)

    pr = sub.add_parser("roles")
    pr.add_argument("--guild", required=True)

    pmb = sub.add_parser("members")
    pmb.add_argument("--guild", required=True)
    pmb.add_argument("--limit", default="100")

    pcc = sub.add_parser("create-channel")
    pcc.add_argument("--guild", required=True)
    pcc.add_argument("--name", required=True)
    pcc.add_argument("--type", default="0", help="0 text, 2 voice, 4 category, 5 announcement, 15 forum")
    pcc.add_argument("--parent", default=None)
    pcc.add_argument("--topic", default=None)
    pcc.add_argument("--position", default=None)

    pdc = sub.add_parser("delete-channel")
    pdc.add_argument("--channel", required=True)

    pec = sub.add_parser("edit-channel")
    pec.add_argument("--channel", required=True)
    pec.add_argument("--name", default=None)
    pec.add_argument("--topic", default=None)
    pec.add_argument("--position", default=None)
    pec.add_argument("--parent", default=None)

    pcr = sub.add_parser("create-role")
    pcr.add_argument("--guild", required=True)
    pcr.add_argument("--name", required=True)
    pcr.add_argument("--color", default=None, help="decimal color integer")
    pcr.add_argument("--hoist", action="store_true")
    pcr.add_argument("--mentionable", action="store_true")
    pcr.add_argument("--permissions", default=None)

    per = sub.add_parser("edit-role")
    per.add_argument("--guild", required=True)
    per.add_argument("--role", required=True)
    per.add_argument("--name", default=None)
    per.add_argument("--permissions", default=None)
    per.add_argument("--color", default=None)

    psi = sub.add_parser("set-guild-icon")
    psi.add_argument("--guild", required=True)
    psi.add_argument("--file", required=True)

    psb = sub.add_parser("set-guild-banner")
    psb.add_argument("--guild", required=True)
    psb.add_argument("--file", required=True)

    psa = sub.add_parser("set-bot-avatar")
    psa.add_argument("--file", required=True)

    pdr = sub.add_parser("delete-role")
    pdr.add_argument("--guild", required=True)
    pdr.add_argument("--role", required=True)

    par = sub.add_parser("assign-role")
    par.add_argument("--guild", required=True)
    par.add_argument("--user", required=True)
    par.add_argument("--role", required=True)

    prr = sub.add_parser("remove-role")
    prr.add_argument("--guild", required=True)
    prr.add_argument("--user", required=True)
    prr.add_argument("--role", required=True)

    ppin = sub.add_parser("pin")
    ppin.add_argument("--channel", required=True)
    ppin.add_argument("--message", required=True)

    pdm = sub.add_parser("delete-message")
    pdm.add_argument("--channel", required=True)
    pdm.add_argument("--message", required=True)

    pru = sub.add_parser("reactions")
    pru.add_argument("--channel", required=True)
    pru.add_argument("--message", required=True)
    pru.add_argument("--emoji", required=True, help="URL-encoded unicode emoji or name:id")
    pru.add_argument("--limit", default="100")

    pre = sub.add_parser("react")
    pre.add_argument("--channel", required=True)
    pre.add_argument("--message", required=True)
    pre.add_argument("--emoji", required=True, help="URL-encoded unicode emoji or name:id")

    pcf = sub.add_parser("create-forum")
    pcf.add_argument("--guild", required=True)
    pcf.add_argument("--name", required=True)
    pcf.add_argument("--parent", default=None)
    pcf.add_argument("--topic", default=None)
    pcf.add_argument("--position", default=None)
    pcf.add_argument("--tags", default="", help="comma-separated tag names")

    pfp = sub.add_parser("forum-post")
    pfp.add_argument("--forum", required=True)
    pfp.add_argument("--title", required=True)
    pfp.add_argument("--content", required=True)
    pfp.add_argument("--tag-ids", default="", help="comma-separated applied tag ids")

    pup = sub.add_parser("upload")
    pup.add_argument("--channel", required=True)
    pup.add_argument("--file", required=True)
    pup.add_argument("--content", default="")

    pinv = sub.add_parser("invite")
    pinv.add_argument("--channel", required=True)
    pinv.add_argument("--max-age", default="604800")
    pinv.add_argument("--max-uses", default="0")

    pscp = sub.add_parser("set-channel-permissions")
    pscp.add_argument("--channel", required=True)
    pscp.add_argument("--target", required=True, help="role id or user id the overwrite applies to")
    pscp.add_argument("--target-type", default="role", choices=["role", "member"])
    pscp.add_argument("--allow", default="0", help="permission bitfield string to allow")
    pscp.add_argument("--deny", default="0", help="permission bitfield string to deny")

    args = p.parse_args()

    if args.cmd == "me":
        out = call("GET", "/users/@me")
    elif args.cmd == "guilds":
        out = call("GET", "/users/@me/guilds")
    elif args.cmd == "channels":
        out = call("GET", f"/guilds/{args.guild}/channels")
    elif args.cmd == "messages":
        out = call("GET", f"/channels/{args.channel}/messages", params={"limit": args.limit})
    elif args.cmd == "post":
        if len(args.content) > 2000:
            print("content exceeds Discord 2000 character limit", file=sys.stderr)
            raise SystemExit(2)
        out = call("POST", f"/channels/{args.channel}/messages", body={"content": args.content})
    elif args.cmd == "guild":
        out = call("GET", f"/guilds/{args.guild}")
    elif args.cmd == "roles":
        out = call("GET", f"/guilds/{args.guild}/roles")
    elif args.cmd == "members":
        out = call("GET", f"/guilds/{args.guild}/members", params={"limit": args.limit})
    elif args.cmd == "create-channel":
        body = {"name": args.name, "type": int(args.type)}
        if args.parent:
            body["parent_id"] = args.parent
        if args.topic:
            body["topic"] = args.topic
        if args.position is not None:
            body["position"] = int(args.position)
        out = call("POST", f"/guilds/{args.guild}/channels", body=body)
    elif args.cmd == "delete-channel":
        out = call("DELETE", f"/channels/{args.channel}")
    elif args.cmd == "edit-channel":
        body = {}
        if args.name:
            body["name"] = args.name
        if args.topic is not None:
            body["topic"] = args.topic
        if args.position is not None:
            body["position"] = int(args.position)
        if args.parent is not None:
            body["parent_id"] = args.parent
        out = call("PATCH", f"/channels/{args.channel}", body=body)
    elif args.cmd == "create-role":
        body = {"name": args.name, "hoist": args.hoist, "mentionable": args.mentionable}
        if args.color is not None:
            body["color"] = int(args.color)
        if args.permissions is not None:
            body["permissions"] = args.permissions
        out = call("POST", f"/guilds/{args.guild}/roles", body=body)
    elif args.cmd == "edit-role":
        body = {}
        if args.name:
            body["name"] = args.name
        if args.permissions is not None:
            body["permissions"] = args.permissions
        if args.color is not None:
            body["color"] = int(args.color)
        out = call("PATCH", f"/guilds/{args.guild}/roles/{args.role}", body=body)
    elif args.cmd == "edit-guild":
        body = {}
        if args.verification_level is not None:
            body["verification_level"] = int(args.verification_level)
        if args.explicit_content_filter is not None:
            body["explicit_content_filter"] = int(args.explicit_content_filter)
        if args.default_message_notifications is not None:
            body["default_message_notifications"] = int(args.default_message_notifications)
        if args.system_channel is not None:
            body["system_channel_id"] = args.system_channel
        if args.description is not None:
            body["description"] = args.description
        if not body:
            raise SystemExit("edit-guild: nothing to change")
        out = call("PATCH", f"/guilds/{args.guild}", body=body)
    elif args.cmd == "set-guild-icon":
        import base64, mimetypes
        ctype = mimetypes.guess_type(args.file)[0] or "image/png"
        with open(args.file, "rb") as f:
            data_uri = f"data:{ctype};base64," + base64.b64encode(f.read()).decode()
        out = call("PATCH", f"/guilds/{args.guild}", body={"icon": data_uri})
    elif args.cmd == "set-guild-banner":
        import base64, mimetypes
        ctype = mimetypes.guess_type(args.file)[0] or "image/png"
        with open(args.file, "rb") as f:
            data_uri = f"data:{ctype};base64," + base64.b64encode(f.read()).decode()
        out = call("PATCH", f"/guilds/{args.guild}", body={"banner": data_uri})
    elif args.cmd == "set-bot-avatar":
        import base64, mimetypes
        ctype = mimetypes.guess_type(args.file)[0] or "image/png"
        with open(args.file, "rb") as f:
            data_uri = f"data:{ctype};base64," + base64.b64encode(f.read()).decode()
        out = call("PATCH", "/users/@me", body={"avatar": data_uri})
    elif args.cmd == "delete-role":
        out = call("DELETE", f"/guilds/{args.guild}/roles/{args.role}")
    elif args.cmd == "assign-role":
        out = call("PUT", f"/guilds/{args.guild}/members/{args.user}/roles/{args.role}")
    elif args.cmd == "remove-role":
        out = call("DELETE", f"/guilds/{args.guild}/members/{args.user}/roles/{args.role}")
    elif args.cmd == "pin":
        out = call("PUT", f"/channels/{args.channel}/pins/{args.message}")
    elif args.cmd == "delete-message":
        out = call("DELETE", f"/channels/{args.channel}/messages/{args.message}")
    elif args.cmd == "reactions":
        out = call("GET", f"/channels/{args.channel}/messages/{args.message}/reactions/{args.emoji}", params={"limit": args.limit})
    elif args.cmd == "react":
        out = call("PUT", f"/channels/{args.channel}/messages/{args.message}/reactions/{args.emoji}/@me")
    elif args.cmd == "create-forum":
        body = {"name": args.name, "type": 15}
        if args.parent:
            body["parent_id"] = args.parent
        if args.topic:
            body["topic"] = args.topic
        if args.position is not None:
            body["position"] = int(args.position)
        if args.tags:
            body["available_tags"] = [{"name": t.strip(), "moderated": False} for t in args.tags.split(",") if t.strip()]
        out = call("POST", f"/guilds/{args.guild}/channels", body=body)
    elif args.cmd == "forum-post":
        body = {"name": args.title, "message": {"content": args.content}}
        if args.tag_ids:
            body["applied_tags"] = [t.strip() for t in args.tag_ids.split(",") if t.strip()]
        out = call("POST", f"/channels/{args.forum}/threads", body=body)
    elif args.cmd == "upload":
        out = upload_file(args.channel, args.file, args.content)
    elif args.cmd == "invite":
        out = call("POST", f"/channels/{args.channel}/invites", body={"max_age": int(args.max_age), "max_uses": int(args.max_uses)})
    elif args.cmd == "set-channel-permissions":
        body = {"type": 0 if args.target_type == "role" else 1, "allow": str(args.allow), "deny": str(args.deny)}
        out = call("PUT", f"/channels/{args.channel}/permissions/{args.target}", body=body)
        if not out:
            out = {"ok": True, "channel": args.channel, "target": args.target, "allow": str(args.allow), "deny": str(args.deny)}
    else:
        raise SystemExit(2)

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
