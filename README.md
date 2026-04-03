# AI-Powered Support Ticket Triage

A small full-stack application that analyzes support tickets using local heuristic / NLP-style rules, stores analyzed tickets in a SQLite database, and displays results in a simple frontend UI.

This project was built as part of a full-stack software engineering assignment. No external AI or LLM APIs were used.

---

## Features

- Submit a support ticket through a frontend UI
- Analyze ticket text using local keyword-based classification
- Assign ticket category:
  - Billing
  - Technical
  - Account
  - Feature Request
  - Other
- Assign priority:
  - P0 (critical)
  - P1 (high)
  - P2 (medium)
  - P3 (low)
- Detect urgency keywords
- Extract matched keywords and signals
- Generate a confidence score based on rule matches
- Persist analyzed tickets in a SQLite database
- View previously analyzed tickets in the UI
- Run the full application locally with Docker Compose
- Includes unit tests for classification, priority logic, and basic route validation

---

## Tech Stack

### Backend
- Python
- Flask
- Flask-SQLAlchemy
- Flask-CORS
- SQLite

### Frontend
- HTML
- CSS
- JavaScript

### Tooling
- Docker
- Docker Compose
- pytest

---

## Project Structure

```text
support-ticket-triage/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── analyzer.py
│   │   ├── config.py
│   │   ├── models.py
│   │   └── routes.py
│   ├── tests/
│   │   ├── test_analyzer.py
│   │   └── test_routes.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── app.js
│   ├── index.html
│   ├── style.css
│   ├── Dockerfile
│   └── nginx.conf
├── docker-compose.yml
└── README.md
````

---

## How It Works

### Backend Flow

1. The frontend sends a ticket message to `POST /tickets/analyze`
2. The backend validates the input
3. The analyzer applies local keyword-based rules
4. The backend assigns:

   * category
   * priority
   * urgency flag
   * keywords
   * signals
   * confidence score
5. The analyzed ticket is saved in SQLite
6. The frontend fetches previous tickets from `GET /tickets`

### Classification Logic

The analyzer uses config-driven keyword rules to classify tickets.

Examples:

* **Billing**: payment, refund, charged, invoice, subscription
* **Technical**: error, bug, crash, down, failed
* **Account**: login, password, locked, reset, access
* **Feature Request**: feature, request, enhancement, improve
* **Other**: fallback if no strong category match exists

### Priority Logic

Priority is determined using a simple score-based heuristic:

* category relevance adds score
* urgency keywords increase score
* severity keywords increase score
* custom escalation rules may increase score further

### Confidence Score

Confidence is based on how many meaningful keywords and signals were matched.
It is intentionally simple and explainable rather than probabilistic or model-based.

---

## Custom Rule

This project includes a **custom security escalation rule**.

If a ticket contains security-related terms such as:

* security
* breach
* hacked
* unauthorized
* compromised
* stolen

then the ticket receives special handling:

* a security escalation signal is added
* the priority is increased
* if no clear category exists, it is pushed toward **Account** handling

### Rationale

Security-related tickets are often more sensitive than general support requests, so it made sense to add an escalation rule to reflect that risk even in a small heuristic system.

Example:
`My account was hacked and this is urgent`

This custom rule is demonstrated in the application behavior and in the demo video.

---

## API Endpoints

### `GET /health`

Returns backend health status.

Example response:

```json
{
  "status": "ok"
}
```

### `POST /tickets/analyze`

Analyzes a support ticket and saves it to the database.

Example request:

```json
{
  "message": "I was charged twice and need a refund ASAP"
}
```

Example response:

```json
{
  "id": 1,
  "message": "I was charged twice and need a refund ASAP",
  "category": "Billing",
  "priority": "P1",
  "urgency": true,
  "confidence": 0.75,
  "keywords": ["asap", "charge", "charged", "refund"],
  "signals": [
    "billing_keyword:charged",
    "billing_keyword:charge",
    "billing_keyword:refund",
    "urgency_keyword:asap"
  ],
  "created_at": "2026-04-03T03:04:31.168844"
}
```

### `GET /tickets`

Returns previously analyzed tickets in latest-first order.

---

## Setup Instructions

## Run with Docker

From the project root folder, run:

```bash
docker compose up --build
```

Once the containers are running, open:

* Frontend: `http://localhost:8080`
* Backend health check: `http://localhost:5000/health`

