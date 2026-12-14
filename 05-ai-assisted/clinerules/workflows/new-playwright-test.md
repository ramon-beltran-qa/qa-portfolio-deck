# New Playwright Test from Test Case

## Step 1: Read the test case
Preguntar el ID del test case (TC-XX) o pedir que se pegue el contenido.

## Step 2: Generate test
Usar el skill qa-playwright-py-writer para generar el test con:
- the `page` fixture and the page objects in pages/
- one test per TC, docstring with TC-XX / REQ-XX
- expect() de playwright.sync_api

## Step 3: Save
Guardar en 02-automation/playwright/tests/test_[feature].py
