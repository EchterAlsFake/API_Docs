document.addEventListener("click", async (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  if (button.hasAttribute("data-copy")) {
    const original = button.dataset.original || button.textContent;
    button.dataset.original = original;
    try {
      await navigator.clipboard.writeText(button.dataset.copy);
      button.textContent = "Copied";
    } catch {
      const field = document.createElement("textarea");
      field.value = button.dataset.copy;
      field.setAttribute("aria-label", "Select and copy this text");
      field.readOnly = true;
      button.after(field);
      field.focus();
      field.select();
      field.addEventListener("blur", () => field.remove(), { once: true });
      button.textContent = "Select & copy";
    }
    const status = document.getElementById("copy-status");
    if (status) status.textContent = button.textContent;
    setTimeout(() => {
      button.textContent = original;
    }, 1500);
  }
  if (button.dataset.provider) {
    const demo = button.closest(".specimen");
    demo
      .querySelectorAll("[data-provider]")
      .forEach((b) => b.setAttribute("aria-pressed", String(b === button)));
    demo
      .querySelectorAll(".sample-panel")
      .forEach(
        (panel) =>
          (panel.hidden = panel.id !== "sample-" + button.dataset.provider),
      );
  }
  if (button.dataset.view) {
    const panel = button.closest(".sample-panel");
    panel
      .querySelectorAll("[data-view]")
      .forEach((b) => b.setAttribute("aria-pressed", String(b === button)));
    panel
      .querySelectorAll("[data-content]")
      .forEach(
        (content) =>
          (content.hidden = content.dataset.content !== button.dataset.view),
      );
  }
});

const replayVideo = document.querySelector(".terminal video");
if (replayVideo) {
  const replayButton = document.querySelector(".replay");
  replayVideo.controls = false;
  replayButton.hidden = false;
  replayButton.addEventListener("click", async () => {
    if (!replayVideo.paused) {
      replayVideo.pause();
      return;
    }
    try {
      if (replayVideo.ended) replayVideo.currentTime = 0;
      await replayVideo.play();
    } catch {
      replayVideo.controls = true;
      replayButton.hidden = true;
    }
  });
  replayVideo.addEventListener("play", () => {
    replayButton.textContent = "Pause";
  });
  replayVideo.addEventListener("pause", () => {
    replayButton.textContent = replayVideo.ended ? "Replay" : "Resume";
  });
  replayVideo.addEventListener("ended", () => {
    replayButton.textContent = "Replay";
  });
}
