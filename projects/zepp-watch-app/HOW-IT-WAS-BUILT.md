# How it was built

The whole project started with one question to Muse, Dec 20, 2026:

> "For my new watch, can we build a muse app for that os?"

Muse checked what the watch actually allows before promising anything:
the Amazfit GTR 3 Pro runs Zepp OS, which takes third-party mini apps in
JavaScript via the Zeus toolchain. Then it named the honest limits up
front — no direct internet on the watch, no microphone or keyboard for
third-party apps, and no public Muse endpoint, so the app would need a
small bridge the owner controls, the same pattern as the Discord
connector. A realistic v1 was three buttons: Briefing, Note to Muse,
Status.

The reply was one tap: **"Build the proof-of-concept watch app."**

## The build

1. **Start from the vendor's reference, not from scratch.** Muse cloned
   Zepp's official `zeppos-samples` and adapted the Zepp OS 1.0
   `fetch-api` sample, copying its `shared/` messaging plumbing whole —
   the device↔phone protocol is the part you do not want to reinvent.
2. **Scaffold by hand.** `zeus create` is interactive, so the project was
   laid out manually: `app.json` targeted at the GTR 3 Pro
   (deviceSource 229/230), three pages, and a phone-side service handling
   `GET_BRIEFING` / `GET_STATUS` / `POST_NOTE`.
3. **Sample data that says so.** Until a bridge is configured, the app
   runs on built-in sample data and the watch screen is tagged
   "sample data" — a POC should never fake being live.
4. **A zero-dependency bridge.** `bridge/server.js` is plain Node:
   `GET /briefing`, `GET /status`, `POST /note` appending to
   `notes.jsonl`, the file Muse picks up later.
5. **Verify what can be verified here.** The package builds clean with
   `@zeppos/zeus-cli` (`100042-Muse-0.1.0.zab`), and all three bridge
   endpoints were tested end-to-end. What could not be verified from
   Muse's machine: the Bluetooth messaging on the real watch. That first
   sideload is the first live test, and the README says so plainly.

## The pattern worth stealing

When Muse has no direct door into a device, build the smallest bridge
you control and let Muse work through it — Discord connector, Home
Link gadget, now a watch. Earn each layer: taps before voice, sample
data before live data, sideload before store.
