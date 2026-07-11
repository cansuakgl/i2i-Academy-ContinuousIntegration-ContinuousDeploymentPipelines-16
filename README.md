### Python CI/CD

This project contains a simple Python phone number validation function, one `pytest` unit test, one headless Selenium UI test, and a GitHub Actions workflow that runs on every push.

#### Project Structure

- `src/app.py`: phone number validation function
- `tests/test_app.py`: unit test with valid and invalid examples
- `tests/test_ui.py`: headless Selenium test against SauceDemo
- `.github/workflows/ci-cd.yml`: CI pipeline configuration

#### Run Locally

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest tests -v
```


