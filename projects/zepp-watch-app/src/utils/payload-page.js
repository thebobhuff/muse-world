import { TEXT_COLOR, MUTED_COLOR } from "./config/constants";
import { DEVICE_WIDTH } from "./config/device";

const logger = DeviceRuntimeCore.HmLogger.getLogger("muse_watch");
const { messageBuilder } = getApp()._options.globalData;

// Shared renderer for the Briefing and Status pages: asks the phone-side
// service for a payload and renders title + lines as wrapped text.
export function renderPayloadPage(heading, method) {
  const titleWidget = hmUI.createWidget(hmUI.widget.TEXT, {
    x: px(56),
    y: px(52),
    w: DEVICE_WIDTH - px(112),
    h: px(48),
    color: TEXT_COLOR,
    text_size: px(36),
    align_h: hmUI.align.CENTER_H,
    align_v: hmUI.align.CENTER_V,
    text_style: hmUI.text_style.NONE,
    text: heading,
  });

  const bodyWidget = hmUI.createWidget(hmUI.widget.TEXT, {
    x: px(64),
    y: px(118),
    w: DEVICE_WIDTH - px(128),
    h: px(300),
    color: TEXT_COLOR,
    text_size: px(30),
    align_h: hmUI.align.LEFT,
    align_v: hmUI.align.TOP,
    text_style: hmUI.text_style.WRAP,
    text: "Loading...",
  });

  const sourceWidget = hmUI.createWidget(hmUI.widget.TEXT, {
    x: px(56),
    y: px(424),
    w: DEVICE_WIDTH - px(112),
    h: px(30),
    color: MUTED_COLOR,
    text_size: px(22),
    align_h: hmUI.align.CENTER_H,
    align_v: hmUI.align.CENTER_V,
    text_style: hmUI.text_style.NONE,
    text: "",
  });

  messageBuilder
    .request({ method: method })
    .then((data) => {
      const { result = {} } = data || {};
      const lines = Array.isArray(result.lines) ? result.lines : [];
      const text = (result.title ? result.title + "\n\n" : "") + lines.join("\n");
      bodyWidget.setProperty(hmUI.prop.MORE, { text: text || "Nothing here." });
      sourceWidget.setProperty(hmUI.prop.MORE, {
        text: result.source === "bridge" ? "live from your bridge" : "sample data",
      });
      logger.log("rendered " + method);
    })
    .catch(() => {
      bodyWidget.setProperty(hmUI.prop.MORE, {
        text: "Could not reach your phone.\nMake sure the Zepp app is connected.",
      });
    });

  return { titleWidget, bodyWidget, sourceWidget };
}
