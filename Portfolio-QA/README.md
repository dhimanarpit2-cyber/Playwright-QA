# Portfolio-QA

Playwright tests for the contact form on [Arpit Dhiman's portfolio](https://portfolio-sepia-one-6j5rl6ugp7.vercel.app/).

The suite uses Python, pytest, and the Playwright sync API with a page object for the contact form. Each test opens the site in Chromium, fills or submits the form, and checks the success or validation message.

## What is covered

| Test | What it checks |
| --- | --- |
| `test_contactform` | A complete form submits and shows the success message. |
| `test_empty_contactform` | An empty submit shows required-field errors and no success message. |
| `test_invalid_name_contactform` | A one-character name is rejected. |
| `test_invalid_email_contactform` | A malformed email is rejected. |
| `test_empty_message_contactform` | A blank message is rejected when the other fields are filled. |

## Project layout

```
Portfolio-QA/
├── conftest.py                 # Browser fixture (Chromium, headed)
├── pages/
│   └── contact_page.py         # Contact form locators and actions
└── tests/
    └── test_contactform.py     # Contact form scenarios
```

`conftest.py` starts Playwright, launches Chromium with `headless=False` and a short slow-motion delay, and closes the browser after each test.

`ContactPage` holds the site URL, the expected page title, form locators, and the fill/submit actions used by the tests.

## Prerequisites

- Python 3.10 or newer
- pip

## Setup

From this folder:

```bash
pip install pytest playwright
playwright install chromium
```

## Run the tests

```bash
pytest
```

Run a single scenario:

```bash
pytest tests/test_contactform.py::test_contactform
```

Chromium opens on screen for each test. A passing valid-submission test confirms the page title and the text `Thanks! Your message was sent successfully.`

To run headless locally (same mode as CI):

```bash
HEADLESS=true pytest
```

On PowerShell:

```powershell
$env:HEADLESS="true"; pytest
```

## CI/CD (GitHub Actions)

The workflow at [playwright.yml](../.github/workflows/playwright.yml) runs this suite on `ubuntu-latest` with headless Chromium:

- Automatically on `push` and `pull_request` to `main` when files under `Portfolio-QA/` or the workflow file change
- Manually anytime via **Actions → Portfolio-QA Playwright Tests → Run workflow**

Test results (`junit.xml`) and full-page screenshots for any failed tests are uploaded as the `playwright-test-results` artifact for 14 days.
