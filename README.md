# Best Cars Dealership â€“ Full Stack Developer Capstone

- **Repository name:** xrwvm-fullstack_developer_capstone
- **Project name:** Best Cars Dealership – Full-stack Development Capstone Project

A national car dealership web application where customers can browse dealerships,
filter them by state, read reviews with sentiment analysis, and post reviews of
their own after signing in.

## Architecture

| Component | Technology | Location |
|---|---|---|
| Web app and user management | Django | `server/djangoapp`, `server/djangoproj` |
| Frontend | React + static HTML pages | `server/frontend` |
| Dealers and reviews API | Node.js, Express, MongoDB | `server/database` |
| Sentiment analyzer | Flask + NLTK (VADER) on IBM Code Engine | `server/djangoapp/microservices` |
| CI | GitHub Actions (flake8 + JSHint) | `.github/workflows/main.yml` |
| Deployment | Docker + Kubernetes | `server/Dockerfile`, `server/deployment.yaml` |

## Features

- Sign up, log in and log out
- View all dealerships, or filter them by state
- View dealer details with reviews and their sentiment
- Post a review for a dealer (logged-in users)
- Admin site for managing car makes and car models

## Run locally

```bash
# 1. Express/Mongo API (port 3030)
cd server/database
docker build . -t nodeapp
docker-compose up

# 2. React frontend
cd server/frontend
npm install
npm run build

# 3. Django (port 8000)
cd server
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Set `backend_url` and `sentiment_analyzer_url` in `server/djangoapp/.env`.

## Deploy to Kubernetes

```bash
cd server
docker build -t us.icr.io/sn-labs-alimuhammad6/dealership .
docker push us.icr.io/sn-labs-alimuhammad6/dealership
kubectl apply -f deployment.yaml
kubectl port-forward deployment.apps/dealership 8000:8000
```
