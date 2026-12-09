# ToolShop QA Automation Framework

Automated end-to-end UI and REST API test suite built with **Python**, **Pytest**, and **Playwright** against [Practice Software Testing (ToolShop)](https://practicesoftwaretesting.com).

## Architecture
- **`pages/`**: Page Object Model (POM) classes encapsulating resilient, user-facing locators (`get_by_role`, `get_by_placeholder`, `data-test`) and UI interactions.
- **`tests/api/`**: Fast HTTP REST API tests validating status codes and JSON payloads using `requests`.
- **`tests/ui/`**: End-to-end browser tests verifying user workflows and monitoring for uncaught console/page errors.
- **`.github/workflows/ci.yml`**: GitHub Actions CI pipeline running tests automatically on every push and uploading HTML reports.

## Local Setup & Execution
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest