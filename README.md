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

## Docker Deployment

This repo now includes a `Dockerfile` for container-based deployment platforms such as Coolify.

```bash
docker build -t flask-template .
docker run -p 8000:8000 flask-template
```

Open `http://127.0.0.1:8000` in your browser.

## Run Tests

```bash
python -m pytest
```
