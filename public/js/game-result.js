// Loaded by both standalone builds and games inside the arcade iframe.
window.arcadeResult = async function (game, score) {
  const [{ boards }, { submitScore }] = await Promise.all([
    import("/js/boards.js"), import("/js/submit-score.js")
  ]);
  const dialog = document.createElement("dialog");
  dialog.innerHTML = `<form><h2>Post your result?</h2><p></p>
    <label>Arcade name <input required maxlength="24" pattern="[A-Za-z0-9 _\\-]{1,24}" autocomplete="nickname"></label>
    <button>Submit</button><button type="button">Skip</button>
    <div role="status"></div></form>`;
  const form = dialog.querySelector("form");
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
      form.replaceChildren(document.createTextNode("Result saved. "));
      const done = document.createElement("button");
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
  dialog.addEventListener("keydown", e => e.stopPropagation());
  dialog.addEventListener("keyup", e => e.stopPropagation());
  document.body.append(dialog);
  dialog.showModal();
};
