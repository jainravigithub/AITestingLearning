# Rest Assured API Framework for Restful Booker

This project contains a Rest Assured-based API automation framework for the Restful Booker service.

## Structure
- `pom.xml` — Maven project definition and dependencies.
- `src/test/java/com/qa/restbooker` — framework classes, keywords, tests, and report listener.
- `src/test/resources/testdata` — externalized test data for deterministic case execution.
- `testng.xml` — TestNG suite file.
- `reports/report.html` — generated HTML report after test execution.

## How to run
1. Open a terminal in this folder.
2. Run:
   ```bash
   mvn clean test
   ```
3. Open `reports/report.html` after execution.

## Notes
- The framework uses a keywords layer (`ApiKeywords`) for reusable API actions.
- Test data is externalized in JSON under `src/test/resources/testdata/`.
- Endpoints are centralized in `ApiEndpoints`.
- HTML reports are generated via ExtentReports through `TestListener`.
