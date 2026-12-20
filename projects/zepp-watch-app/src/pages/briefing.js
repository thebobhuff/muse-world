import { renderPayloadPage } from "../utils/payload-page";

Page({
  build() {
    renderPayloadPage("Briefing", "GET_BRIEFING");
  },
});
