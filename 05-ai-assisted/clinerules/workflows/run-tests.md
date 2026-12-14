# Run QA Tests

## Step 1: Run Playwright E2E tests
cd 02-automation/playwright && pytest -v
Si fallan, reportar errores y parar.

## Step 2: Run Newman API tests
newman run 02-automation/postman/collection.json -e 02-automation/postman/environment.json
Si fallan, reportar y parar.

## Step 3: Report summary
Reportar qué pasó, qué falló, y el estado final.
