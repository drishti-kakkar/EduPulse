
# EduPulse API Examples

Base URL: `http://127.0.0.1:8000`

API Prefix: `/api/v1`

## 1. Admin Login

**Endpoint:** `POST /api/v1/auth/login`

Request:

```json
{
  "email": "admin@example.com",
  "password": "your-password"
}
```

Success Response — 200 OK:

```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

## 2. Register a Student

**Endpoint:** `POST /api/v1/auth/register`

**Authorization:** Admin Bearer Token Required.

Request:

```json
{
  "institution_id": 1,
  "email": "student@example.com",
  "password": "student-password",
  "role": "student",
  "student_id": 101,
  "teacher_id": null
}
```

Success Response — 201 Created:

```json
{
  "user_id": 10,
  "institution_id": 1,
  "email": "student@example.com",
  "role": "student",
  "student_id": 101,
  "teacher_id": null,
  "is_active": true
}
```

## 3. Register a Teacher

**Endpoint:** `POST /api/v1/auth/register`

**Authorization:** Admin Bearer Token Required.

Request:

```json
{
  "institution_id": 1,
  "email": "teacher@example.com",
  "password": "teacher-password",
  "role": "teacher",
  "student_id": null,
  "teacher_id": 201
}
```

Success Response — 201 Created.

The response contains the newly created teacher account details without the password hash.

## 4. Get Current User

**Endpoint:** `GET /api/v1/auth/me`

**Authorization:** Bearer Token Required.

Request Header:

```http
Authorization: Bearer <JWT_TOKEN>
```

Success Response — 200 OK:

```json
{
  "user_id": 1,
  "institution_id": 1,
  "email": "admin@example.com",
  "role": "admin",
  "is_active": true
}
```

## 5. Common Error Responses

| Status Code | Description |
|---|---|
| 400 | Invalid academic identity |
| 401 | Invalid credentials or missing/invalid token |
| 403 | Insufficient permissions |
| 404 | Institution not found |
| 409 | Email already registered |

## Important Notes

- Replace example credentials and IDs with valid database records.
- Admin accounts are provisioned through the initial admin setup script.
- Student and Teacher accounts are registered through the admin-protected endpoint.
- Never share JWT tokens or actual passwords.
- All protected requests must include a valid Bearer token.
