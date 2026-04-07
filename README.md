# Finance Data Processing and Access Control Backend

## Project Overview
A clean Django REST API for managing financial records with strict role-based access.
Supports Admin, Analyst, and Viewer roles plus dashboard summary APIs for insights.
Designed to be simple, readable, and deployment-ready.

## Tech Stack
- Django
- Django REST Framework
- SQLite
- JWT (SimpleJWT)

## Live URLs
- API Base URL: `https://your-app.onrender.com`
- Swagger Docs: `https://your-app.onrender.com/swagger/`
- ReDoc Docs: `https://your-app.onrender.com/redoc/`

## Features Implemented
- User & Role Management
- Financial Records CRUD
- Filtering (date, category, type)
- Dashboard Summary APIs
- Role-Based Access Control
- Validation & Error Handling
- Data Persistence

## Project Structure
```
project/
  config/
  core/
  users/
  finance/
```

## Local Setup
1. Clone the repo:
```
git clone <repo-url>
cd project
```
2. Create and activate a virtual env:
```
python -m venv .venv
.\.venv\Scripts\activate
```
3. Install requirements:
```
pip install -r requirements.txt
```
4. Run migrations:
```
python manage.py makemigrations
python manage.py migrate
```
5. Run the server:
```
python manage.py runserver
```

## Deployment (Render)
1. Push the project to GitHub.
2. Create a new Render Web Service.
3. Build command:
```
pip install -r requirements.txt && python manage.py collectstatic --noinput
```
4. Start command:
```
web: gunicorn config.wsgi
```
5. Set environment variables:
- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS=your-app.onrender.com`

## API Documentation
- Swagger UI: `/swagger/`
- ReDoc UI: `/redoc/`
- OpenAPI schema: `/api/schema/`

## API Endpoints
### Auth
| Method | Endpoint | Notes |
| --- | --- | --- |
| POST | `/api/auth/login/` | JWT login |

### Users
| Method | Endpoint | Notes |
| --- | --- | --- |
| GET | `/api/users/` | List users (Admin) |
| POST | `/api/users/` | Create user (Admin) |

### Finance
| Method | Endpoint | Notes |
| --- | --- | --- |
| GET | `/api/records/` | List records |
| POST | `/api/records/` | Create record (Admin) |

### Dashboard
| Method | Endpoint | Notes |
| --- | --- | --- |
| GET | `/api/dashboard/summary/` | High-level summary |

## Role-Based Access Summary
- Admin → full access
- Analyst → read + insights
- Viewer → read only

## Assumptions Made
- Roles are predefined and fixed
- Records belong to a single user
- No multi-tenant or organization scope

## Trade-offs / Design Decisions
- SQLite used for simplicity and portability
- JWT chosen over session auth for API use
- Minimal architecture to keep code clear

## Future Improvements
- Unit tests and CI
- Advanced analytics and exports
- Docker support
