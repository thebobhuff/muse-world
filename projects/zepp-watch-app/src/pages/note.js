import {
  DEFAULT_COLOR,
  DEFAULT_COLOR_TRANSPARENT,
  TEXT_COLOR,
} from "../utils/config/constants";
import { DEVICE_WIDTH } from "../utils/config/device";

const logger = DeviceRuntimeCore.HmLogger.getLogger("muse_watch");
const { messageBuilder } = getApp()._options.globalData;

// No keyboard or mic API for third-party apps on the GTR 3 Pro, so a "note"
// is one of these preset requests. Tapping one sends it through the phone
// to your bridge (see app-side/index.js and bridge/server.js).
const NOTES = [
  "Start my morning briefing",
  "Check my email and messages",
  "What's waiting on me?",
];

Page({
  build() {
    hmUI.createWidget(hmUI.widget.TEXT, {
      x: px(56),
      y: px(52),
      w: DEVICE_WIDTH - px(112),
      h: px(48),
      color: TEXT_COLOR,
      text_size: px(36),
      align_h: hmUI.align.CENTER_H,
      align_v: hmUI.align.CENTER_V,
      text_style: hmUI.text_style.NONE,
      text: "Note to Muse",
    });

    const resultWidget = hmUI.createWidget(hmUI.widget.TEXT, {
      x: px(56),
      y: px(392),
      w: DEVICE_WIDTH - px(112),
      h: px(56),
      color: TEXT_COLOR,
      text_size: px(26),
      align_h: hmUI.align.CENTER_H,
      align_v: hmUI.align.CENTER_V,
      text_style: hmUI.text_style.WRAP,
      text: "",
    });

    NOTES.forEach((note, i) => {
      hmUI.createWidget(hmUI.widget.BUTTON, {
        x: (DEVICE_WIDTH - px(360)) / 2,
        y: px(118 + i * 88),
        w: px(360),
        h: px(76),
        text_size: px(27),
        radius: px(14),
        normal_color: DEFAULT_COLOR,
        press_color: DEFAULT_COLOR_TRANSPARENT,
        text: note,
        click_func: () => {
          resultWidget.setProperty(hmUI.prop.MORE, { text: "Sending..." });
          messageBuilder
            .request({ method: "SEND_NOTE", params: { text: note } })
            .then((data) => {
              const { result = {} } = data || {};
              resultWidget.setProperty(hmUI.prop.MORE, {
                text:
                  result.ok && result.delivered === "bridge"
                    ? "Sent to Muse"
                    : "No bridge yet - see README",
              });
              logger.log("note result " + JSON.stringify(result));
            })
            .catch(() => {
              resultWidget.setProperty(hmUI.prop.MORE, {
                text: "Could not reach your phone.",
              });
            });
        },
      });
    });
  },
});
