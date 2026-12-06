"""Shared Pytest setup: browser creation, cleanup, and screenshot evidence."""

from pathlib import Path
from uuid import uuid4
import base64
import os
import re
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

PROJECT_ROOT = Path(__file__).resolve().parent


def pytest_addoption(parser):
    parser.addoption("--browser", default="chrome", choices=("chrome", "firefox"), help="Browser for UI tests")
    parser.addoption("--headless", action="store_true", help="Run without showing browser windows")
    parser.addoption("--screenshot-delay", default=1.2, type=float, help="Seconds to let the screen settle before evidence capture")


@pytest.fixture
def driver(request):
    """Give each test a fresh browser, then close it after the test finishes."""
    browser = request.config.getoption("--browser")
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1440,900")
        # Optional paths help on computers where Selenium Manager cannot download Chrome.
        if os.getenv("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        # Public SauceDemo credentials can trigger Chrome's leaked-password dialog.
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        if request.config.getoption("--headless"):
            options.add_argument("--headless=new")
        driver_path = os.getenv("CHROMEDRIVER_PATH")
        service = ChromeService(executable_path=driver_path) if driver_path else ChromeService()
        instance = webdriver.Chrome(service=service, options=options)
    else:
        options = FirefoxOptions()
        if request.config.getoption("--headless"):
            options.add_argument("-headless")
        instance = webdriver.Firefox(options=options)
    instance.set_page_load_timeout(30)
    if not request.config.getoption("--headless"):
        instance.maximize_window()
    yield instance  # The test runs here; teardown continues when it returns.
    instance.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save the browser screen after each test's PASS or FAIL result."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return
    browser = item.funcargs.get("driver")
    if browser is None:
        return
    folder = PROJECT_ROOT / "screenshots"
    folder.mkdir(exist_ok=True)
    # Match the screenshot filename to the ID in the test-case CSV.
    case = re.search(r"TC[-_][A-Z]+[-_]\d+", item.nodeid)
    safe_name = case.group().replace("_", "-") if case else re.sub(r"[^A-Za-z0-9_-]", "_", item.nodeid)[:100]
    status = "PASS" if report.passed else "FAIL"
    worker = getattr(item.config, "workerinput", {}).get("workerid", "main")
    screenshot = folder / f"{safe_name}_{status}_{worker}_{uuid4().hex[:8]}.png"
    try:
        # A timeout must not prevent a failure screenshot from being captured.
        try:
            WebDriverWait(browser, 5).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
        except TimeoutException:
            report.sections.append(("screenshot note", "Page load did not finish before evidence capture"))
        # This configurable pause improves evidence only; assertions use explicit waits.
        time.sleep(max(0, item.config.getoption("--screenshot-delay")))
        png = browser.get_screenshot_as_png()
        screenshot.write_bytes(png)
        report.sections.append(("screen evidence", f"{screenshot} | {browser.current_url}"))
        if item.config.pluginmanager.hasplugin("html"):
            # Embed the same image in the self-contained HTML report.
            import pytest_html
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(base64.b64encode(png).decode("ascii"), name=f"{safe_name} {status}"))
            report.extras = extras
    except Exception as exc:
        report.sections.append(("screenshot error", str(exc)))


def pytest_sessionstart(session):
    (PROJECT_ROOT / "reports").mkdir(exist_ok=True)
