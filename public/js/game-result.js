// Loaded by both standalone builds and games inside the arcade iframe.
window.arcadeResult = async function (game, score) {
  const [{ boards }, { submitScore }] = await Promise.all([
    import("/js/boards.js"), import("/js/submit-score.js")
  ]);
  const dialog = document.createElement("dialog");
  // ==================================================================
  // edited by parker
  // changing to update the leaderboard
  // ==================================================================
  const frame = document.createElement("iframe");
  frame.title = "Post your arcade result";
  frame.style.cssText = "display:block;width:min(21rem,70vw);height:13rem;border:0";
  dialog.setAttribute("aria-label", frame.title);
  dialog.append(frame);
  document.body.append(dialog);
  dialog.showModal();

  const formDocument = frame.contentDocument;
  formDocument.body.innerHTML = `<form><h2>Post your result?</h2><p></p>
    <label>Arcade name <input required maxlength="24" pattern="[A-Za-z0-9 _\\-]{1,24}" autocomplete="nickname"></label>
    <button>Submit</button><button type="button">Skip</button>
    <div role="status"></div></form>`;
  const form = formDocument.querySelector("form");
  const input = form.querySelector("input");
  try { input.value = localStorage.getItem("arcade-name") || ""; } catch {}
  form.querySelector("p").textContent = boards[game][0] + " · " + score + " " + boards[game][1];
  dialog.addEventListener("close", () => dialog.remove());
  form.querySelector('[type="button"]').onclick = () => dialog.close();
  form.onsubmit = async event => {
    event.preventDefault();
    const button = form.querySelector("button");
    button.disabled = true;
    try {
      await submitScore(game, input.value, score);
      try { localStorage.setItem("arcade-name", input.value.trim()); } catch {}
      form.replaceChildren(formDocument.createTextNode("Result saved. "));
      const done = formDocument.createElement("button");
      done.type = "button";
      done.textContent = "Continue";
      done.onclick = () => dialog.close();
      form.append(done);
      done.focus();
    } catch (error) {
      form.querySelector('[role="status"]').textContent = error.message;
      button.disabled = false;
    }
  };
  formDocument.addEventListener("keydown", event => {
    if (event.key === "Escape") {
      event.preventDefault();
      dialog.close();
    }
  });
  input.focus();
};