import os
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page(request):
    is_ci = os.getenv("CI", "").lower() in ("1", "true", "yes")
    headless_env = os.getenv("HEADLESS")
    headless = (
        is_ci
        if headless_env is None
        else headless_env.lower() in ("1", "true", "yes")
    )
    slow_mo = 0 if headless else 50

    # Start Playwright
    with sync_playwright() as p:

        # Launch the browser
        browser = p.chromium.launch(headless=headless, slow_mo=slow_mo)

        # Open a new browser tab
        page = browser.new_page()

        # Give the page to the test
        yield page

        # Save a screenshot on test failure for easier CI debugging
        rep_call = getattr(request.node, "rep_call", None)
        if rep_call and rep_call.failed:
            screenshots_dir = Path("test-results")
            screenshots_dir.mkdir(exist_ok=True)
            page.screenshot(
                path=str(screenshots_dir / f"{request.node.name}.png"),
                full_page=True,
            )

        # Close the browser after the test
        browser.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
