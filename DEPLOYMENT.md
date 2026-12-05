# AgriTech Learning Hub — Production Deployment Guide (Lab 9)

This guide covers deploying **AgriTech Learning Hub** safely to production platforms such as **Render** or **PythonAnywhere**.

## 1. Environment Variables

Create a `.env` file locally (or configure environment variables in your host dashboard) based on `.env.example`:

- `DJANGO_SECRET_KEY`: Unique, cryptographically random secret string (50+ characters).
- `DJANGO_DEBUG`: Set to `False` in production.
- `DJANGO_ALLOWED_HOSTS`: Comma-separated hostnames (e.g. `agritech-hub.onrender.com`).
- `DJANGO_CSRF_TRUSTED_ORIGINS`: Comma-separated HTTPS origins (e.g. `https://agritech-hub.onrender.com`).
- `DJANGO_SECURE_SSL_REDIRECT`: `True` behind HTTPS reverse proxy.

## 2. Pre-Deployment Commands

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_agritech
python manage.py collectstatic --noinput
python manage.py check --deploy
```

## 3. Deploying on Render

1. Push the repository to GitHub (`main` branch).
2. In Render, choose **New + -> Blueprint** (uses `render.yaml`) or **Web Service**.
3. Build Command:
   ```bash
   pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate --noinput
   ```
4. Start Command:
   ```bash
   gunicorn agritech_project.wsgi:application --bind 0.0.0.0:$PORT
   ```
5. Static assets are served automatically by **WhiteNoise** (`whitenoise.storage.CompressedStaticFilesStorage`).
6. For persistent user-uploaded profile images (`MEDIA_ROOT`), attach a Render Persistent Disk mounted at `/opt/render/project/src/media` (or configure an S3/object storage backend).

## 4. Deploying on PythonAnywhere

1. Clone the repository into `~/agritech_learning_hub`.
2. Create a Python 3.13 virtualenv and run `pip install -r requirements.txt`.
3. Configure `.env` with `DJANGO_DEBUG=False` and `DJANGO_ALLOWED_HOSTS=<username>.pythonanywhere.com`.
4. Run `python manage.py migrate && python manage.py seed_agritech && python manage.py collectstatic --noinput`.
5. Point the PythonAnywhere WSGI file to `agritech_project.wsgi` and map `/static/` -> `staticfiles/` and `/media/` -> `media/`.
