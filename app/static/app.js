const form = document.querySelector("#triage-form");
const message = document.querySelector("#message");
const result = document.querySelector("#result");
const count = document.querySelector("#count");

function updateCount() {
  count.textContent = `${message.value.length} / 4000`;
}

function render(data) {
  result.replaceChildren();

  const head = document.createElement("div");
  head.className = "result-head";
  const route = document.createElement("span");
  route.className = "route";
  route.textContent = data.route.replace("-", " ");
  const priority = document.createElement("span");
  priority.className = `priority priority-${data.priority}`;
  priority.textContent = data.priority;
  head.append(route, priority);

  const score = document.createElement("div");
  score.className = "score";
  const scoreValue = document.createElement("strong");
  scoreValue.textContent = data.score;
  const scoreLabel = document.createElement("span");
  scoreLabel.append("/ 100", document.createElement("br"), "signal score");
  score.append(scoreValue, scoreLabel);

  const summary = document.createElement("div");
  summary.className = "summary";
  const summaryLabel = document.createElement("small");
  summaryLabel.textContent = "Condensed request";
  const summaryText = document.createElement("p");
  summaryText.textContent = data.summary;
  summary.append(summaryLabel, summaryText);

  const reasons = document.createElement("div");
  reasons.className = "reasons";
  const reasonsLabel = document.createElement("small");
  reasonsLabel.textContent = "Decision trace";
  reasons.append(reasonsLabel);
  data.reasons.forEach((reason) => {
    const item = document.createElement("p");
    item.append(document.createElement("i"), reason);
    reasons.append(item);
  });

  result.append(head, score, summary, reasons);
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
    const error = document.createElement("p");
    error.className = "error";
    error.textContent = "The message could not be analyzed. Check the API and try again.";
    result.replaceChildren(error);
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
