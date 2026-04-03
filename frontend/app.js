const API_BASE_URL = "http://localhost:5000";

const ticketMessageInput = document.getElementById("ticketMessage");
const submitBtn = document.getElementById("submitBtn");
const loadingMessage = document.getElementById("loadingMessage");
const errorMessage = document.getElementById("errorMessage");
const resultPanel = document.getElementById("resultPanel");
const ticketsList = document.getElementById("ticketsList");

function showLoading(show) {
  if (show) {
    loadingMessage.classList.remove("hidden");
  } else {
    loadingMessage.classList.add("hidden");
  }
}

function showError(message) {
  if (message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
  } else {
    errorMessage.textContent = "";
    errorMessage.classList.add("hidden");
  }
}

function renderResult(ticket) {
  resultPanel.innerHTML = `
    <div class="result-grid">
      <p><span class="label">Message:</span> ${ticket.message}</p>
      <p><span class="label">Category:</span> ${ticket.category}</p>
      <p><span class="label">Priority:</span> ${ticket.priority}</p>
      <p><span class="label">Urgency:</span> ${ticket.urgency ? "Yes" : "No"}</p>
      <p><span class="label">Confidence:</span> ${ticket.confidence}</p>
      <p><span class="label">Keywords:</span> ${ticket.keywords.join(", ") || "None"}</p>
      <p><span class="label">Signals:</span> ${ticket.signals.join(", ") || "None"}</p>
    </div>
  `;
}

function renderTickets(tickets) {
  if (!tickets.length) {
    ticketsList.innerHTML = "<p>No tickets analyzed yet.</p>";
    return;
  }

  ticketsList.innerHTML = tickets.map(ticket => `
    <div class="ticket-item">
      <p><span class="label">Message:</span> ${ticket.message}</p>
      <p><span class="label">Category:</span> ${ticket.category}</p>
      <p><span class="label">Priority:</span> ${ticket.priority}</p>
      <p><span class="label">Urgency:</span> ${ticket.urgency ? "Yes" : "No"}</p>
      <p><span class="label">Confidence:</span> ${ticket.confidence}</p>
      <p><span class="label">Keywords:</span> ${ticket.keywords.join(", ") || "None"}</p>
      <p><span class="label">Created At:</span> ${ticket.created_at}</p>
    </div>
  `).join("");
}

async function loadTickets() {
  try {
    const response = await fetch(`${API_BASE_URL}/tickets`);
    if (!response.ok) {
      throw new Error("Failed to load tickets");
    }

    const tickets = await response.json();
    renderTickets(tickets);
  } catch (error) {
    ticketsList.innerHTML = `<p class="error">${error.message}</p>`;
  }
}

async function analyzeTicket() {
  const message = ticketMessageInput.value.trim();

  if (!message) {
    showError("Please enter a support ticket message.");
    return;
  }

  showError("");
  showLoading(true);

  try {
    const response = await fetch(`${API_BASE_URL}/tickets/analyze`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Something went wrong");
    }

    renderResult(data);
    ticketMessageInput.value = "";
    await loadTickets();
  } catch (error) {
    showError(error.message);
  } finally {
    showLoading(false);
  }
}

submitBtn.addEventListener("click", analyzeTicket);

loadTickets();