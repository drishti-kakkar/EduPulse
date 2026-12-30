
# EduPulse Authentication & Authorization

## 1. Overview

EduPulse uses JWT-based authentication to secure API endpoints and control access based on user roles.

The authentication system supports three roles:
- Admin
- Teacher
- Student

## 2. Technology Stack

- FastAPI – API framework
- PostgreSQL – User data storage
- SQLAlchemy – ORM
- Argon2 – Password hashing
- PyJWT – JWT token generation and validation
- HTTP Bearer – Token-based API authentication

## 3. User Registration

User accounts are provisioned through an administrator.

Registration validates:
- Institution existence and active status.
- Student or teacher academic identity.
- Email uniqueness.
- User role and associated identity.

Passwords are hashed using Argon2 before storage.

Plain-text passwords are never stored in the database.

## 4. Login Flow

1. User submits email and password.
2. EduPulse searches for the user account.
3. The account's active status is checked.
4. Argon2 verifies the submitted password.
5. A JWT access token is generated.
6. The token is returned to the client.

### Login Endpoint

POST `/api/v1/auth/login`

Example request:

```json
{
  "email": "admin@example.com",
  "password": "your-password"
}
```

Example response:

```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

## 5. JWT Authentication

Protected endpoints require an HTTP Bearer token.

The authentication dependency:

1. Extracts the Bearer token.
2. Decodes and validates the JWT.
3. Reads the user ID from the token subject.
4. Retrieves the user from PostgreSQL.
5. Checks whether the account is active.
6. Rejects invalid or expired credentials.

The JWT secret key is stored in environment variables and is not committed to Git.

## 6. Current User Endpoint

GET `/api/v1/auth/me`

Returns the authenticated user's information:

- User ID
- Institution ID
- Email
- Role
- Account status

Password hashes are never included in the response.

## 7. Role-Based Authorization

EduPulse uses role-based access control (RBAC).

The `require_roles()` dependency restricts access to authorized roles.

- Admin: User provisioning and administrative operations.
- Teacher: Teacher-specific academic operations.
- Student: Student-specific academic operations.

Unauthorized access returns HTTP 403.

## 8. Security Measures

- Argon2 password hashing.
- JWT-based authentication.
- Environment-based secret management.
- Inactive account validation.
- Protected API endpoints.
- Role-based authorization.
- Generic login error responses.

## 9. HTTP Status Codes

| Status | Meaning |
|---|---|
| 200 | Request successful |
| 201 | User created |
| 400 | Invalid academic identity |
| 401 | Invalid or expired credentials |
| 403 | Insufficient permissions |
| 404 | Institution not found |
| 409 | Duplicate email |

## 10. Testing

Authentication functionality is covered by automated tests for:

- Student registration
- Teacher registration
- Duplicate email handling
- Invalid academic identity
- Non-admin registration restrictions
- Successful login
- Invalid password
- Protected endpoint access
- Authenticated user retrieval
- Inactive account login restrictions

The complete project regression suite passed **98 tests** at the time of M11 completion.
