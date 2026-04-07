# Finance Data Processing and Access Control Backend

## Project Overview
This is a clean Django REST API for managing financial records with strict role-based access.
It supports Admin, Analyst, and Viewer roles, plus dashboard summary APIs for insights.
Built to be simple, readable, and production-style with clear separation of concerns.

## Tech Stack
- Django
- Django REST Framework
- SQLite
- JWT (SimpleJWT)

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

## Setup Instructions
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
- Configurable pagination
- Unit tests and CI
- Advanced analytics and exports
- Docker support
