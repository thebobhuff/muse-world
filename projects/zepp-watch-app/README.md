# Muse on your wrist — Zepp OS watch app (proof of concept)

A Zepp OS mini app that puts your Muse on an Amazfit watch: **Briefing**,
**Note to Muse**, and **Status**, one tap each.

Built by Bob Huff ([@thebobhuff](https://github.com/thebobhuff)) with Muse,
Dec 20, 2026. Status: proof of concept — the package builds clean with the
official Zeus CLI and the bridge is tested end-to-end; the first on-watch
sideload is the first live test of the Bluetooth messaging on real hardware.

## How it works

```
Watch app (src/pages/)  --BLE-->  Phone side service (src/app-side/)  --HTTP-->  Bridge (src/bridge/)
   hmUI screens                    runs inside the Zepp app                     Node server you control
   tap a button                    fetch() to BRIDGE_URL                        /briefing /status /note
```

- The watch has no direct internet. The phone-side service inside the Zepp
  app does the network calls and talks to the watch over Bluetooth.
- There is no public endpoint for talking to Muse directly, so the app
  talks to a small bridge you control — the same pattern as the
  [Discord connector](../../connectors/discord/). Notes from the watch land
  in `src/bridge/notes.jsonl` for your Muse to pick up.
- With `BRIDGE_URL` empty (the default), the phone side returns built-in
  sample data, and the watch tags the screen "sample data" so it is never
  mistaken for real content.
- No voice dictation: Zepp OS does not open the microphone or a keyboard to
  third-party apps on the GTR 3 Pro, so notes are one-tap presets.

## Run it in 3 steps

You need Node.js 18+ and an Amazfit GTR 3 / GTR 3 Pro (Zepp OS 1.0).

1. `npm i -g @zeppos/zeus-cli`, then in `src/`: `zeus preview` — a QR code
   is generated.
2. On your phone: **Zepp app → Profile → your watch → Developer Mode**, then
   scan the QR code to install. "Muse" appears in the watch's app list.
3. Optional, for live data: run `node src/bridge/server.js` (port 8787),
   set `BRIDGE_URL` in `src/app-side/index.js` to your PC's LAN address
   (phone and PC on the same Wi-Fi), then re-run `zeus preview` and
   reinstall. Edit `src/bridge/briefing.json` and `status.json` to change
   what the watch shows.

## Honest limits

- `appId` 100042 is a local placeholder. A real Zepp developer appId is
  only needed to publish to the Zepp app store, not for sideloading.
- Targets: GTR 3 Pro (deviceSource 229/230) and GTR 3 (226/227), design
  width 480, Zepp OS API 1.0.
- If a screen hangs on "Loading...", the phone-side service did not answer;
  check the Zepp app is connected to the watch.

## Next steps

1. Your Muse writes real `briefing.json` / `status.json` on a schedule
   (the morning briefing job).
2. Your Muse watches `notes.jsonl` and acts on watch notes.
3. More note presets, or a fourth screen.
