# Sharath — Django Portfolio

A responsive, grayscale personal portfolio built with Django, HTML, CSS, vanilla JavaScript and SQLite. The design takes inspiration from the linked Canva black/white editorial portfolio style; it is an original web layout rather than a pixel-for-pixel Canva reproduction.

## Included
- Responsive portfolio landing page and navigation
- About, projects, skills, education, certifications and contact sections
- Django admin to edit all public content without changing code
- Contact form with server-side validation, honeypot field, simple session cooldown, and database storage
- Optional email notifications (contact messages are still saved if SMTP is not configured)
- SQLite for local use; supports a `DATABASE_URL` if you later choose a managed database
- WhiteNoise static-file serving and production environment settings
- Health endpoint at `/health/`

## 1. Run locally (Windows)

Install Python 3.10+ (Python 3.12 recommended). Open PowerShell in this folder:

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py seed_portfolio
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Portfolio: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Health: http://127.0.0.1:8000/health/

If PowerShell blocks activation, run this once in the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### Edit your details
Log in at `/admin/`.
- **Profile**: name, headline, intro, about, email, location, social links, resume URL
- **Projects**: descriptions, technologies, GitHub and live links
- **Skills**, **Education**, **Certifications**: add, remove, reorder
- **Contact messages**: read messages submitted through the website

The initial content is seeded from details previously provided. Review every item before publishing. In particular, add verified project repository/demo URLs, credential URLs, and your latest resume URL. Do not publish a link until it works.

## 2. Publish on the internet

### Recommended simple path: PythonAnywhere
PythonAnywhere is convenient for a small Django portfolio and keeps SQLite on persistent storage.
1. Create a PythonAnywhere account and a new **Manual configuration** web app using a Python version supported by your account.
2. Upload/extract this project into your home directory (for example `~/vishnu_portfolio`).
3. Create a virtual environment and install `requirements.txt`.
4. In the Web tab, set the source code and virtualenv paths; configure the WSGI file to point to `config.wsgi.application` with this project on `sys.path`.
5. Set environment variables in the WSGI file or hosting dashboard: `DJANGO_SECRET_KEY` (a new random secret), `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS=yourusername.pythonanywhere.com`, and `CSRF_TRUSTED_ORIGINS=https://yourusername.pythonanywhere.com`.
6. Run `python manage.py migrate`, `python manage.py seed_portfolio`, and `python manage.py collectstatic --noinput` from the virtualenv console.
7. Set the static files mapping `/static/` to the project's `staticfiles` directory and reload the web app.
8. Visit the public URL and test `/`, `/health/`, `/admin/`, and the contact form.

Hosting provider dashboards and free-tier policies change. Follow the provider's current Django setup guide for the exact WSGI/static-file screen labels.

### Alternative: Render
This project includes a `Procfile` for Gunicorn. For SQLite to persist on Render, attach a persistent disk and place the database on it; otherwise an ephemeral filesystem can lose data on redeploy/restart. Set:
- Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate && python manage.py seed_portfolio`
- Start command: `gunicorn config.wsgi:application`
- Environment: `DJANGO_DEBUG=False`, a strong `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS=your-service.onrender.com`, `CSRF_TRUSTED_ORIGINS=https://your-service.onrender.com`
- Persistent disk mount path: `/var/data`
- `SQLITE_PATH=/var/data/db.sqlite3` to store SQLite on the persistent disk. The project supports this setting directly. Alternatively, use a managed PostgreSQL database via `DATABASE_URL`.

**Important:** for a public production deployment, do not use Django's development server. Use the included Gunicorn start command, HTTPS, a private secret key, `DEBUG=False`, correct allowed hosts, and persistent database backups. Run `python manage.py check --deploy` before going live.

## 3. Optional email notifications
Without SMTP configuration, contact form submissions are saved in the database and visible under Admin → Contact messages. To receive email notifications, set valid SMTP values in the host environment:
`EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, `DEFAULT_FROM_EMAIL`, and `CONTACT_NOTIFICATION_EMAIL`.

Never commit `.env`, credentials, or a production secret key to GitHub.

## 4. Before publishing checklist
- [ ] Check spelling and accuracy of every profile and project description in Admin.
- [ ] Add project GitHub links and live demos only after confirming they open.
- [ ] Add the correct resume PDF URL if you want a resume link shown.
- [ ] Add credential URLs only if they are public and safe to share.
- [ ] Test the contact form and confirm the message appears in Admin.
- [ ] Create a strong admin password and keep it private.
- [ ] Configure a real domain and HTTPS if desired.
- [ ] Back up `db.sqlite3` regularly if using SQLite in production.

## Project structure

```text
vishnu_portfolio/
├── config/                 # Django settings, URLs, WSGI, ASGI
├── portfolio/
│   ├── management/         # Initial data command
│   ├── migrations/
│   ├── static/              # CSS and JavaScript
│   ├── templates/           # HTML template
│   ├── admin.py
│   ├── models.py
│   └── views.py
├── templates/               # Reserved for project-level templates
├── manage.py
├── requirements.txt
└── README.md
```
