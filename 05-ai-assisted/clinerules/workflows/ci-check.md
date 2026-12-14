# Local CI Check

## Step 1: Run Playwright
cd 02-automation/playwright && pytest -v

## Step 2: Run Newman
newman run 02-automation/postman/collection.json -e 02-automation/postman/environment.json

## Step 3: Report
Si todo pasa, listo para push. Si algo falla, reportar y parar.
