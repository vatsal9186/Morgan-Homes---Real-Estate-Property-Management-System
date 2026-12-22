# Morgan Homes – Real Estate and Property Management System

A web-based real estate and property management system built with **Python**, **Django**, **Django REST Framework (DRF)**, **SQLite**, and **Bootstrap 5**.

## Week 1 – Project Initialization and Django Setup

- Created the `MorganHomes` Django project with environment-based configuration (`.env` / `.env.example`).
- Registered third-party (`rest_framework`) and local apps:
  - `core` – Home, About, and Contact pages
  - `accounts` – Registration, login, logout, and user profile
  - `properties` – Buy/rent property listings module
  - `categories` – Property categories module
  - `enquiries` – Customer property enquiries module
  - `appointments` – Viewing appointments module (login required)
  - `seller_requests` – Seller/landlord listing & valuation requests module
  - `agents` – Real estate agents module
  - `administration` – Staff administration dashboard (staff access required)
- Prepared `templates/`, `static/`, and `media/` directories and configured URL routing, SQLite, static files, and media uploads.
- Built a responsive shared base template (`templates/base.html`) with mobile-friendly navigation, footer, messages, custom CSS, and JavaScript.
- Added automated tests covering setup, routes, form validation, authentication, and permission checks.

## Local Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env and set a random DJANGO_SECRET_KEY
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Running Tests

```powershell
python manage.py check
python manage.py test
```

## Security Notes

Never commit `.env`, `db.sqlite3`, `venv/`, or private uploads inside `media/`. These are excluded in `.gitignore`.
