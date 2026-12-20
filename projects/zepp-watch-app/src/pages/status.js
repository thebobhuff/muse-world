import { renderPayloadPage } from "../utils/payload-page";

Page({
  build() {
    renderPayloadPage("Status", "GET_STATUS");
  },
});
