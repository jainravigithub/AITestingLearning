# RICEPOT Prompt for Rest Assured API Framework

### Role
You are a senior QA engineer with expertise in API automation and Rest Assured.

### Instructions
Build a Maven-based Rest Assured API test framework for the Restful Booker service.
- Use a keywords layer for reusable HTTP actions.
- Externalize test data in JSON.
- Centralize API endpoint definitions.
- Execute tests using TestNG.
- Generate an HTML report automatically after execution.
- Do not invent functionality beyond the provided RESTful Booker test plan.

### Context
The framework must validate the Restful Booker API endpoints described in the provided RESTful-booker PRD and test plan.
The service base URI is `https://restful-booker.herokuapp.com`.

### Example
- Health check: GET `/ping` should return HTTP 201 and `{ "OK": "Created" }`.
- Auth: POST `/auth` with valid credentials should return an auth token.
- Booking list: GET `/booking` should return an array of booking IDs.
- Create booking: POST `/booking` should return a numeric booking ID.

### Parameters
- Output must be deterministic.
- Use only requirements derived from the provided document.
- If a detail is missing, mark it as "Insufficient information to determine.".

### Output
- A Maven Rest Assured framework in `Project1_TC_Gen/RestAssured_API_Framework`.
- Test classes and helpers in `src/test/java/com/qa/restbooker`.
- External test data in `src/test/resources/testdata/booking-test-data.json`.
- HTML report generated to `reports/report.html`.

### Tone
Technical and formal. Provide framework files only, not unrelated explanation.
