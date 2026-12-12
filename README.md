# Module 3 REST APIs Python FastAPI track
Choose this track OR Java Spring Boot. The Module 2 React frontend connects in Phase 2.

## Setup and run
Use Python 3.10 or later. Recommended classroom version: Python 3.11 or 3.12.
Open the extracted folder containing requirements.txt. Create an isolated environment:

macOS or Linux:
```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --port 8080
```
Windows PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --port 8080
```
If activation is restricted, use .venv\Scripts\python.exe directly for the pip, uvicorn,
and pytest commands; no execution-policy change is required.
Internet is needed to install dependencies. The requirements use compatible version ranges;
instructors can distribute a pinned freeze from a verified classroom environment.
Visit http://localhost:8080/api/hello. Stop with Ctrl+C and restart after edits.
Activate the environment in a second terminal, then run automated tests:

```sh
python -m pytest -v
```

## Files to edit
- app/main.py: TODO 1–5, greeting, route decorators, store calls, status 201.
- tests/test_store.py: two unit test templates, using IdeaStore directly.
- tests/test_api.py: POST API test using TestClient and a fresh app per test.
- SUBMISSION.md: evidence and reflection.
app/models.py supplies Pydantic models; app/store.py supplies temporary storage.
Python model type annotations tell FastAPI to read and validate the JSON body.
The supplied exception handler makes invalid JSON/input return 400 in both tracks.

## Shared Phase 1 assignment
1. Personalize GET /api/hello; keep its message key.
2. Complete GET /api/ideas: 200 with a JSON array, initially two seed ideas.
3. Complete POST /api/ideas: receive title/category JSON, store an idea, return 201 with id/title/category.
4. Verify blank fields and malformed JSON return 400 and do not change the list.
5. Complete two unit test TODOs: stored title/category and distinct ids for two new ideas.
6. Complete the POST API test TODO. Remove every required skip/disabled annotation and placeholder failure.
7. Import postman/Module3_Phase1.postman_collection.json into Postman and run requests 1–7 in order.
8. Restart the server and confirm GET returns only the two seed ideas again.
9. Complete SUBMISSION.md and submit your chosen project with evidence. Do one backend track only.

## Postman instructions
Import the collection JSON via Import > Files. Open the collection's Variables tab:
baseUrl is http://localhost:8080 for both tracks. Send requests in numbered order or use
Collection Runner. For a POST request inspect Body > raw > JSON and the Content-Type header.
Inspect the status, JSON response, and Test Results. The collection has assertions for valid
creation and unchanged data after invalid requests. These tests check a running API;
they do not replace unit tests. Do not send other POST requests between steps 4 and 7.
Restart behavior is a separate manual check. Expected errors are 400, regardless of track.

## Test expectations
The supplied seed-store unit test and greeting API test are complete examples.
The two unit test templates and one POST API test template are intentionally disabled/skipped.
The initial suite can pass while skipping work. Your final suite must have all required tests
enabled and passing. Unit tests construct IdeaStore directly; API tests exercise HTTP routing
and JSON through an in-process client. No live server is required for automated tests.

## Input and response contract
Request: {"title":"Start a robotics club","category":"clubs"}
Response after a fresh start: {"id":3,"title":"Start a robotics club","category":"clubs"}
Title and category must be nonblank; maximum lengths are 80 and 30 respectively.
The server assigns ids. A GET returns an array. No custom error body is required.
Missing mappings/decorators return 404; mapped placeholder handlers return 501.

## Troubleshooting
Connection refused: start the server and check baseUrl. 404: check route mapping and restart.
501: replace the handler placeholder. 405: check the method. 415: select JSON and its content type.
Java blank input accepted: check @Valid. Port busy: stop the other server; run only one track at a time.
If using a different port, change Postman's baseUrl and all other request URLs.
Python's usual validation status is 422; the supplied handler deliberately maps it to 400
for the shared classroom contract. Do not remove that handler.

## Scope and later phases
Phase 1: one API track, Postman checks, unit tests, an API test, and evidence.
Phase 2: connect the Module 2 React frontend using fetch; handle loading/errors and scoped CORS.
Phase 3: persistence and more operations. Memory data resets when the server restarts.
Suggested effort: 90–120 minutes after setup. Instructor supplies due date and collaboration policy.

## Official references
https://fastapi.tiangolo.com/tutorial/body/
https://fastapi.tiangolo.com/tutorial/testing/
https://fastapi.tiangolo.com/tutorial/body-fields/

## Phase 2 frontend setup and run
From the `frontend` folder:

```sh
npm install
npm run dev -- --port 5173 --strictPort
```

Frontend runs at: http://localhost:5173

Keep two terminals open — one for the backend at http://localhost:8080 and one for the frontend at http://localhost:5173.

## GET and POST behavior
**GET /api/ideas** — returns a list of all ideas stored in memory.

**POST /api/ideas** — creates a new idea. Send a JSON body with a title and category. Returns the created idea with an id. Title cannot be empty or spaces only.

## Frontend test and build commands
From the `frontend` folder:

Run validation tests:
```sh
node --test tests/validation.test.mjs
```

Build for production:
```sh
npm run build
```

## Storage
Ideas are saved in a SQLite database file. Added ideas will remain after the backend server is restarted.

## Docker setup and run
From the project root folder containing Dockerfile and compose.yaml:

Build and start the API:
```sh
docker compose up -d --build
```

Check that the API is running:
```sh
docker compose ps
```

View logs:
```sh
docker compose logs api
```

Stop the API:
```sh
docker compose down
```

API runs at: http://localhost:8080

## Run tests
With your project environment activated, from the project root:
```sh
python -m pytest -v
```

## Docker questions

**What is a Docker image?**
A Docker image is a snapshot of everything needed to run an application, including the code, dependencies, and configuration. It is built from the Dockerfile and used to create containers.

**What is a Docker container?**
A Docker container is a running instance of a Docker image. It runs the application in an isolated environment separate from the rest of the computer.

**Why did your POST data disappear after replacing the container?**
Because the application stores ideas in memory. When the container is stopped and replaced, the application process restarts and all memory is cleared. Only the two seed ideas come back because they are hardcoded in the application.

## SQLite database

**Local database path:** `ideas.db` in the project root folder (created automatically on first run).

**Docker database path:** `/app/data/ideas.db` inside the container, stored in the `ideas-data` Docker volume.

**Ideas table columns:** `id` (integer, primary key), `title` (text, not blank), `category` (text, not blank).

**Which code creates the table:** `IdeaStore._setup()` in `app/store.py` reads `app/schema.sql` and runs `CREATE TABLE IF NOT EXISTS` at startup.

**Which YAML setting preserves the database file:** The `volumes` section in `compose.yaml` mounts the named volume `ideas-data` at `/app/data` inside the container. As long as you do not run `docker compose down -v`, that volume and the database file inside it are kept between container replacements.

**Why data disappeared in Assignment 1 but survives now:** In Assignment 1 ideas were stored only in memory. When the container stopped, the process ended and all memory was lost. Now ideas are written to a SQLite file on the Docker volume. The volume lives outside the container, so stopping and replacing the container does not delete the file.

## Campus Idea Board: Production-Ready Application

### Description
A full-stack app where students add and view campus ideas. React shows the form and the list, FastAPI provides the API, and SQLite stores the ideas.

### Technologies
Python FastAPI, Pydantic, SQLite, React (Vite), Docker and Docker Compose, pytest, Postman.

### How to run
Backend with Docker:
```sh
git clone https://github.com/JosephA190/module3-rest-api
cd module3-rest-api
docker compose up -d --build
docker compose ps
```
The API runs at http://localhost:8080. Stop it with `docker compose down` (do not use `-v`, it deletes the database volume).

Frontend, from the `frontend` folder:
```sh
npm install
npm run dev -- --port 5173 --strictPort
```
Open http://localhost:5173. The React app talks to the Docker backend at http://localhost:8080.

### API endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/hello | Welcome message |
| GET | /api/ideas | Retrieve all ideas |
| POST | /api/ideas | Create an idea (title and category) |

### How to test
Backend, from the project root with the environment activated (14 tests):
```sh
python -m pytest -v
```
Frontend, from the `frontend` folder (7 tests):
```sh
node --test tests/validation.test.mjs
```
Every backend test uses its own temporary database file, so `ideas.db` is never touched.

### Security and error handling
- Input validation: the backend (Pydantic) rejects blank or spaces-only values, a title over 80 characters and a category over 30 characters with 400. The React form checks the same rules before sending.
- Safe SQL: every query in `app/store.py` uses `?` parameters. A test saves `x'); DROP TABLE ideas; --` as plain text.
- Configuration: `DB_PATH` and `ALLOWED_ORIGIN` are environment variables. Copy `.env.example` to `.env` to change them. `.env` is in `.gitignore` and `.dockerignore`, so it is never uploaded. The project has no passwords or API keys.
- CORS: only the frontend origin (http://localhost:5173) can call the API, and only with GET and POST.
- HTTP status codes: 201 for a created idea, 200 for reads, 400 for invalid input, 500 for a database failure.
- Backend errors: if SQLite fails, the server logs the real error and sends only `{"message": "Database error"}`, so no stack trace is exposed.
- React messages: a green success message after saving, a red message for invalid input or a server error, "Cannot reach the server" when the backend is stopped, and a Retry button when the list cannot load.

### Docker and persistence
The database file is `/app/data/ideas.db` inside the container, stored in the `ideas-data` volume. Ideas stay after `docker compose down` and `docker compose up -d`.

### Screenshots
See `screenshots/exam/`.
