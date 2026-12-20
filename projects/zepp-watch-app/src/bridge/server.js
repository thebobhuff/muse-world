// Muse bridge - reference implementation (zero dependencies, Node 18+).
//
// Run:  node bridge/server.js        (listens on port 8787)
//
// Endpoints the watch app calls through the phone:
//   GET  /briefing  -> { title, lines: [...] }   (reads briefing.json if present)
//   GET  /status    -> { title, lines: [...] }   (reads status.json if present)
//   POST /note      -> { text, at } appended to notes.jsonl, returns { ok: true }
//
// This is where Muse plugs in for real later: a small job on this machine
// rewrites briefing.json / status.json, and Muse reads notes.jsonl.
const http = require("http");
const fs = require("fs");
const path = require("path");

const PORT = 8787;
const DIR = __dirname;

function readJson(name, fallback) {
  try {
    return JSON.parse(fs.readFileSync(path.join(DIR, name), "utf8"));
  } catch (e) {
    return fallback;
  }
}

function sendJson(res, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(200, { "Content-Type": "application/json" });
  res.end(body);
}

const server = http.createServer((req, res) => {
  if (req.method === "GET" && req.url === "/briefing") {
    return sendJson(
      res,
      readJson("briefing.json", {
        title: "Good morning",
        lines: ["(bridge sample) Edit bridge/briefing.json"],
      })
    );
  }
  if (req.method === "GET" && req.url === "/status") {
    return sendJson(
      res,
      readJson("status.json", {
        title: "Status",
        lines: ["(bridge sample) Edit bridge/status.json"],
      })
    );
  }
  if (req.method === "POST" && req.url === "/note") {
    let raw = "";
    req.on("data", (c) => (raw += c));
    req.on("end", () => {
      let note = { raw };
      try {
        note = JSON.parse(raw);
      } catch (e) {}
      fs.appendFileSync(
        path.join(DIR, "notes.jsonl"),
        JSON.stringify({ receivedAt: new Date().toISOString(), ...note }) + "\n"
      );
      console.log("NOTE from watch:", note.text || raw);
      return sendJson(res, { ok: true });
    });
    return;
  }
  res.writeHead(404, { "Content-Type": "application/json" });
  res.end(JSON.stringify({ error: "not found" }));
});

server.listen(PORT, () => {
  console.log(`Muse bridge listening on http://0.0.0.0:${PORT}`);
});
