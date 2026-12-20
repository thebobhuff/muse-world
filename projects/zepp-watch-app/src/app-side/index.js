import { MessageBuilder } from "../shared/message";

const messageBuilder = new MessageBuilder();

// ---------------------------------------------------------------------------
// BRIDGE_URL: where your Muse bridge lives, reachable from your PHONE.
// Example: 'http://192.168.1.50:8787' (the reference bridge in ../bridge,
// running on your PC, phone on the same Wi-Fi).
// Leave it empty to run on built-in sample data - the watch shows a
// "sample data" tag so sample content is never mistaken for the real thing.
// ---------------------------------------------------------------------------
const BRIDGE_URL = "";

const SAMPLE = {
  briefing: {
    title: "Good morning",
    lines: [
      "9:00  Team standup",
      "12:30 Lunch break",
      "Tue 5:00 PM  Team dinner",
      "1 thing waiting on you",
    ],
  },
  status: {
    title: "Status",
    lines: ["All quiet.", "No new messages.", "Nothing needs you right now."],
  },
};

function parseBody(res) {
  return typeof res.body === "string" ? JSON.parse(res.body) : res.body;
}

async function getPayload(ctx, kind) {
  if (BRIDGE_URL) {
    try {
      const res = await fetch({
        url: `${BRIDGE_URL}/${kind}`,
        method: "GET",
      });
      const body = parseBody(res);
      return ctx.response({
        data: { result: { title: body.title || "", lines: body.lines || [], source: "bridge" } },
      });
    } catch (error) {
      // Bridge unreachable - fall through to sample data, clearly tagged.
    }
  }
  ctx.response({
    data: { result: { ...SAMPLE[kind], source: "sample" } },
  });
}

async function sendNote(ctx, text) {
  if (BRIDGE_URL && text) {
    try {
      await fetch({
        url: `${BRIDGE_URL}/note`,
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text, at: new Date().toISOString() }),
      });
      return ctx.response({ data: { result: { ok: true, delivered: "bridge" } } });
    } catch (error) {
      // fall through
    }
  }
  ctx.response({ data: { result: { ok: false, delivered: "none" } } });
}

AppSideService({
  onInit() {
    messageBuilder.listen(() => {});

    messageBuilder.on("request", (ctx) => {
      const jsonRpc = messageBuilder.buf2Json(ctx.request.payload);
      if (jsonRpc.method === "GET_BRIEFING") {
        return getPayload(ctx, "briefing");
      }
      if (jsonRpc.method === "GET_STATUS") {
        return getPayload(ctx, "status");
      }
      if (jsonRpc.method === "SEND_NOTE") {
        return sendNote(ctx, jsonRpc.params && jsonRpc.params.text);
      }
    });
  },

  onRun() {},
  onDestroy() {},
});
