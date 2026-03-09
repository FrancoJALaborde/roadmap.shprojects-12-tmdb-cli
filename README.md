# TMDB CLI App

Project url: https://roadmap.sh/projects/tmdb-cli
## What does this app do?

This application is a command line interface (CLI) tool that fetches and displays movies from The Movie Database (TMDB). You can view popular, top-rated, upcoming, and now playing movies directly in your terminal. The app interacts with the TMDB API, handles errors gracefully, and allows you to specify the type of movies you want to see.

---

## Project Structure

```bash
tmdb-app/
│
├── tmdb_app/
│   ├── __init__.py
│   ├── cli.py
│   ├── tmdb_api.py
│   └── utils.py
│
├── tests/
│   ├── __init__.py
│   ├── test_tmdb_api.py
│   └── test_cli.py
│
├── requirements.txt
├── README.md
└── .gitignore
```
---

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```
---

## How to get your TMDB API key

1. Go to https://www.themoviedb.org/
2. Create a free account or log in.
3. Go to your profile > Settings > API.
4. Request an API key and wait for approval.
5. Copy your API key (v3 auth).

---

## Usage

You can run the app in two ways:

### Option 1: Pass the API key as an argument

```bash
python -m tmdb_app.cli --type popular --api-key YOUR_TMDB_API_KEY
```
### Option 2: Set the API key as an environment variable

#### Linux/Mac

```bash
export TMDB_API_KEY=YOUR_TMDB_API_KEY
python -m tmdb_app.cli --type popular
```
#### Windows (CMD)

```bash
set TMDB_API_KEY=YOUR_TMDB_API_KEY
python -m tmdb_app.cli --type popular
```
#### Windows (PowerShell)

```bash
$env:TMDB_API_KEY="YOUR_TMDB_API_KEY"
python -m tmdb_app.cli --type popular
```
### Available movie types

- playing
- popular
- top
- upcoming

Example:

```bash
python -m tmdb_app.cli --type top --limit 10
```
---

## Running tests

```bash
pytest
```
---

## Error handling

If the API key is missing or invalid, or if there are network/API errors, the app will display a clear error message and exit gracefully.