---

## How to Use

1. Open the frontend at `http://localhost:8080`
2. Enter a support ticket message in the text area
3. Click **Analyze Ticket**
4. View the result panel for:

   * category
   * priority
   * urgency
   * confidence
   * keywords
   * signals
5. View previously analyzed tickets in the lower section

---

## Run Backend Locally Without Docker

Open a terminal in `backend/` and install dependencies:

```bash
py -m pip install -r requirements.txt
```

Run the backend:

```bash
py run.py
```

Backend runs at:

`http://127.0.0.1:5000`

---

## Run Frontend Locally Without Docker

Open `frontend/index.html` in a browser.

Note: when running locally without Docker, CORS must be enabled on the backend. This project already enables CORS in Flask.

---

## Validation and Error Handling

The backend includes basic validation for:

* missing JSON body
* non-string message
* empty message
* overly long message

The frontend includes:

* loading state
* error display
* result rendering
* previous ticket list rendering

---

## Testing

Unit tests were written for:

* billing classification
* technical priority escalation
* account classification
* feature request classification
* custom security rule
* health route
* empty input validation

Run tests from `backend/`:

```bash
py -m pytest
```

### Test Result

Current result:

```text
7 passed
```

---

## Design Decisions

### Why this data model?

A single `Ticket` model was enough for the assignment because each submitted ticket already contains both the raw input and the analyzed output. This kept the persistence layer simple and easy to query.

### Why this API structure?

The API structure was kept minimal:

* `POST /tickets/analyze` for analysis and persistence
* `GET /tickets` for listing previous results
* `GET /health` for quick health verification

This was enough to satisfy the assignment while keeping the interface clear and focused.

### Why this classification approach?

A config-driven keyword approach was chosen because:

* external AI APIs were not allowed
* the assignment explicitly allowed local heuristic logic
* the logic stays explainable and easy to test
* keyword rules are easy to extend later

---

## Reflection

This project was designed with simplicity, correctness, and explainability in mind.

One of the main design decisions was to use Flask with SQLite and a plain HTML/CSS/JavaScript frontend. Since the assignment emphasized correctness and code quality over UI polish, I chose a lightweight stack that I could implement clearly and reason about well.

A major trade-off was using keyword-based classification instead of a more advanced NLP pipeline. This makes the system easy to understand and test, but also means the logic is limited. It can miss context, misunderstand phrasing, and does not generalize like a trained model would.

For the data model, I chose a single ticket table because each request only needed one stored unit of information: the original message and its analysis result. This was simpler than splitting analysis into multiple related tables and was sufficient for the current scope.

For the API design, I kept the structure small and direct. One endpoint performs analysis and persistence, while another returns recent tickets. This matched the assignment requirements without overengineering the backend.

The custom security escalation rule was added because security-related issues often need faster attention than general support tickets. Even in a heuristic-based system, it felt useful to reflect that through stronger priority handling.

If I had more time, I would improve:

* better keyword normalization and deduplication
* more robust confidence scoring
* better formatting of timestamps in the UI
* filtering or searching in the previous tickets list
* stronger frontend styling and UX polish
* more complete API and integration tests
* database persistence via Docker volume mounting
* a more advanced local NLP pipeline using lightweight preprocessing or scoring logic

Overall, the project prioritizes reliability, readability, and clear behavior over complexity.

---

## Limitations

* Classification is rule-based and may miss nuanced phrasing
* Confidence score is heuristic, not model-based
* Keyword matching is simple substring matching
* UI is intentionally minimal
* SQLite is sufficient for local assignment use, but not ideal for larger production-scale workloads

---

## Submission Checklist

* [x] Full-stack app
* [x] Backend REST API
* [x] Database persistence
* [x] Frontend UI
* [x] Local AI-style heuristic logic
* [x] Custom classification/prioritization rule
* [x] Unit tests
* [x] Docker setup
* [x] README with architecture, design notes, and reflection