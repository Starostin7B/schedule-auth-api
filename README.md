# Auth Login API (`POST /auth/login`)

Implemented with Django and Django REST Framework (`djangorestframework-simplejwt`).

## Requirements Covered
- `POST /auth/login` endpoint accepting JSON body with `username` and `password`
- Input validation via `LoginSerializer` (`400 Bad Request` on missing/invalid fields)
- Credential verification via Django `authenticate()` (`401 Unauthorized` on invalid credentials, `403 Forbidden` if inactive)
- Authentication token returned on successful login (`200 OK` with `token`, `access`, `refresh`, `token_type`)

## Quick Start
~~~bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
~~~

## Example Request
~~~bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "user", "password": "your_password"}'
~~~
