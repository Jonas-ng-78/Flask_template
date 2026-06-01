# Flask Starter Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a smallest-useful Flask starter template with one rendered home page, static styling, `.env` support, basic test coverage, and setup documentation.

**Architecture:** Use a single-module Flask application in `app.py` to keep the starter easy to understand. Render one Jinja template for `/`, load environment variables with `python-dotenv`, and keep the rest of the structure limited to one stylesheet, one test file, and a short setup guide.

**Tech Stack:** Python, Flask, python-dotenv, pytest

---

## File Structure

- Create: `C:\Users\02016258\Documents\Flask_template\requirements.txt`
- Create: `C:\Users\02016258\Documents\Flask_template\app.py`
- Create: `C:\Users\02016258\Documents\Flask_template\templates\index.html`
- Create: `C:\Users\02016258\Documents\Flask_template\static\style.css`
- Create: `C:\Users\02016258\Documents\Flask_template\.env.example`
- Create: `C:\Users\02016258\Documents\Flask_template\README.md`
- Create: `C:\Users\02016258\Documents\Flask_template\tests\test_app.py`

## Responsibility Map

- `requirements.txt`: declares the minimal runtime and test dependencies.
- `app.py`: loads `.env`, creates the Flask app, defines `/`, and starts the dev server.
- `templates/index.html`: renders the starter welcome page.
- `static/style.css`: provides basic page styling.
- `.env.example`: documents expected local environment variables.
- `README.md`: explains setup and local execution.
- `tests/test_app.py`: verifies the home route returns `200` and expected content.

### Task 1: Create Dependency Manifest And Failing Home Test

**Files:**
- Create: `C:\Users\02016258\Documents\Flask_template\requirements.txt`
- Create: `C:\Users\02016258\Documents\Flask_template\tests\test_app.py`

- [ ] **Step 1: Create the dependency manifest**

```text
Flask==3.1.1
python-dotenv==1.1.1
pytest==8.4.0
```

- [ ] **Step 2: Write the failing test for the starter page**

```python
from app import app


def test_home_page_renders_welcome_message():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Flask Starter Template" in response.data
```

- [ ] **Step 3: Run the test to verify it fails for the expected reason**

Run: `python -m pytest tests/test_app.py -v`

Expected: `FAIL` or collection error because `app.py` does not exist yet or the Flask app is not implemented yet.

- [ ] **Step 4: Commit the red test setup**

```bash
git add requirements.txt tests/test_app.py
git commit -m "test: add failing starter homepage test"
```

### Task 2: Implement The Minimal Flask App To Satisfy The Test

**Files:**
- Create: `C:\Users\02016258\Documents\Flask_template\app.py`
- Create: `C:\Users\02016258\Documents\Flask_template\templates\index.html`

- [ ] **Step 1: Implement the smallest Flask app with `.env` loading and one route**

```python
import os

from dotenv import load_dotenv
from flask import Flask, render_template


load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-me")


@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "1") == "1",
    )
```

- [ ] **Step 2: Create the template that satisfies the test**

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Flask Starter Template</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
  </head>
  <body>
    <main class="container">
      <h1>Flask Starter Template</h1>
      <p>A minimal Flask project with templates, static assets, and local environment support.</p>
    </main>
  </body>
</html>
```

- [ ] **Step 3: Run the test to verify the implementation passes**

Run: `python -m pytest tests/test_app.py -v`

Expected: `PASS` for `test_home_page_renders_welcome_message`

- [ ] **Step 4: Commit the green implementation**

```bash
git add app.py templates/index.html
git commit -m "feat: add minimal flask starter app"
```

### Task 3: Add Static Styling And Local Environment Example

**Files:**
- Create: `C:\Users\02016258\Documents\Flask_template\static\style.css`
- Create: `C:\Users\02016258\Documents\Flask_template\.env.example`

- [ ] **Step 1: Add minimal styling for the starter page**

```css
:root {
  color-scheme: light;
  font-family: Arial, sans-serif;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-height: 100vh;
  background: #f4f7fb;
  color: #1f2937;
}

.container {
  max-width: 720px;
  margin: 0 auto;
  padding: 4rem 1.5rem;
}

h1 {
  margin-bottom: 1rem;
}

p {
  line-height: 1.6;
}
```

- [ ] **Step 2: Add the example local environment file**

```dotenv
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=change-me
PORT=5000
```

- [ ] **Step 3: Re-run the route test to make sure styling and config additions did not break the page**

Run: `python -m pytest tests/test_app.py -v`

Expected: `PASS`

- [ ] **Step 4: Commit the static and config scaffolding**

```bash
git add static/style.css .env.example
git commit -m "feat: add starter static assets and env example"
```

### Task 4: Add Project Usage Documentation

**Files:**
- Create: `C:\Users\02016258\Documents\Flask_template\README.md`

- [ ] **Step 1: Write the README with setup and run instructions**

```markdown
# Flask Starter Template

A minimal Flask starter with one route, Jinja templates, static assets, and `.env` support.

## Requirements

- Python 3.10+

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
copy .env.example .env
```

## Run The App

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Run Tests

```bash
python -m pytest
```
```

- [ ] **Step 2: Run the test suite after documentation changes**

Run: `python -m pytest -v`

Expected: `PASS` with one passing test

- [ ] **Step 3: Commit the documentation**

```bash
git add README.md
git commit -m "docs: add flask starter setup guide"
```

### Task 5: Final Verification

**Files:**
- Verify: `C:\Users\02016258\Documents\Flask_template\app.py`
- Verify: `C:\Users\02016258\Documents\Flask_template\templates\index.html`
- Verify: `C:\Users\02016258\Documents\Flask_template\static\style.css`
- Verify: `C:\Users\02016258\Documents\Flask_template\.env.example`
- Verify: `C:\Users\02016258\Documents\Flask_template\README.md`
- Verify: `C:\Users\02016258\Documents\Flask_template\tests\test_app.py`

- [ ] **Step 1: Run the full test suite**

Run: `python -m pytest -v`

Expected:

```text
============================= test session starts =============================
...
tests/test_app.py::test_home_page_renders_welcome_message PASSED        [100%]
============================== 1 passed in ... ===============================
```

- [ ] **Step 2: Run the application locally for a smoke check**

Run: `python app.py`

Expected: Flask development server starts on `http://127.0.0.1:5000`

- [ ] **Step 3: Confirm the delivered starter matches the approved spec**

Checklist:

- `app.py` loads `.env` and serves `/`
- `templates/index.html` renders the welcome page
- `static/style.css` is linked from the template
- `.env.example` documents local configuration
- `requirements.txt` includes Flask, python-dotenv, and pytest
- `README.md` explains setup, run, and test commands
- `tests/test_app.py` verifies the route returns `200`

- [ ] **Step 4: Commit the final verified state if needed**

```bash
git status
```

Expected: working tree clean after the planned commits above
