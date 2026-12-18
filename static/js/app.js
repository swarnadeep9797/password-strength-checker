const passwordInput = document.getElementById("password");
const toggleButton = document.getElementById("toggleVisibility");
const eyeIcon = document.getElementById("eyeIcon");
const strengthLabel = document.getElementById("strengthLabel");
const meterFill = document.getElementById("meterFill");
const meter = document.getElementById("meter");
const feedback = document.getElementById("feedback");
const checksContainer = document.getElementById("checks");
const checkCount = document.getElementById("checkCount");

let debounceTimer;
let requestController;

toggleButton.addEventListener("click", () => {
  const showing = passwordInput.type === "password";
  passwordInput.type = showing ? "text" : "password";
  eyeIcon.textContent = showing ? "◎" : "◉";
  toggleButton.setAttribute("aria-label", showing ? "Hide password" : "Show password");
  passwordInput.focus();
});

passwordInput.addEventListener("input", () => {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(checkPassword, 180);
});

async function checkPassword() {
  const password = passwordInput.value;
  if (requestController) requestController.abort();

  if (!password) {
    renderEmpty();
    return;
  }

  requestController = new AbortController();
  try {
    const response = await fetch("/api/check", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({password}),
      signal: requestController.signal
    });
    if (!response.ok) throw new Error("Unable to analyse this password.");
    renderResult(await response.json());
  } catch (error) {
    if (error.name !== "AbortError") feedback.textContent = "Could not analyse the password. Please try again.";
  }
}

function renderResult(result) {
  const classes = ["neutral", "weak", "fair", "good", "strong"];
  strengthLabel.textContent = result.label;
  strengthLabel.className = `strength-label ${result.color}`;
  meterFill.className = result.color;
  const percentage = result.score === 0 ? 0 : Math.max(12, (result.score / 6) * 100);
  meterFill.style.width = `${percentage}%`;
  meter.setAttribute("aria-valuenow", result.score);
  feedback.textContent = result.feedback;

  const passed = result.checks.filter(item => item.passed).length;
  checkCount.textContent = `${passed} / ${result.checks.length} passed`;
  checksContainer.innerHTML = result.checks.map(item => `
    <div class="check-row ${item.passed ? "passed" : ""}">
      <span class="check-icon">${item.passed ? "✓" : "○"}</span>
      <span>${escapeHtml(item.label)}</span>
    </div>`).join("");
}

function renderEmpty() {
  strengthLabel.textContent = "Not entered";
  strengthLabel.className = "strength-label neutral";
  meterFill.className = "";
  meterFill.style.width = "0";
  meter.setAttribute("aria-valuenow", "0");
  feedback.textContent = "Enter a password to see your security analysis.";
  checkCount.textContent = "0 / 5 passed";
  checksContainer.querySelectorAll(".check-row").forEach(row => {
    row.classList.remove("passed");
    row.querySelector(".check-icon").textContent = "○";
  });
}

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, char => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[char]));
}
