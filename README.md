# ✈️ Airport API

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-green)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.x-red)](https://www.django-rest-framework.org/)
[![Docker](https://img.shields.io/badge/Docker-ready-2496ED)](https://www.docker.com/)

Comprehensive REST API for airport infrastructure management, featuring flight route tracking, crew scheduling, and automated booking processing.

---

## 📌 Features

- JWT Authentication (access + refresh tokens)
- Flight management with available seats calculation
- Route tracking between airports
- Order and ticket booking system
- Role-based permissions (Admin vs Authenticated User)
- Filtering flights by source, destination, and departure date range
- Swagger / ReDoc API documentation
- Fully Dockerized with PostgreSQL

---

## 🗂️ Data Model

| Model | Description |
|---|---|
| `Airport` | Airport with name and closest big city |
| `Route` | Source → Destination route with distance |
| `AirplaneType` | Type/category of airplane |
| `Airplane` | Airplane with rows, seats per row, and type |
| `Crew` | Crew members assigned to flights |
| `Flight` | Flight with route, airplane, crew, and schedule |
| `Order` | User order containing tickets |
| `Ticket` | Seat reservation (row + seat) for a flight |

---

## 🚀 Getting Started

### Option 1: Run with Docker (recommended)

**Requirements:** Docker Desktop installed and running.

```bash
git clone https://github.com/barsuchellos/airport-api.git
cd airport-api
```

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key
POSTGRES_DB=airport_db
POSTGRES_USER=airport_user
POSTGRES_PASSWORD=your-password
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

Start the containers:

```bash
docker-compose up --build
```

The API will be available at: `http://localhost:8000`

---

### Option 2: Run Locally

**Requirements:** Python 3.13, PostgreSQL

```bash
git clone https://github.com/barsuchellos/airport-api.git
cd airport-api
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file and configure your local PostgreSQL credentials.

```bash
python manage.py migrate
python manage.py runserver
```

---

## 📖 API Documentation

After starting the server, visit:

- Swagger UI: `http://localhost:8000/api/schema/swagger-ui/`
- ReDoc: `http://localhost:8000/api/schema/redoc/`

---

## 🔑 Authentication

The API uses JWT tokens. All endpoints require authentication.

**Register:**
```
POST /api/user/register/
```

**Get tokens:**
```
POST /api/user/login/
```

**Refresh token:**
```
POST /api/user/token/refresh/
```

Include the access token in requests:
```
Authorization: Bearer <access_token>
```

---

## 📡 API Endpoints

| Endpoint | Methods | Description |
|---|---|---|
| `/api/airport/airport/` | GET, POST | Airports |
| `/api/airport/route/` | GET, POST | Routes |
| `/api/airport/airplane-type/` | GET, POST | Airplane types |
| `/api/airport/airplane/` | GET, POST | Airplanes |
| `/api/airport/crew/` | GET, POST | Crew members |
| `/api/airport/flight/` | GET, POST | Flights |
| `/api/airport/ticket/` | GET | Tickets (read-only) |
| `/api/airport/order/` | GET, POST | Orders |

### Flight Filtering

Flights support filtering via query parameters:

```
GET /api/airport/flight/?source=Boryspil
GET /api/airport/flight/?destination=Barcelona
GET /api/airport/flight/?departure_time_after=2024-06-01
GET /api/airport/flight/?departure_time_before=2024-12-31
```

---

## 🔐 Permissions

| Role | Permissions |
|---|---|
| Anonymous | ❌ No access |
| Authenticated User | ✅ Read all, Create orders |
| Admin | ✅ Full access |

---

## 🧪 Running Tests

```bash
python manage.py test airport.tests
```

64 tests covering models, permissions, and API endpoints.

---

## 🛠️ Tech Stack

- **Backend:** Python 3.13, Django 5, Django REST Framework
- **Auth:** JWT via `djangorestframework-simplejwt`
- **Database:** PostgreSQL (Docker) / SQLite (local dev)
- **Docs:** drf-spectacular (Swagger / ReDoc)
- **Filtering:** django-filter
- **Testing:** Django TestCase, factory-boy, Faker
- **DevTools:** Docker, docker-compose, django-debug-toolbar
