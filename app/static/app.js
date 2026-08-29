const form = document.querySelector("#triage-form");
const message = document.querySelector("#message");
const result = document.querySelector("#result");
const count = document.querySelector("#count");

function updateCount() {
  count.textContent = `${message.value.length} / 4000`;
}

function render(data) {
  result.innerHTML = `
    <div class="result-head">
      <span class="route">${data.route.replace("-", " ")}</span>
      <span class="priority priority-${data.priority}">${data.priority}</span>
    </div>
    <div class="score"><strong>${data.score}</strong><span>/ 100<br>signal score</span></div>
    <div class="summary"><small>Condensed request</small><p>${data.summary}</p></div>
    <div class="reasons"><small>Decision trace</small>${data.reasons.map((reason) => `<p><i></i>${reason}</p>`).join("")}</div>
  `;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const submit = form.querySelector(".submit");
  submit.disabled = true;
  submit.querySelector("span").textContent = "Analyzing...";

  try {
    const response = await fetch("/api/triage", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: message.value }),
    });
    if (!response.ok) throw new Error("analysis_failed");
    render(await response.json());
  } catch {
    result.innerHTML = '<p class="error">The message could not be analyzed. Check the API and try again.</p>';
  } finally {
    submit.disabled = false;
    submit.querySelector("span").textContent = "Analyze signal";
  }
});

message.addEventListener("input", updateCount);
document.querySelectorAll("[data-example]").forEach((button) => button.addEventListener("click", () => {
  message.value = button.dataset.example;
  updateCount();
  message.focus();
}));
updateCount();

