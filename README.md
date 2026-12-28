# Kanmind Backend

A REST API backend for the kanmind task management application, built with **Python, Django and Django REST Framework**.

This repository contains **only the backend**, which I developed as a practice project. The frontend is a separate, pre-existing project and is not part of this repository.

## Related Frontend

The existing kanmind frontend is available in a separate repository:

[KanMind Frontend – GitHub](https://github.com/Developer-Akademie-Backendkurs/project.KanMind)

The backend provides the API endpoints required by the frontend. The frontend itself was not developed as part of this backend project.

## Technologies

- Python
- Django 6.1.4
- Django REST Framework 3.18.3
- Django REST Framework Token Authentication
- django-cors-headers
- SQLite (Django default database configuration)

## Features

- User registration and login
- Token-based authentication
- Guest account support
- Board creation and management
- Board membership management
- Task creation and management
- Task assignment and reviewer assignment
- Filtering tasks assigned to the current user or assigned for review
- Task comments
- Access control for board owners and members
- Email address lookup
- PostgreSQL database for persistent storage
- Input validation and error handling

## Requirements

Make sure you have installed:

- Python (compatible with Django 6.1)
- pip
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kikiAlbrecher/kanmind_backend
cd .\backend\
```


### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The project uses the following dependencies:

```text
asgiref==3.14.0
Django==6.1.4
django-cors-headers==4.9.0
djangorestframework==3.18.3
sqlparse==0.6.1
tzdata==2026.6
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

This creates the database tables required by the application.

### 5. Start the development server

```bash
python manage.py runserver
```

The backend API is now available at:

```text
http://127.0.0.1:8000/api/
```

The Django administration interface is available at:

```text
http://127.0.0.1:8000/admin/
```

To create an administrator account, run:

```bash
python manage.py createsuperuser
```

## Connecting the Frontend

The frontend is maintained in its own repository. To use it with this backend:

1. Clone the [KanMind frontend repository](https://github.com/Developer-Akademie-Backendkurs/project.KanMind).
2. Open the frontend project.
3. Make sure its `config.js` points to the local backend:

```javascript
const API_BASE_URL = 'http://127.0.0.1:8000/api/';
```

4. Start the frontend using a local development server, for example VS Code Live Server.

The backend's CORS configuration allows requests from:

```text
http://127.0.0.1:5500
```

If you use a different frontend address or port, update the backend's `CORS_ALLOWED_ORIGINS` setting accordingly.

## API Endpoints

All API endpoints are prefixed with:

```text
/api/
```

| Method | Endpoint | Description |
|---|---|---|
| POST | `registration/` | Register a new user |
| POST | `login/` | Log in and receive an authentication token |
| POST | `logout/` | Log out and invalidate the token |
| GET | `email-check/` | Look up a user by email address |
| GET, POST | `boards/` | List and create boards |
| GET, PATCH, PUT, DELETE | `boards/<id>/` | Retrieve, update or delete a board |
| GET, POST | `tasks/` | List and create tasks |
| GET, PATCH, PUT, DELETE | `tasks/<id>/` | Retrieve, update or delete a task |
| GET | `tasks/assigned-to-me/` | Get tasks assigned to the current user |
| GET | `tasks/reviewing/` | Get tasks assigned for review |
| GET, POST | `tasks/<id>/comments/` | Retrieve and create task comments |
| DELETE | `tasks/<id>/comments/<comment_id>/` | Delete a task comment |

Protected endpoints require token authentication.

Include the token in the request header:

```http
Authorization: Token <your-token>
```

## Authentication

The backend uses Django's built-in user model and Django REST Framework's Token Authentication.

After a successful login or registration, the API returns an authentication token. This token is used to authenticate requests to protected endpoints.

## Permissions

Access to boards and tasks is controlled by user roles and board membership:

- Board owners can update and delete their boards and manage board members.
- Board members can view boards and work with their tasks.
- Only users who belong to a board can access its tasks.
- Assignees and reviewers must be members of the corresponding board.
- Users can delete their own comments. Board owners can delete comments from other users as well.

## Guest Account

The frontend should be configured to use the following guest login:

```text
Email: guest@example.com
Password: guestUserPW
```

For local testing, make sure a Django user with these credentials exists in your database. The account is not created automatically by the migrations.

**Note:** This is a demo account for local development and testing only. Do not use these credentials in a production environment.

## License

This backend project is licensed under the **MIT License**. See the [LICENSE](LICENSE.md) file for details.

The related frontend repository has its own **DA License**. The frontend license is separate and is not replaced or modified by this backend's MIT License.

## Project Purpose

This project was developed as a practical learning exercise to gain experience with backend development using Python, Django and Django REST Framework.

The focus was on building a REST API, designing database models, implementing authentication, handling permissions and connecting a backend to an existing frontend.