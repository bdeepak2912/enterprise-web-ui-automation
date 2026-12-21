# Enterprise Web UI Automation Framework
Python + synchronous Playwright + Behave + POM + Allure + SQLite.

## Setup
Requires Python 3.11+ and network access to SauceDemo.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
```

## Run
```bash
python -m behave
python -m behave features/login.feature
python -m behave --tags=@checkout
python -m behave -D headless=false
python -m behave -D headless=true -D browser=firefox
python -m behave -D browser=webkit
```
Browser and headless options override config.ini through Behave userdata.

## Self-tests (fast, no SauceDemo access required)
In addition to the live BDD suite above, `tests/` holds a pytest-based
self-test suite for the framework's own code:
```bash
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python -m pytest tests -v
```
- `tests/unit/` exercises `utils/config.py`, `utils/data.py` and
  `utils/history.py` directly (config parsing, JSON/Excel reading,
  credential resolution, SQLite history writes) with no browser and no
  network.
- `tests/integration/` drives the real `pages/*.py` Page Objects with a
  genuine headless Chromium instance against a small local HTML replica of
  the site under `tests/integration/mock_site/` (served in-process on
  `127.0.0.1`), mirroring every scenario in `features/*.feature`. This
  catches a POM or BasePage regression without depending on SauceDemo being
  reachable, so it is cheap to run on every commit; CI runs it as a gate
  before the slower live-site job.

## Allure
Install the separate Allure CLI (and Java where required). Run `allure serve allure-results` or `allure generate allure-results -o allure-report --clean`.

## Data and history
Demo usernames in test_data/users.json; public SauceDemo demo password defaults to `secret_sauce` (override using SAUCE_PASSWORD). Override standard username with SAUCE_USERNAME. Do not commit real secrets. Checkout details are in test_data/checkout.xlsx. SQLite records are in artifacts/history.sqlite3.

## Execution lifecycle
before_all loads configuration and launches a browser. before_scenario opens an isolated browser context and SauceDemo login page. Steps call POM actions and perform assertions. after_scenario captures failures, attaches screenshots, writes SQLite history, and closes the context. after_all closes the browser.

## Troubleshooting
- Missing browser executable: run `python -m playwright install --with-deps chromium` on Linux or `python -m playwright install chromium` elsewhere.
- `allure: command not found`: install the Allure CLI separately; the Python package only writes results.
- Timeout: check SauceDemo connectivity and raise timeout_ms in config.ini.
- Headed execution on CI: use headless=true; a display server is required for headed Linux runs.
- Wrong login: use SauceDemo demo credentials; avoid `locked_out_user` for successful flows.
- Screenshots: check artifacts/screenshots and allure-results after failures.
- Existing Allure data: delete allure-results before a fresh run to avoid merged history.

## OOP design
BasePage is an abstract base class (ABC); child pages inherit reusable interactions. Page attributes encapsulate Playwright access. BrowserManager manages session lifecycle. HistoryRepository encapsulates database writes. Assertions stay in steps.
