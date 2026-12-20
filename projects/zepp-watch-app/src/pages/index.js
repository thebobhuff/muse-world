import {
  DEFAULT_COLOR,
  DEFAULT_COLOR_TRANSPARENT,
  ACCENT_COLOR,
  TEXT_COLOR,
} from "../utils/config/constants";
import { DEVICE_WIDTH } from "../utils/config/device";

const logger = DeviceRuntimeCore.HmLogger.getLogger("muse_watch");

function menuButton(y, text, page) {
  return {
    x: (DEVICE_WIDTH - px(340)) / 2,
    y: px(y),
    w: px(340),
    h: px(84),
    text_size: px(34),
    radius: px(16),
    normal_color: DEFAULT_COLOR,
    press_color: DEFAULT_COLOR_TRANSPARENT,
    text: text,
    click_func: () => {
      logger.log("open " + page);
      hmApp.gotoPage({ url: page });
    },
  };
}

Page({
  build() {
    hmUI.createWidget(hmUI.widget.TEXT, {
      x: px(40),
      y: px(58),
      w: DEVICE_WIDTH - px(80),
      h: px(64),
      color: ACCENT_COLOR,
      text_size: px(52),
      align_h: hmUI.align.CENTER_H,
      align_v: hmUI.align.CENTER_V,
      text_style: hmUI.text_style.NONE,
      text: "MUSE",
    });

    hmUI.createWidget(hmUI.widget.TEXT, {
      x: px(40),
      y: px(122),
      w: DEVICE_WIDTH - px(80),
      h: px(36),
      color: TEXT_COLOR,
      text_size: px(26),
      align_h: hmUI.align.CENTER_H,
      align_v: hmUI.align.CENTER_V,
      text_style: hmUI.text_style.NONE,
      text: "on your wrist",
    });

    hmUI.createWidget(
      hmUI.widget.BUTTON,
      menuButton(176, "Briefing", "pages/briefing")
    );
    hmUI.createWidget(
      hmUI.widget.BUTTON,
      menuButton(276, "Note to Muse", "pages/note")
    );
    hmUI.createWidget(
      hmUI.widget.BUTTON,
      menuButton(376, "Status", "pages/status")
    );
  },
});
